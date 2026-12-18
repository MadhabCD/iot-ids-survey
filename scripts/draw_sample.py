#!/usr/bin/env python3
"""Redraw the 300-record screening sample with the seed used in the article.

Reads only  prisma/evidence/search/round1_export_2026-11-20/articles.ris
Run from the repository root:   python3 scripts/draw_sample.py
"""
import io, os, re, random, sys

RIS  = os.path.join("prisma", "evidence", "search",
                    "round1_export_2026-11-20", "articles.ris")
SEED = 20261123
SIZE = 300

def norm_doi(d):
    d = (d or "").lower().strip()
    return re.sub(r"\s+", "", re.sub(r"^https?://(dx\.)?doi\.org/", "", d))

def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"&#x[0-9a-fA-F]+;", " ", t or "").lower())

def main():
    if not os.path.exists(RIS):
        sys.exit("not found: " + RIS + "  (run from the repository root)")
    raw = io.open(RIS, encoding="utf-8", errors="replace").read()
    blocks = [b for b in raw.split("ER  -") if "AN  - rayyan-" in b]
    tag = lambda b, t: (re.search(r"(?m)^" + t + r"\s{2}-\s*(.*)$", b) or [None, ""])
    get = lambda b, t: (re.search(r"(?m)^" + t + r"\s{2}-\s*(.*)$", b).group(1).strip()
                        if re.search(r"(?m)^" + t + r"\s{2}-\s*(.*)$", b) else "")
    recs = [dict(rid=get(b, "AN"), title=get(b, "TI"), doi=norm_doi(get(b, "DO")),
                 decided="RAYYAN-INCLUSION" in b) for b in blocks]
    print("records in export            : %d" % len(recs))
    pool = [r for r in recs if not r["decided"]]
    print("not screened in round 1      : %d" % len(pool))
    # round 2 used 100 of these; they are listed in the round-2 export
    r2 = os.path.join("prisma", "evidence", "screening",
                      "round2_export_2026-11-23", "articles.csv")
    used = set()
    if os.path.exists(r2):
        import csv
        for row in csv.DictReader(io.open(r2, encoding="utf-8-sig")):
            used.add(norm_title(row["title"]))
    pool = [r for r in pool if norm_title(r["title"]) not in used]
    print("after removing round 2       : %d" % len(pool))
    seen, frame = set(), []
    for r in pool:
        k = r["doi"] or "T:" + norm_title(r["title"])
        if k in seen:
            continue
        seen.add(k); frame.append(r)
    print("sampling frame               : %d" % len(frame))
    random.seed(SEED)
    sample = random.sample(frame, SIZE)
    print("drawn with seed %d      : %d" % (SEED, len(sample)))
    out = "sample_300_redrawn.csv"
    import csv as _csv
    with io.open(out, "w", encoding="utf-8", newline="") as f:
        w = _csv.writer(f); w.writerow(["rayyan_id", "doi", "title"])
        for r in sample:
            w.writerow([r["rid"], r["doi"], r["title"]])
    print("written                      : %s" % out)

if __name__ == "__main__":
    main()
