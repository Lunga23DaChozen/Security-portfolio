#!/usr/bin/env bash
# Run bandit, semgrep and pip-audit against a tree of this repository.
# Usage (from the repository root):
#   ./scripts/run-scans.sh original outputs/before
#   ./scripts/run-scans.sh fixed outputs/after
set -euo pipefail

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  sed -n '2,5p' "$0"
  exit 0
fi

TARGET="${1:-original}"
OUT="${2:-outputs/before}"

if [[ ! -d "$TARGET" ]]; then
  echo "No such directory: $TARGET" >&2
  echo "Run this script from the repository root." >&2
  exit 1
fi

mkdir -p "$OUT"

need() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "Missing tool: $1" >&2
    echo "Install bandit, semgrep and pip-audit in a virtual environment, then retry." >&2
    exit 1
  fi
}

need bandit
need semgrep
need pip-audit

{
  echo "Scan date: $(date '+%d %B %Y %H:%M %Z')"
  echo "Python: $(python3 --version | awk '{print $2}')"
  echo "bandit: $(bandit --version 2>/dev/null | head -n 1)"
  echo "semgrep: $(semgrep --version 2>/dev/null)"
  echo "pip-audit: $(pip-audit --version 2>/dev/null | awk '{print $2}')"
  echo "Rulesets: bandit default; semgrep p/python and p/security-audit"
  echo "Target: $TARGET"
} > "$OUT/tool-versions.txt"

bandit -r "$TARGET" -f txt -o "$OUT/bandit.txt" --exit-zero
bandit -r "$TARGET" -f json -o "$OUT/bandit.json" --exit-zero

# Semgrep exits 0 even when it reports findings unless --error is set.
semgrep --config p/python --config p/security-audit \
  --metrics off --quiet \
  --text --output "$OUT/semgrep.txt" \
  "$TARGET" || true

semgrep --config p/python --config p/security-audit \
  --metrics off --quiet \
  --json --output "$OUT/semgrep.json" \
  "$TARGET" || true

REQ="$TARGET/bcrypt-password-hash/requirements.txt"
if [[ -f "$REQ" ]]; then
  pip-audit -r "$REQ" --progress-spinner off -f json -o "$OUT/pip-audit.json" || true
  {
    echo "pip-audit $(pip-audit --version 2>/dev/null | awk '{print $2}')"
    echo "Requirement file: $REQ"
    echo
    pip-audit -r "$REQ" --progress-spinner off -f columns || true
    echo
    echo "JSON summary:"
    cat "$OUT/pip-audit.json"
  } > "$OUT/pip-audit.txt" 2>&1
  pip-audit -r "$REQ" --progress-spinner off -f markdown > "$OUT/pip-audit.md" 2>&1 || true
fi

echo "Wrote scan outputs under $OUT"
