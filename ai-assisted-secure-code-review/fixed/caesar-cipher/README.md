# Caesar cipher (15-character shift) (fixed)

Encodes letters with a fixed shift of 15. Numbers, spaces and punctuation stay unchanged.

## Usage

```
python cipher.py
python cipher.py "Hello, world"
```

The script prints a warning that this is not modern encryption, then the original and encoded text. Messages longer than 4,096 characters are rejected.

## What changed from the original

- A visible warning that a Caesar cipher must not be used to protect secrets.
- A length limit, so a huge paste cannot stall the teaching script.
- The input is documented as data to shift, not code to execute (the original already did this; the review confirmed there was no injection path).

## Scenario

A teaching example of a classical substitution cipher. It is not modern encryption and is not suitable for protecting real secrets. That limitation is an accepted risk of the exercise, not a bug to "fix" by inventing a real cipher here.

From HyperionDev bootcamp Level 2, then reviewed in this repository.
