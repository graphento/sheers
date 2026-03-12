#!/usr/bin/env python3
import argparse
import random
import string
import sys


def build_alphabet(use_letters: bool, use_digits: bool, use_symbols: bool) -> str:
    alphabet_parts: list[str] = []

    if use_letters:
        alphabet_parts.append(string.ascii_letters)
    if use_digits:
        alphabet_parts.append(string.digits)
    if use_symbols:
        alphabet_parts.append(string.punctuation)

    return "".join(alphabet_parts)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="password_generator.py",
        description="Password generator (random).",
        epilog=(
            "If no --letters/--digits/--symbols options are provided, all sets are enabled."
        ),
    )
    parser.add_argument(
        "length",
        type=int,
        help="Password length (integer > 0).",
    )
    parser.add_argument(
        "-l",
        "--letters",
        action="store_true",
        help="Include letters (a-z, A-Z).",
    )
    parser.add_argument(
        "-d",
        "--digits",
        action="store_true",
        help="Include digits (0-9).",
    )
    parser.add_argument(
        "-s",
        "--symbols",
        action="store_true",
        help="Include symbols (string.punctuation).",
    )

    args = parser.parse_args(argv)

    if args.length <= 0:
        parser.error("length must be > 0")

    any_set_selected = args.letters or args.digits or args.symbols
    if not any_set_selected:
        args.letters = True
        args.digits = True
        args.symbols = True

    return args


def generate_password(length: int, alphabet: str, rng: random.Random) -> str:
    if not alphabet:
        raise ValueError("alphabet must not be empty")
    return "".join(rng.choice(alphabet) for _ in range(length))


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    alphabet = build_alphabet(args.letters, args.digits, args.symbols)
    if not alphabet:
        print("Error: no character sets selected.", file=sys.stderr)
        return 2

    rng = random.SystemRandom()
    password = generate_password(args.length, alphabet, rng)
    print(password)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
