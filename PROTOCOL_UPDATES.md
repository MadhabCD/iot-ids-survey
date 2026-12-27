# Protocol updates

Registered protocol: OSF Registries, `osf.io/njvq2`
"Forensic readiness in machine learning based IoT intrusion detection:
a systematic review"

This file records every change made to the registered protocol after
registration, with its date and its reason. It is append-only: entries are
added, never edited or removed. The review reports every entry here in its
deviations section.

---

## 2026-12-27 — before the first search of record

No search of record had been run when these two changes were made.

### 1. Seed set fixed

The 15-paper known-item seed set required by the registered search
validation procedure is recorded in `Seed_Set_15.csv`, committed on this
date.

The seed papers are drawn from the corpus assembled under the earlier,
superseded method, and so are independent of the five registered query
groups. Each one was checked against the inclusion criteria IC1 to IC6
before being accepted into the seed set.

Two candidates were rejected during that check and are named here so the
selection can be audited:

- "Enhancing IoT Forensics with Machine Learning-Based Anomaly Detection"
  — rejected: no DOI, and the venue recorded for it could not be
  identified as a peer-reviewed journal, so IC4 could not be verified.
- "Explainable AI for Forensic Analysis: A Comparative Study of SHAP and
  LIME in Intrusion Detection Models" (10.3390/app15137329) — rejected:
  the study evaluates on UNSW-NB15 only and involves no IoT network,
  device or traffic, so it fails IC1.

### 2. Q5 amended

Assembling the seed set showed that this literature also writes "forensics
readiness" and "forensic-ready". Q5 as registered searched only two
variants and would have missed those two. One seed paper, FoRePlan
(10.1145/3503823.3503891), carries "Forensics Readiness" in its title and
would not have been retrieved by the registered string.

Registered:

    ("forensic readiness" OR "forensically ready")
    AND ("intrusion detection" OR "IoT" OR "Internet of Things")

Amended:

    ("forensic readiness" OR "forensics readiness"
     OR "forensically ready" OR "forensic-ready")
    AND ("intrusion detection" OR "IoT" OR "Internet of Things")

Both strings are recorded in the search log. Q1 to Q4 are unchanged.

### Mirrored to OSF

The OSF registration was still pending approval on this date, so its
Updates facility was not yet available. This entry is to be copied into an
OSF registration update, with the commit hash of this file, once the
registration is approved.
