#!/usr/bin/env bash
# Download the public datasets used in this investigation.
# Run from the repository root. Files are saved under data/ and are not
# committed (see .gitignore). Requires curl and sha256sum.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DATA="$ROOT/data"
mkdir -p "$DATA"

SSH_URL="https://zenodo.org/records/8196385/files/SSH.tar.gz?download=1"
SSH_SHA256="296610a35773f58b7c295e5407fc5ccdf48beb3c544fc14a6309addf904a2712"
PHISH_URL="https://monkey.org/~jose/phishing/phishing-2022"
PHISH_SHA256="a6291e2cb990204766fce425423949b403cce4ae6a660fc8d08812e40a063fa7"
LICENSE_URL="https://monkey.org/~jose/phishing/LICENSE.txt"
README_URL="https://monkey.org/~jose/phishing/README.txt"
LOGHUB_LICENSE_URL="https://raw.githubusercontent.com/logpai/loghub/master/LICENSE"

check_sha() {
  local file="$1" expected="$2"
  local got
  got="$(sha256sum "$file" | awk '{print $1}')"
  if [ "$got" != "$expected" ]; then
    echo "Checksum mismatch for $file" >&2
    echo "  expected $expected" >&2
    echo "  got      $got" >&2
    exit 1
  fi
}

if [ ! -f "$DATA/SSH.log" ]; then
  echo "Downloading Loghub OpenSSH dataset from Zenodo..."
  curl -fL --retry 3 -o "$DATA/SSH.tar.gz" "$SSH_URL"
  check_sha "$DATA/SSH.tar.gz" "$SSH_SHA256"
  tar -xzf "$DATA/SSH.tar.gz" -C "$DATA"
  rm -f "$DATA/SSH.tar.gz"
else
  echo "data/SSH.log already present, skipping download."
fi

if [ ! -f "$DATA/phishing-2022" ]; then
  echo "Downloading Nazario phishing-2022 mailbox..."
  curl -fL --retry 3 -o "$DATA/phishing-2022" "$PHISH_URL"
  check_sha "$DATA/phishing-2022" "$PHISH_SHA256"
else
  echo "data/phishing-2022 already present, skipping download."
fi

curl -fsSL -o "$DATA/nazario-LICENSE.txt" "$LICENSE_URL"
curl -fsSL -o "$DATA/nazario-README.txt" "$README_URL"
curl -fsSL -o "$DATA/loghub-LICENSE.txt" "$LOGHUB_LICENSE_URL"

echo "Done. Datasets are in data/"
ls -lh "$DATA/SSH.log" "$DATA/phishing-2022"
