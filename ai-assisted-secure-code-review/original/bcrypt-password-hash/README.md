# bcrypt password hash

Hashes a demo password with bcrypt (random salt) and checks a correct and an incorrect guess.

## Usage

```
pip install -r requirements.txt
python password_hash.py
```

## Scenario

Shows how a login system should store passwords: never in plaintext, always salted, with a slow hash so guessing is expensive. The sample string in the script is a demo only.

From HyperionDev bootcamp Project A.
