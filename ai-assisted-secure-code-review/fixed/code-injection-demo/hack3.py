"""Allow-listed command runner (fixed replacement for the exec() demo)."""

from safe_command import main

if __name__ == "__main__":
    raise SystemExit(main(default_file="hack3.txt"))
