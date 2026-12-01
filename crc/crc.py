"""Systematic CRC encoder and verifier using polynomial long division."""
import argparse


def validate_bits(value, name='value'):
    if not isinstance(value, str) or not value or set(value) - {'0', '1'}:
        raise ValueError(f"{name} must be a non-empty binary string")


def validate_generator(generator):
    validate_bits(generator, 'generator')
    if len(generator) < 2 or generator[0] != '1' or generator[-1] != '1':
        raise ValueError("generator must have length >= 2 and start and end with 1")


def divide(dividend, generator):
    """Return the fixed-width polynomial-division remainder as a bit string."""
    validate_bits(dividend, 'dividend')
    validate_generator(generator)
    work = list(dividend)
    degree = len(generator) - 1
    for i in range(len(work) - len(generator) + 1):
        if work[i] == '1':
            for j, bit in enumerate(generator):
                work[i+j] = '0' if work[i+j] == bit else '1'
    tail = ''.join(work[-degree:]) if degree else ''
    return tail.zfill(degree)


def encode(data, generator):
    validate_bits(data, 'data')
    validate_generator(generator)
    appended = data + '0' * (len(generator)-1)
    return data + divide(appended, generator)


def verify(codeword, generator):
    validate_bits(codeword, 'codeword')
    validate_generator(generator)
    if len(codeword) < len(generator):
        raise ValueError("codeword must be at least as long as the generator")
    return divide(codeword, generator)


def main(argv=None):
    parser = argparse.ArgumentParser(description='Binary polynomial CRC')
    parser.add_argument('data', help='binary data')
    parser.add_argument('generator', help='binary generator polynomial')
    parser.add_argument('--received', help='replacement received codeword')
    args = parser.parse_args(argv)
    try:
        codeword = encode(args.data, args.generator)
        received = codeword if args.received is None else args.received
        if len(received) != len(codeword):
            raise ValueError("--received must have the same length as the codeword")
        remainder = verify(received, args.generator)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Remainder: {codeword[-(len(args.generator)-1):]}")
    print(f"Transmitted codeword: {codeword}")
    print(f"Receiver remainder: {remainder}")
    print(f"Validation: {'valid' if set(remainder) == {'0'} else 'invalid'}")

if __name__ == '__main__':
    main()
