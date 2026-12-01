"""One's-complement checksum for equal-width binary words."""
import argparse


def validate_words(words):
    if not words:
        raise ValueError("provide at least one binary word")
    if any(not isinstance(word, str) or not word or set(word) - {'0', '1'} for word in words):
        raise ValueError("words must contain only binary digits (0 or 1)")
    width = len(words[0])
    if any(len(word) != width for word in words):
        raise ValueError("all words must have equal width")
    return width


def add_words(words):
    """Add equal-width words using one's-complement end-around carry."""
    width = validate_words(words)
    modulus = 1 << width
    total = sum(int(word, 2) for word in words)
    while total >= modulus:
        total = (total % modulus) + (total // modulus)
    return format(total, f"0{width}b")


def checksum(words):
    """Return one's complement of the folded sum."""
    folded = add_words(words)
    return ''.join('1' if bit == '0' else '0' for bit in folded)


def validate_received(words, received):
    width = validate_words(words)
    validate_words(received)
    if len(received) != len(words):
        raise ValueError("--received must contain the same number of words")
    if any(len(word) != width for word in received):
        raise ValueError("received words must have the same width as the sent words")
    return add_words(list(received) + [checksum(words)]) == '1' * width


def main(argv=None):
    parser = argparse.ArgumentParser(description="One's-complement checksum")
    parser.add_argument('words', nargs='+', help='equal-width binary data words')
    parser.add_argument('--received', nargs='+', help='replacement received words')
    args = parser.parse_args(argv)
    try:
        validate_words(args.words)
        if args.received is not None:
            validate_received(args.words, args.received)
    except ValueError as exc:
        parser.error(str(exc))
    sent_checksum = checksum(args.words)
    received = args.words if args.received is None else args.received
    valid = add_words(list(received) + [sent_checksum]) == '1' * len(sent_checksum)
    print(f"Sender checksum: {sent_checksum}")
    print(f"Sent words: {' '.join(args.words)}")
    print(f"Receiver sum: {add_words(list(received) + [sent_checksum])}")
    print(f"Validation: {'valid' if valid else 'invalid'}")

if __name__ == '__main__':
    main()
