"""Even-parity Hamming code, with positions numbered left to right from 1."""
import argparse


def validate_data(data):
    if not isinstance(data, str) or not data or set(data) - {'0', '1'}:
        raise ValueError("data must be a non-empty binary string")


def parity_count(m):
    r = 0
    while (1 << r) < m + r + 1:
        r += 1
    return r


def encode(data):
    validate_data(data)
    r = parity_count(len(data))
    n = len(data) + r
    bits = ['0'] * (n + 1)
    iterator = iter(data)
    for pos in range(1, n + 1):
        if pos & (pos - 1):
            bits[pos] = next(iterator)
    for k in range(r):
        p = 1 << k
        bits[p] = str(sum(int(bits[i]) for i in range(1, n+1) if i & p) % 2)
    return ''.join(bits[1:])


def syndrome(codeword):
    validate_data(codeword)
    n = len(codeword)
    value = 0
    for p in (1 << k for k in range(n.bit_length())):
        if p <= n and sum(int(codeword[i-1]) for i in range(1, n+1) if i & p) % 2:
            value |= p
    return value


def decode(codeword):
    """Return (syndrome, corrected_codeword, recovered_payload)."""
    validate_data(codeword)
    syn = syndrome(codeword)
    corrected = list(codeword)
    if syn:
        if syn > len(corrected):
            raise ValueError("syndrome points outside the received codeword")
        corrected[syn-1] = '1' if corrected[syn-1] == '0' else '0'
    payload = ''.join(bit for pos, bit in enumerate(corrected, 1) if pos & (pos-1))
    return syn, ''.join(corrected), payload


def main(argv=None):
    parser = argparse.ArgumentParser(description='Even-parity Hamming code')
    parser.add_argument('data', help='binary payload')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--flip', type=int, metavar='POSITION', help='flip a 1-based codeword position')
    group.add_argument('--received', help='replacement received codeword')
    args = parser.parse_args(argv)
    try:
        validate_data(args.data)
        codeword = encode(args.data)
        if args.flip is not None and not 1 <= args.flip <= len(codeword):
            raise ValueError(f"flip position must be between 1 and {len(codeword)}")
        received = args.received if args.received is not None else codeword
        validate_data(received)
        if len(received) != len(codeword):
            raise ValueError("--received must have the same length as the codeword")
        syn, corrected, payload = decode(received)
    except ValueError as exc:
        parser.error(str(exc))
    if args.flip is not None:
        received = list(codeword)
        received[args.flip-1] = '1' if received[args.flip-1] == '0' else '0'
        received = ''.join(received)
        syn, corrected, payload = decode(received)
    print(f"Codeword: {codeword}")
    print(f"Received: {received}")
    print(f"Syndrome: {syn}")
    print(f"Corrected: {corrected}")
    print(f"Recovered data: {payload}")
    print("Note: plain Hamming code does not reliably detect two-bit errors.")

if __name__ == '__main__':
    main()
