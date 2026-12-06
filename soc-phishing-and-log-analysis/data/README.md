# Datasets (not stored in this repository)

The raw mailbox and the full OpenSSH log are too large to keep in the repo, and the Loghub licence asks that any copy of the datasets includes the licence notice and citation. Download them locally instead:

```bash
./scripts/download-datasets.sh
```

That script pulls:

- `SSH.log` — Loghub OpenSSH dataset from [Zenodo record 8196385](https://zenodo.org/records/8196385) (`SSH.tar.gz`, SHA-256 `296610a35773f58b7c295e5407fc5ccdf48beb3c544fc14a6309addf904a2712`)
- `phishing-2022` — José Nazario Phishing Corpus, 2022 mailbox, from [monkey.org/~jose/phishing](https://monkey.org/~jose/phishing/) (SHA-256 `a6291e2cb990204766fce425423949b403cce4ae6a660fc8d08812e40a063fa7`)

Licence texts are fetched into this folder as well. See [DATA-LICENSES.md](../DATA-LICENSES.md).
