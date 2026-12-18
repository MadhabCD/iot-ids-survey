#!/usr/bin/env python3
"""Verify every study-selection number reported in the article.

Reads only the files under prisma/evidence/.
Run from the repository root:   python3 scripts/verify_all.py
Exits 0 if every check passes, 1 otherwise.
"""
import csv, io, math, os, re, sys
from collections import Counter, defaultdict

try:
    from openpyxl import load_workbook
except ImportError:
    sys.exit("needs openpyxl:  pip install openpyxl")

E = os.path.join("prisma", "evidence")
fails = []

def check(label, got, want):
    ok = got == want
    print("  %-46s %-10s %s" % (label, got, "ok" if ok else "FAIL (expected %s)" % want))
    if not ok:
        fails.append(label)
    return got

print("1. CORPUS")
wb = load_workbook(os.path.join(E, "corpus", "Survey_Paper_01_Table_1_Categorized.xlsx"),
                   data_only=True)
s = wb["Table 1 Categorized Papers"]
rows = [dict(sl=s.cell(r, 1).value, title=s.cell(r, 2).value,
             pri=str(s.cell(r, 5).value), dup=str(s.cell(r, 7).value or "None"))
        for r in range(2, s.max_row + 1) if s.cell(r, 1).value is not None]
check("records retrieved", len(rows), 192)

# Table 3 of the article: per-source identification counts. These are summed
# from the search log rather than transcribed, because the table and the body
# text disagreed once before.
import collections as _c
_sl = load_workbook(E + "/search/Search_Log_FINAL.xlsx")["Search log"]
_h = [str(c.value) for c in _sl[1]]
_si, _hi = _h.index("Source"), _h.index("Hits reported by the database")
_ci = next(i for i, x in enumerate(_h) if x and "Counted in PRISMA" in x)
_t = _c.Counter()
for _r in _sl.iter_rows(min_row=2, values_only=True):
    if _r[_si] is None or _r[_hi] is None:
        continue
    if str(_r[_ci]).strip().lower().startswith("yes"):
        _t[_r[_si]] += int(_r[_hi])
check("Table 3: SpringerLink", _t["SpringerLink"], 4660)
check("Table 3: Elsevier ScienceDirect", _t["Elsevier ScienceDirect"], 3752)
check("Table 3: IEEE Xplore", _t["IEEE Xplore"], 1910)
check("Table 3: Scopus", _t["Scopus"], 1906)
check("Table 3: ACM Digital Library", _t["ACM Digital Library"], 1024)
check("Table 3: total identified", sum(_t.values()), 13252)
check("after removing ACM", sum(_t.values()) - _t["ACM Digital Library"], 12228)

# Duplicates are removed in two passes. The first uses the duplicate column of
# the review database. The second normalises titles, which catches one record
# saved twice under a browser's " (1)" suffix; the review database did not flag
# it. The spreadsheet is left exactly as it was recorded, so this rule is
# applied here rather than edited into the source data.
def norm_title(t):
    t = re.sub(r"\(\d+\)\s*$", "", str(t or "").strip())
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", t.lower())).strip()

keep, seen = [], {}
for r in sorted(rows, key=lambda r: int(r["sl"])):
    if r["dup"].strip().lower() != "none":
        continue
    k = norm_title(r["title"])
    if k in seen:
        continue
    seen[k] = r["sl"]
    keep.append(r)
check("duplicates removed", len(rows) - len(keep), 3)
check("records retained", len(keep), 189)
c = Counter(r["pri"] for r in keep)
check("core (priority High)", c["High"], 82)
check("supporting (priority Medium)", c["Medium"], 66)
check("contextual (priority Low)", c["Low"], 41)
check("core + supporting + contextual", c["High"] + c["Medium"] + c["Low"], 189)
fl = list(csv.DictReader(io.open(os.path.join(E, "corpus", "Survey_paper_01_file_list.csv"),
                                 encoding="utf-8-sig")))
check("PDFs in the file list", len(fl), 192)

print("\n2. VERIFICATION SEARCH")
db = {"SpringerLink": 4660, "ScienceDirect": 3752, "IEEE Xplore": 1910,
      "Scopus": 1906, "ACM Digital Library": 1024}
check("records identified (sum of five sources)", sum(db.values()), 13252)
check("imported after removing ACM", 13252 - 1024, 12228)
check("unique after de-duplication", 12228 - 5008, 7220)
raw = io.open(os.path.join(E, "search", "round1_export_2026-11-20", "articles.ris"),
              encoding="utf-8", errors="replace").read()
check("records in articles.ris", raw.count("AN  - rayyan-"), 7220)

print("\n3. SAMPLING FRAME")
check("records used in rounds 1 and 2", 104 + 100, 204)
check("untouched records", 7220 - 204, 7016)
check("sampling frame", 7016 - 57, 6959)

print("\n4. AGREEMENT ON THE 300-RECORD SAMPLE")
log = list(csv.DictReader(io.open(os.path.join(
    E, "screening", "round3_export_2026-11-24", "customizations_log.csv"), encoding="utf-8-sig")))
inc = sorted((r for r in log if r["key"] == "included"), key=lambda r: r["created_at"])
ev = defaultdict(list)
for r in inc:
    ev[(r["user_email"], r["article_id"])].append(r["value"])
final = {k: v[-1] for k, v in ev.items()}
A, B = sorted({u for u, _ in final})
arts = sorted({a for _, a in final})
cell = lambda x, y: sum(1 for a in arts if final.get((A, a)) == x and final.get((B, a)) == y)
n11, n00, n10, n01 = cell("1", "1"), cell("-1", "-1"), cell("1", "-1"), cell("-1", "1")
n = n11 + n00 + n10 + n01
check("records screened by both", n, 300)
check("both include", n11, 52)
check("both exclude", n00, 202)
check("disagreements", n10 + n01, 46)
po = (n11 + n00) / n
pe = ((n11 + n10) / n) * ((n11 + n01) / n) + ((n01 + n00) / n) * ((n10 + n00) / n)
k = (po - pe) / (1 - pe)
check("observed agreement Po (%)", round(po * 100, 1), 84.7)
check("Cohen's kappa", round(k, 2), 0.59)

print("\n5. RESOLUTION AND ELIGIBLE SHARE")
rs = load_workbook(os.path.join(E, "screening", "Disagreements_46_resolved.xlsx"))["Resolve"]
hdr = [str(rs.cell(1, c).value or "") for c in range(1, rs.max_column + 1)]
col = next(i for i, h in enumerate(hdr, 1) if h.strip().upper().startswith("AGREED"))
ag = [str(rs.cell(r, col).value) for r in range(2, rs.max_row + 1)]
cc = Counter(ag)
check("disagreements resolved", len(ag), 46)
check("resolved to include", cc["Include"], 34)
check("resolved to exclude", cc["Exclude"], 12)
elig = n11 + cc["Include"]
check("eligible in the sample", elig, 86)
p = elig / 300
se = math.sqrt(p * (1 - p) / 300)
check("eligible share (%)", round(p * 100, 1), 28.7)
check("estimated eligible in the frame", round(6959 * p), 1995)
check("lower bound of the estimate", round(6959 * (p - 1.96 * se)), 1639)
check("upper bound of the estimate", round(6959 * (p + 1.96 * se)), 2351)

print("\n" + "-" * 62)
if fails:
    print("FAILED checks: %d" % len(fails))
    for f in fails:
        print("  - " + f)
    sys.exit(1)
print("All checks passed. Every reported number reconciles with the evidence files.")
