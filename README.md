# Investigator-Centered Real-Time IoT IDS Using ML and XAI

A systematic survey of machine learning, deep learning, federated learning and explainable
AI approaches to IoT intrusion detection, read from the position of the investigator who
has to act on an alert.

This repository holds the manuscript source, the figures, and the evidence behind every
number the article reports about study selection. Three scripts recompute those numbers
from the evidence files, so any reader can check them without taking the article's word.

**Status: under review. Nothing here is peer reviewed yet.**

> Evidence files and replication scripts for a systematic review of forensic
readiness in machine learning based IoT intrusion detection. Protocol
registered at osf.io/njvq2

---

## Verify the numbers

```bash
python3 -m pip install openpyxl
python3 scripts/verify_all.py       # 25 checks against the evidence files
python3 scripts/compute_kappa.py    # the agreement table and Cohen's kappa
python3 scripts/draw_sample.py      # redraws the same 300 records from the seed
```

`verify_all.py` exits non-zero if any check fails. `draw_sample.py` reproduces the screened
sample exactly: all 300 records match the ones actually screened.

---

## What the article reports

**Corpus.** 192 records retrieved from IEEE Xplore, the ACM Digital Library, SpringerLink,
ScienceDirect, Scopus and Google Scholar between 2015 and November 2026, with backward and
forward citation searching. Three duplicates removed. 189 records retained, grouped into 82
core, 66 supporting and 41 contextual records. All corpus-level results are computed over
the 82 core records.

**Verification search.** A later search of five databases returned 13,252 records. The
1,024 ACM records could not be exported. After de-duplication, 7,220 unique records
remained.

**Screening.** A random sample of 300 records, drawn with seed 20261123 from a frame of
6,959, was screened independently by two reviewers in blind mode. Agreement was 84.7 per
cent and Cohen's kappa 0.59 (95 per cent CI 0.48 to 0.70). The 46 disagreements were
resolved by discussion. 86 of the 300 met the criteria, which puts an estimated 1,995
eligible records in the frame (95 per cent CI 1,639 to 2,351).

`prisma/NUMBERS.md` traces each figure to the file that produces it.

---

## What this review does not claim

The corpus was assembled before the verification search was run, so that search is not a
complete coverage check on it. Of the 192 retrieved records, 54 appear in the search's
de-duplicated set; the 1,024 ACM records were not exportable and Google Scholar was not
searched again.

Relevance was assessed as records were retrieved, so there is no separate screening-stage
exclusion count for the corpus. Figure 3 shows identification and relevance assessment as a
single stage and says so in its caption.

The 7,220 records of the verification search were not screened exhaustively. The corpus is
a selected subset of a larger eligible literature, and the article says so rather than
claiming exhaustive coverage.

---

## Layout

```
manuscript/     LaTeX source, bibliography, figures
prisma/         PRISMA text, Fig. 3 in two forms, NUMBERS.md
  evidence/     the files the scripts read
scripts/        verify_all.py, compute_kappa.py, draw_sample.py
docs/           project website (GitHub Pages)
```

To build the PDF you also need `eaccess.cls` from the IEEE Access author template. It is
not redistributed here.

---

## About the evidence files

The Rayyan screening logs carry `reviewer_A` and `reviewer_B` in place of the reviewers'
email addresses. The resolution sheet names them, because the two reviewers are the first
two authors of the paper; its last column holds their working notes in Bengali. Abstracts
have been removed from the exported record tables, and the raw database exports are not
redistributed, because that text is the publishers'.
Bibliographic metadata — titles, authors, DOIs, venues — is retained so the search and the
de-duplication can be checked. The full exports are held by the authors and can be supplied
to editors or reviewers on request.

---

## Citation

Not yet published. Please do not cite this repository as a published work. If you need to
refer to it before publication, cite it as an unpublished manuscript and link to this
repository.

---

## License

No license has been chosen yet. Until one is added, all rights are reserved and the
contents are provided for review and verification only.
