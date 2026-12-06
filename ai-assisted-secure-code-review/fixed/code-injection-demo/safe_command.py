"""Run a single allow-listed command from a local text file.

The original classroom scripts used exec() on the file contents, which is
code injection (CWE-94). This module parses a command name and calls a
function from an allow-list. Anything else is rejected.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Callable
from pathlib import Path


def hack() -> None:
    print("Hack function executed!")


# Add new commands here rather than executing user-supplied code.
ALLOWED_COMMANDS: dict[str, Callable[[], None]] = {
    "hack": hack,
}


def parse_command(text: str) -> str:
    """Return an allow-listed command name, or raise ValueError."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        raise ValueError("Command file is empty.")
    if len(lines) != 1:
        raise ValueError("Command file must contain a single command.")

    token = lines[0]
    if token.endswith("()") and token.count("(") == 1 and token.count(")") == 1:
        token = token[:-2].strip()

    if not token.isidentifier() or token not in ALLOWED_COMMANDS:
        raise ValueError("Command is not on the allow-list.")
    return token


def run_command_file(path: Path, base_dir: Path) -> None:
    base = base_dir.resolve()
    resolved = path if path.is_absolute() else (base / path)
    resolved = resolved.resolve(strict=False)
    try:
        resolved.relative_to(base)
    except ValueError as exc:
        raise PermissionError("Command file is outside the allowed directory.") from exc
    if not resolved.is_file():
        raise FileNotFoundError(f"Command file not found: {path.name}")

    text = resolved.read_text(encoding="utf-8")
    command = parse_command(text)
    ALLOWED_COMMANDS[command]()


def main(argv: list[str] | None = None, default_file: str = "hack1.txt") -> int:
    parser = argparse.ArgumentParser(
        description="Run one allow-listed command from a text file (no exec)."
    )
    parser.add_argument(
        "command_file",
        nargs="?",
        default=default_file,
        help=f"Text file containing a single allow-listed command (default: {default_file}).",
    )
    parser.add_argument(
        "--base",
        default=".",
        help="Allowed directory for the command file (default: current directory).",
    )
    args = parser.parse_args(argv)

    try:
        run_command_file(Path(args.command_file), Path(args.base))
    except (ValueError, FileNotFoundError, PermissionError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print("Command completed successfully.")
    return 0
