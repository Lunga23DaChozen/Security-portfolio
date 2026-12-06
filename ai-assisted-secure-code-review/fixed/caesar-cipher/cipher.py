"""Caesar cipher with a fixed 15-character shift.

This is a teaching example of a classical substitution cipher.
It is not modern encryption and must not be used to protect secrets.
"""

from __future__ import annotations

import argparse
import string
import sys

SHIFT = 15
# Guard against accidental huge pastes into a teaching script.
MAX_MESSAGE_LENGTH = 4096

WARNING = (
    "Warning: a Caesar cipher is a teaching example only. "
    "It is not encryption and is not suitable for protecting real secrets."
)


def encode_message(message: str, shift: int = SHIFT) -> str:
    """Shift letters by ``shift`` places. Numbers, spaces and punctuation are unchanged.

    The input is treated as plain text to be transformed, never as code to run.
    """
    if not isinstance(message, str):
        raise TypeError("message must be a string")
    if len(message) > MAX_MESSAGE_LENGTH:
        raise ValueError(
            f"Message is longer than the {MAX_MESSAGE_LENGTH}-character limit."
        )

    result: list[str] = []
    for char in message:
        if char in string.ascii_lowercase:
            shifted = (ord(char) - ord("a") + shift) % 26 + ord("a")
            result.append(chr(shifted))
        elif char in string.ascii_uppercase:
            shifted = (ord(char) - ord("A") + shift) % 26 + ord("A")
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Encode text with a 15-character Caesar shift. Not for protecting secrets."
    )
    parser.add_argument(
        "message",
        nargs="?",
        help="Message to encode. If omitted, you will be prompted.",
    )
    args = parser.parse_args(argv)

    print(WARNING, file=sys.stderr)

    if args.message is not None:
        message = args.message
    else:
        try:
            message = input("Enter a message to encode: ")
        except EOFError:
            print("No message provided.", file=sys.stderr)
            return 1

    try:
        encoded_message = encode_message(message)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print()
    print("_" * 40)
    print("Original message: ", message)
    print("Encoded message : ", encoded_message)
    print("_" * 40)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
