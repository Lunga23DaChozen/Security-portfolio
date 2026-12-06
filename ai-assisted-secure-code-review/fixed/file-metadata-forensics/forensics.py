"""Read basic metadata from a local file, limited to an allowed directory."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path
from pprint import pprint


def format_time(epoch_time: float) -> str:
    """Convert an epoch timestamp to UTC."""
    return datetime.fromtimestamp(epoch_time, tz=timezone.utc).strftime(
        "%Y-%m-%d %H:%M:%S UTC"
    )


def resolve_in_base(file_path: str, base_dir: Path) -> Path:
    """Return a resolved path if and only if it stays inside ``base_dir``.

    Symlinks are followed, then the final target is checked against the
    allowed directory, so a link that points outside is rejected.
    """
    if not file_path or "\x00" in file_path:
        raise ValueError("File path is empty or contains a null byte.")

    base = base_dir.resolve()
    raw = Path(file_path)
    candidate = raw if raw.is_absolute() else (base / raw)
    resolved = candidate.resolve(strict=False)

    try:
        resolved.relative_to(base)
    except ValueError as exc:
        raise PermissionError(
            "Path is outside the allowed directory. "
            "Pass --base if you intend to examine files in a different folder."
        ) from exc

    if not resolved.is_file():
        if not resolved.exists():
            raise FileNotFoundError(
                "The file does not exist inside the allowed directory."
            )
        raise IsADirectoryError("Path is not a regular file.")

    return resolved


def extract_metadata(file_path: str, base_dir: Path) -> dict[str, object]:
    """Extract metadata from a file that resolves inside ``base_dir``."""
    resolved = resolve_in_base(file_path, base_dir)
    stats = resolved.stat()
    return {
        "File Name": resolved.name,
        "File Type": resolved.suffix,
        "File Size (bytes)": stats.st_size,
        "Metadata Change Time": format_time(stats.st_ctime),
        "Last Modified Time": format_time(stats.st_mtime),
        "Last Accessed Time": format_time(stats.st_atime),
        "Absolute Path": str(resolved),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Read metadata for a file inside an allowed directory "
            "(default: current directory)."
        )
    )
    parser.add_argument(
        "path",
        nargs="?",
        help="File path, relative to --base or an absolute path under --base.",
    )
    parser.add_argument(
        "--base",
        default=".",
        help="Allowed directory. Paths outside this folder are rejected "
        "(default: current directory).",
    )
    args = parser.parse_args(argv)

    if args.path is None:
        try:
            args.path = input("Enter the file path (inside the allowed directory): ")
        except EOFError:
            print("No path provided.", file=sys.stderr)
            return 1

    try:
        metadata = extract_metadata(args.path, Path(args.base))
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except (PermissionError, IsADirectoryError, ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    pprint(metadata)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
