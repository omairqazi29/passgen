# passgen

A lightweight command-line password generator with customizable character sets and length options.

## Features

- Generate secure random passwords
- Customizable password length
- Toggle uppercase, lowercase, digits, and special characters
- Generate multiple passwords at once
- Simple CLI interface

## Usage

```bash
python3 passgen.py                    # Generate default 16-char password
python3 passgen.py -l 24              # Generate 24-char password
python3 passgen.py -n 5               # Generate 5 passwords
python3 passgen.py --no-special       # Exclude special characters
python3 passgen.py -l 12 --no-upper   # 12 chars, no uppercase
```

## Options

- `-l, --length`: Password length (default: 16)
- `-n, --count`: Number of passwords to generate (default: 1)
- `--no-upper`: Exclude uppercase letters
- `--no-lower`: Exclude lowercase letters
- `--no-digits`: Exclude digits
- `--no-special`: Exclude special characters

## Requirements

Python 3.6+

## Installation

```bash
chmod +x passgen.py
./passgen.py
```
