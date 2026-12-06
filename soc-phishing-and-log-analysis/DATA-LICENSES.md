# Data sources and licences

This repository contains analysis, redacted excerpts and derived tables only. The full source datasets are not redistributed here. Download them with `scripts/download-datasets.sh`.

## José Nazario Phishing Corpus (phishing-2022)

- Source: <https://monkey.org/~jose/phishing/>
- File used: `phishing-2022` (2022 mailbox)
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Attribution: José Nazario, Phishing Corpus, <https://monkey.org/~jose/phishing/>
- The corpus owner's README states that the files are hand-classified, are representative rather than exhaustive, and should not contain malicious executable attachments. Later mailboxes, including 2022, are not anonymised. Recipient addresses and telephone numbers in the published excerpts have therefore been redacted, and URLs have been defanged.

The full CC BY 4.0 legal code is at the URL above and is also shipped as `LICENSE.txt` alongside the corpus. A copy is downloaded into `data/nazario-LICENSE.txt` by the download script.

## Loghub OpenSSH dataset

- Project: <https://github.com/logpai/loghub>
- Dataset page: [OpenSSH](https://github.com/logpai/loghub/tree/master/OpenSSH)
- Download: [Zenodo record 8196385](https://zenodo.org/records/8196385), file `SSH.tar.gz`
- The log was collected from an OpenSSH server in the authors' lab over about 28 days. Loghub documents 655,146 lines; the file downloaded for this investigation contains 655,147 lines.

Licence notice (from the [Loghub LICENSE](https://github.com/logpai/loghub/blob/master/LICENSE)):

> The datasets are freely available for research or academic work, subject to the following condition: For any usage or distribution of the loghub datasets, please refer to the loghub repository URL (https://github.com/logpai/loghub) and cite the following loghub paper where applicable.
>
> Jieming Zhu, Shilin He, Pinjia He, Jinyang Liu, Michael R. Lyu. Loghub: A Large Collection of System Log Datasets for AI-driven Log Analytics. In ISSRE, 2023.
>
> The above license notice shall be included in all copies of the datasets.

Citation:

Jieming Zhu, Shilin He, Pinjia He, Jinyang Liu, Michael R. Lyu. [Loghub: A Large Collection of System Log Datasets for AI-driven Log Analytics](https://arxiv.org/abs/2008.06448). IEEE International Symposium on Software Reliability Engineering (ISSRE), 2023.
