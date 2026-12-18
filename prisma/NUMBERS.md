# PRISMA evidence pack — Paper C

**Investigator-Centered Real-Time IoT IDS Using ML and XAI: A Systematic Survey and Framework**
Target venue: IEEE Access. Prepared 24 November 2026.

Every number this article reports about study selection is listed below with the file
that produces it and the arithmetic that checks it. All figures were recomputed from the
source files on 24 November 2026 and reconcile exactly. Nothing here is taken from an
earlier draft or restated from memory.

---

## 1. The corpus (Figure 3)

Source: `evidence/corpus/Survey_Paper_01_Table_1_Categorized.xlsx`
Cross-check: `evidence/corpus/Survey_paper_01_file_list.csv`

| Quantity | Value | How it is obtained |
|---|---|---|
| Records retrieved | 192 | rows in the categorized table; the file list holds the same 192 PDFs |
| Duplicate records removed | 2 | rows whose `Duplicate check` column is not `None` |
| Records retained | 190 | 192 − 2 |
| Core synthesis records | 82 | priority `High`, duplicates excluded |
| Supporting synthesis records | 67 | priority `Medium`, duplicates excluded |
| Contextual records | 41 | priority `Low`, duplicates excluded |

Check: 82 + 67 + 41 = 190

The two duplicates are named in the source file:

- SL 22 (High) — Possible duplicate of SL 4
- SL 189 (Medium) — Possible duplicate of SL 133

Before duplicate removal the priority counts are High 83, Medium 68, Low 41. One duplicate
falls in each of the first two groups, which gives 82, 67 and 41.

**Note on the earlier submission.** The ACM submission CSUR-2026-0991 reported 198
identified, 196 retained, 87 core, 68 supporting and 41 contextual. Those figures do not
reconcile with the retrieved files. The counts above do. The difference of six records is
most likely explained by records cited in the bibliography but never retrieved as corpus
PDFs, such as the dataset papers and the methodological references.

---

## 2. The verification search

Source: `evidence/search/Search_Log_FINAL.xlsx` and `evidence/search/round1_export_2026-11-20/`

| Source | Records |
|---|---|
| SpringerLink | 4,660 |
| ScienceDirect | 3,752 |
| IEEE Xplore | 1,910 |
| Scopus | 1,906 |
| ACM Digital Library | 1,024 |
| **Total identified** | **13,252** |

| Step | Value | Arithmetic |
|---|---|---|
| ACM records removed before screening | 1,024 | export requires a paid account |
| Records imported into Rayyan | 12,228 | 13,252 − 1,024 |
| Duplicates removed | 5,008 | Rayyan resolution, three passes plus manual review |
| **Unique records** | **7,220** | 12,228 − 5,008 |

Check: `articles.ris` in the export holds 7,220 records.

---

## 3. The screened sample

| Step | Value | Arithmetic |
|---|---|---|
| Unique records | 7,220 | |
| Records used in calibration rounds 1 and 2 | 204 | 104 + 100 |
| Records untouched | 7,016 | 7,220 − 204 |
| Records sharing a DOI with another record | 57 | removed from the sampling frame only |
| **Sampling frame** | **6,959** | 7,016 − 57 |
| Records sampled | 300 | random, fixed seed 20261123 |

The sample is reproducible: `scripts/draw_sample.py` redraws the same 300 records from
`articles.ris` with the stated seed.

---

## 4. Inter-rater agreement

Source: `evidence/screening/round3_export_2026-11-24/customizations_log.csv`

|  | Reviewer B: Include | Reviewer B: Exclude | Total |
|---|---|---|---|
| **Reviewer A: Include** | 52 | 29 | 81 |
| **Reviewer A: Exclude** | 17 | 202 | 219 |
| **Total** | 69 | 231 | 300 |

- Observed agreement Po = (52 + 202) / 300 = 0.846667 = 84.7 %
- Expected agreement Pe = 0.6242
- **Cohen's kappa = (0.846667 − 0.6242) / (1 − 0.6242) = 0.592**
- 95 % confidence interval 0.483 to 0.7
- Agreements 254, disagreements 46

Both reviewers screened all 300 records with Rayyan blind mode enabled. The log shows
the second reviewer began after the first had finished, and the first made no change after
that point. `scripts/compute_kappa.py` recomputes the table and kappa from the log.

---

## 5. Resolution and the eligible share

Source: `evidence/screening/Disagreements_46_resolved.xlsx`

| Quantity | Value |
|---|---|
| Disagreements resolved | 46 |
| Resolved to Include | 34 |
| Resolved to Exclude | 12 |
| **Eligible in the sample** | **86** (52 agreed + 34 resolved) |
| Share of the sample | 28.7 % (95 % CI 23.5 to 33.8 %) |
| Estimated eligible records in the frame of 6,959 | 1,995 (95 % CI 1,639 to 2,351) |

Kappa is unaffected by the resolution: it is computed from the independent blind decisions
recorded before any discussion.

---

## 6. What the verification search does not establish

Of the 192 records retrieved for the corpus, **54** appear in the de-duplicated
set of the verification search. The search is therefore not a complete coverage check on
the corpus. Two reasons are recorded in the article: the 1,024 ACM Digital Library records
could not be exported, and Google Scholar, which contributed to the original retrieval, was
not searched again.

---

## 7. Limitations disclosed in the article

1. Per-source identification counts for the corpus retrieval were not preserved, so
   identification is reported as a single combined total.
2. Relevance was assessed during retrieval rather than as a separately recorded stage, so
   no intermediate exclusion count exists for corpus construction.
3. The 1,024 ACM Digital Library records of the verification search were counted but could
   not be exported.
4. The 7,220 unique records were not screened exhaustively; a random sample of 300 was
   screened to estimate the eligible share.

---

## 8. Reproducing every number

```
python3 scripts/verify_all.py
```

The script reads only the files in `evidence/` and prints each quantity above with a pass
or fail against the value reported in the article. It exits non-zero if any check fails.
