# bcrypt password hash (fixed)

Hashes a password with bcrypt, using an explicit work factor (`rounds=12`) and a check that the password fits bcrypt's 72-byte limit. When you run the script with no arguments it generates a throwaway demo password, so no credential is hardcoded in the source.

## Usage

```
pip install -r requirements.txt
python password_hash.py
python password_hash.py --password 'your-test-password' --rounds 12
```

A password longer than 72 bytes, or a work factor below 10, is rejected.

## What changed from the original

- `bcrypt.gensalt(rounds=12)` sets the cost rather than relying on the library default.
- Passwords longer than 72 bytes are rejected instead of being silently truncated.
- The demo no longer embeds a password string in the source. Use `--password` if you want to supply one.
- `bcrypt.checkpw` is kept for verification (it already compares in constant time).

## Scenario

Shows how a login system should store passwords: never in plaintext, always salted, with a slow hash so guessing is expensive. This remains a demonstration script, not a full authentication service.

From HyperionDev bootcamp Project A, then reviewed and hardened in this repository.
