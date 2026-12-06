"""Hash and verify passwords with bcrypt.

Demonstration script: generate a throwaway password (or accept one on the
command line), hash it with an explicit work factor, and verify a correct
and an incorrect guess.
"""

from __future__ import annotations

import argparse
import secrets
import sys

import bcrypt

DEFAULT_ROUNDS = 12
# bcrypt only uses the first 72 bytes of the password.
MAX_PASSWORD_BYTES = 72


def hash_password(password: str, rounds: int = DEFAULT_ROUNDS) -> bytes:
    if not isinstance(password, str) or password == "":
        raise ValueError("Password must be a non-empty string.")
    if rounds < 10:
        raise ValueError("bcrypt rounds must be at least 10.")
    password_bytes = password.encode("utf-8")
    if len(password_bytes) > MAX_PASSWORD_BYTES:
        raise ValueError(
            f"Password exceeds bcrypt's {MAX_PASSWORD_BYTES}-byte limit "
            "and would be silently truncated."
        )
    salt = bcrypt.gensalt(rounds=rounds)
    return bcrypt.hashpw(password_bytes, salt)


def check_password(password: str, hashed: bytes) -> bool:
    """Verify a password against a bcrypt hash.

    bcrypt.checkpw already uses a constant-time comparison. Do not replace
    this with a plain ``==`` on hash strings.
    """
    if not isinstance(password, str):
        raise ValueError("Password must be a string.")
    password_bytes = password.encode("utf-8")
    if len(password_bytes) > MAX_PASSWORD_BYTES:
        return False
    return bcrypt.checkpw(password_bytes, hashed)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Demo: hash and verify a password with bcrypt."
    )
    parser.add_argument(
        "--rounds",
        type=int,
        default=DEFAULT_ROUNDS,
        help=f"bcrypt work factor (default {DEFAULT_ROUNDS})",
    )
    parser.add_argument(
        "--password",
        help="Password to hash. If omitted, a throwaway demo password is generated.",
    )
    args = parser.parse_args(argv)

    if args.password is not None:
        sample_password = args.password
        generated = False
    else:
        sample_password = secrets.token_urlsafe(16)
        generated = True

    try:
        hashed_password = hash_password(sample_password, rounds=args.rounds)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if generated:
        print("Generated a throwaway demo password for this run (not a stored credential).")
    print("Hashed Password:", hashed_password.decode())
    print("Correct Password Check:", check_password(sample_password, hashed_password))
    print("Incorrect Password Check:", check_password("wrong-guess", hashed_password))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
