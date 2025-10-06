#!/usr/bin/env python3
import random
import string
import argparse
import sys


def generate_password(length=16, use_upper=True, use_lower=True, use_digits=True, use_special=True):
    """Generate a random password based on specified criteria."""
    charset = ""

    if use_upper:
        charset += string.ascii_uppercase
    if use_lower:
        charset += string.ascii_lowercase
    if use_digits:
        charset += string.digits
    if use_special:
        charset += "!@#$%^&*()-_=+[]{}|;:,.<>?"

    if not charset:
        print("Error: At least one character type must be enabled.", file=sys.stderr)
        sys.exit(1)

    password = ''.join(random.choice(charset) for _ in range(length))
    return password


def main():
    parser = argparse.ArgumentParser(
        description="Generate secure random passwords with customizable options.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  passgen.py                    # Generate default 16-char password
  passgen.py -l 24              # Generate 24-char password
  passgen.py -n 5               # Generate 5 passwords
  passgen.py --no-special       # Exclude special characters
  passgen.py -l 12 --no-upper   # 12 chars, no uppercase
        """
    )

    parser.add_argument('-l', '--length', type=int, default=16,
                        help='Password length (default: 16)')
    parser.add_argument('-n', '--count', type=int, default=1,
                        help='Number of passwords to generate (default: 1)')
    parser.add_argument('--no-upper', action='store_false', dest='use_upper',
                        help='Exclude uppercase letters')
    parser.add_argument('--no-lower', action='store_false', dest='use_lower',
                        help='Exclude lowercase letters')
    parser.add_argument('--no-digits', action='store_false', dest='use_digits',
                        help='Exclude digits')
    parser.add_argument('--no-special', action='store_false', dest='use_special',
                        help='Exclude special characters')

    args = parser.parse_args()

    if args.length < 4:
        print("Error: Password length must be at least 4 characters.", file=sys.stderr)
        sys.exit(1)

    if args.count < 1:
        print("Error: Count must be at least 1.", file=sys.stderr)
        sys.exit(1)

    for _ in range(args.count):
        password = generate_password(
            length=args.length,
            use_upper=args.use_upper,
            use_lower=args.use_lower,
            use_digits=args.use_digits,
            use_special=args.use_special
        )
        print(password)


if __name__ == "__main__":
    main()
