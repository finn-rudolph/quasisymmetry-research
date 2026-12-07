"""M155: cross-check of the chart computation.  The checker's equations (dumped by gen/alt1.py at an open branch) are
compared with the brief writer's independent engine (brief/curve_i.py: own series class, own row conversion), file
brief/fin_*.txt.  Usage: compare_brief.py DUMP.json BRIEF_FIN.txt"""
import json
import sys
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check  # noqa: E402  (parser only)

d = json.loads(Path(sys.argv[1]).read_text())
brief = {}
for line in Path(sys.argv[2]).read_text().splitlines():
    if "::" in line and not line.startswith("//"):
        n, _, t = line.partition("::")
        brief[n.strip()] = t.strip()
names = sorted(set(d["vars"]) | {v for t in brief.values() for v in __import__("re").findall(r"[A-Za-z_][A-Za-z0-9_]*", t)})
ctx = fmpq_mpoly_ctx.get(tuple(names), "degrevlex")


def P(txt):
    if txt == "0":
        return ctx.constant(0)
    terms = check.parse_poly_file_text(f"poly X = {txt};")["X"]
    idx = {v: i for i, v in enumerate(names)}
    out = {}
    for co, mono in terms:
        ex = [0] * len(names)
        for v, e in mono.items():
            ex[idx[v]] += e
        out[tuple(ex)] = out.get(tuple(ex), 0) + co
    return ctx.from_dict({k: fmpq(v.numerator, v.denominator) for k, v in out.items() if v != 0})


ok = bad = 0
for n, t in sorted(d["eqs"].items()):
    if n.startswith("Cv"):
        continue
    mine = P(t)
    other = P(brief[n]) if n in brief else ctx.constant(0)
    if mine == other:
        ok += 1
    else:
        bad += 1
        print("DIFFER", n, len(mine), len(other))
extra = [n for n in brief if n not in d["eqs"]]
print(f"{ok} equal, {bad} differ, brief-only: {extra}")
cv = [n for n in d["eqs"] if n.startswith("Cv")]
same = all(P(d["eqs"][n]) == P(d["eqs"]["C3" + n[2:]]) for n in cv)
print(f"Cv[k] == C3[k] for all k: {same}")
sys.exit(0 if bad == 0 and not extra and same else 1)
