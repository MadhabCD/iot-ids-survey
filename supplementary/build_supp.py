import openpyxl, re, collections

SRC='/home/claude/build2/Paper_C/prisma/evidence/corpus/Survey_Paper_01_Table_1_Categorized.xlsx'
ws=openpyxl.load_workbook(SRC).active
rows=[[c.value for c in r] for r in ws.iter_rows(min_row=2) if r[1].value]

ROLE={'High':'Core','Medium':'Supporting','Low':'Contextual'}
# Two duplicates are flagged in the source file. A third, SL 13, is the same
# record as SL 12 (same PDF file name, SL 12's copy carrying a browser's second
# -download suffix) and is caught here by title normalisation. The spreadsheet
# itself is left untouched; the rule is applied at read time.
def _norm(t):
    t=re.sub(r'\(\d+\)\s*$','',str(t or '').strip())
    return re.sub(r'\s+',' ',re.sub(r'[^a-z0-9]+',' ',t.lower())).strip()
kept, _seen = [], set()
for r in sorted(rows, key=lambda r:int(r[0])):
    if str(r[6]).strip()!='None': continue
    k=_norm(r[1])
    if k in _seen: continue
    _seen.add(k); kept.append(r)
assert len(kept)==189, len(kept)

# category -> manuscript sections, applied as a rule (stated in the table note)
SEC={
 'Federated Learning for IoT IDS':            'IV-C',
 'IoT Intrusion Detection (ML-based)':        'IV-A',
 'IoT Intrusion Detection (DL-based)':        'IV-B',
 'Explainable AI for Intrusion Detection':    'V-B, V-C',
 'XAI-based IoT / Network Forensics':         'V-D, VI',
 'Datasets / Benchmark Papers':               'VII-A',
}

def esc(s):
    s=str(s or '').strip()
    for a,b in [('\\','\\textbackslash{}'),('&','\\&'),('%','\\%'),('$','\\$'),
                ('#','\\#'),('_','\\_'),('{','\\{'),('}','\\}'),('~','\\textasciitilde{}'),
                ('^','\\textasciicircum{}')]:
        s=s.replace(a,b)
    return s

core=[r for r in kept if str(r[4]).strip()=='High']
assert len(core)==82, len(core)

# ---------------- S1 ----------------
s1=[]
for r in sorted(kept, key=lambda r:int(r[0])):
    s1.append(f"{int(r[0])} & {esc(r[1])} & {esc(r[2])} & {ROLE[str(r[4]).strip()]} \\\\")
S1="\n".join(s1)

# ---------------- S2 ----------------
s2=[]
for r in sorted(core, key=lambda r:int(r[0])):
    cat=str(r[2]).strip()
    s2.append(f"{int(r[0])} & {esc(r[1])} & {esc(cat)} & {SEC[cat]} \\\\")
S2="\n".join(s2)
counts=collections.Counter(str(r[2]).strip() for r in core)

# ---------------- S3 ----------------
S3_ROWS=[
 ("Table 6", "Category", "Classification label carried by the record in the review database. Each core record carries exactly one label, so the six rows partition the 82 core records.", "82 core records"),
 ("Table 6", "n", "Count of core records holding that label.", "82 core records"),
 ("Table 6", "\\% of 82", "n divided by 82, rounded to the nearest integer.", "82 core records"),
 ("Table 7", "SHAP", "Record counts under \\emph{names} when the string ``SHAP'' or ``Shapley'' appears anywhere in its full text.", "81 core records"),
 ("Table 7", "LIME", "As above for ``LIME'' or ``local interpretable model-agnostic''.", "81 core records"),
 ("Table 7", "Attention-based explanation", "As above for ``attention'' used to explain a prediction, not merely as a model layer. Hits were read to apply that distinction.", "81 core records"),
 ("Table 7", "Grad-CAM", "As above for ``Grad-CAM'' or ``gradient-weighted class activation''.", "81 core records"),
 ("Table 7", "DeepLIFT", "As above for ``DeepLIFT''.", "81 core records"),
 ("Table 7", "Integrated Gradients", "As above for ``integrated gradients''.", "81 core records"),
 ("Table 7", "Counterfactual explanation", "As above for ``counterfactual'' used of an explanation.", "81 core records"),
 ("Table 7", "Anchors", "As above for ``Anchors'' used as the explanation method of Ribeiro \\emph{et al.}", "81 core records"),
 ("Table 7", "Applies Anchors or counterfactual explanation", "Record counts only when the method is part of the study's own pipeline, not its discussion of other work. Every hit from the two rows above was read in full to decide this.", "81 core records"),
 ("Table 7", "Evaluates explanation quality quantitatively", "Record counts when it reports a numerical fidelity, faithfulness or stability score for its own explanations. Visual inspection or a qualitative claim does not count.", "81 core records"),
 ("Table 7", "Reports explanation generation time", "Record counts when it reports a time or latency figure for producing an explanation, as distinct from model inference time.", "81 core records"),
 ("Table 7", "Reports any timing or resource measurement", "Record counts when it reports any latency, throughput, memory or energy measurement.", "81 core records"),
 ("Table 7", "Reports cross-dataset evaluation", "Record counts when a model trained on one dataset is evaluated on a different dataset. Train/test splits of one dataset do not count.", "81 core records"),
 ("Table 7", "Implements evidence integrity", "Record counts when hashing, signing or a chain-of-custody record is implemented as a working component, not described as future work or a design note.", "81 core records"),
]
S3="\n".join(f"{esc(a)} & {esc(b)} & {c} & {esc(d)} \\\\" for a,b,c,d in S3_ROWS)

open('S1_rows.tex','w').write(S1)
open('S2_rows.tex','w').write(S2)
open('S3_rows.tex','w').write(S3)
print("S1 rows:", len(s1), "| S2 rows:", len(s2), "| S3 rows:", len(S3_ROWS))
print("S2 category totals:", dict(counts), "sum", sum(counts.values()))
