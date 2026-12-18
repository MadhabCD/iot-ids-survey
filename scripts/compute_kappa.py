#!/usr/bin/env python3
"""Recompute the inter-rater agreement for the 300-record screening round.

Reads only  prisma/evidence/screening/round3_export_2026-11-24/customizations_log.csv
Run from the repository root:   python3 scripts/compute_kappa.py
"""
import csv, io, math, sys, os
from collections import defaultdict

LOG = os.path.join("prisma", "evidence", "screening",
                   "round3_export_2026-11-24", "customizations_log.csv")

def latest_decisions(path):
    rows = list(csv.DictReader(io.open(path, encoding="utf-8-sig")))
    inc = sorted((r for r in rows if r["key"] == "included"),
                 key=lambda r: r["created_at"])
    seen = defaultdict(list)
    for r in inc:
        seen[(r["user_email"], r["article_id"])].append(r["value"])
    return {k: v[-1] for k, v in seen.items()}   # last click wins

def main():
    if not os.path.exists(LOG):
        sys.exit("not found: " + LOG + "  (run from the repository root)")
    final = latest_decisions(LOG)
    reviewers = sorted({u for u, _ in final})
    if len(reviewers) != 2:
        sys.exit("expected two reviewers, found %d" % len(reviewers))
    A, B = reviewers
    arts = sorted({a for _, a in final})
    cell = lambda x, y: sum(1 for a in arts
                            if final.get((A, a)) == x and final.get((B, a)) == y)
    n11, n00, n10, n01 = cell("1", "1"), cell("-1", "-1"), cell("1", "-1"), cell("-1", "1")
    n = n11 + n00 + n10 + n01
    po = (n11 + n00) / n
    pe = ((n11 + n10) / n) * ((n11 + n01) / n) + ((n01 + n00) / n) * ((n10 + n00) / n)
    k = (po - pe) / (1 - pe)
    se = math.sqrt(po * (1 - po) / (n * (1 - pe) ** 2))
    print("records screened by both reviewers : %d" % n)
    print()
    print("                 B include   B exclude")
    print("  A include      %7d     %7d" % (n11, n10))
    print("  A exclude      %7d     %7d" % (n01, n00))
    print()
    print("agreements    : %d" % (n11 + n00))
    print("disagreements : %d" % (n10 + n01))
    print("Po            : %.4f  (%.1f%%)" % (po, po * 100))
    print("Pe            : %.4f" % pe)
    print("Cohen's kappa : %.4f  (95%% CI %.2f to %.2f)" % (k, k - 1.96 * se, k + 1.96 * se))
    return n, n11, n00, n10, n01, po, pe, k

if __name__ == "__main__":
    main()
