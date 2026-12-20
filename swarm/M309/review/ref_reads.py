"""M309 referee: which b, f does each m-row read on the constant-data circle at n = 0, with only I2 = pp = 0 and
beta_1 = 0 imposed (no other fibre relation)?  Lemma (REVIEW.md): rows m read b, f only through degree m - 2.
Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_reads.py
"""
import json
import re
from flint import fmpq
from flint import fmpq_mpoly_ctx
d = json.load(open("scratch/M309_ref/myrows_7.json"))
names = d.pop("names")
ctx = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ctx.gens()))
zero = ctx.constant(0)
ok = True
for m in range(2, 8):
    for j in range(m):
        p = ctx.from_dict({}) if False else None
        s = d[f"c{m}{j}"]
        # parse via eval in the flint context
        s2 = re.sub(r"(?<![\^\w])(\d+)", r"Q(\1)", s).replace("^", "**")
        p = eval(s2, {"Q": lambda n: ctx.constant(fmpq(int(n)))}, g)
        gens = [zero if nm in ("I2", "pp", "be1_0", "be1_1") else g[nm] for nm in names]
        p = p.compose(*gens)
        deg = dict(zip(names, p.degrees()))
        bs = sorted({int(nm[1]) for nm in names if nm.startswith("b") and not nm.startswith("be") and deg[nm] > 0})
        fs = sorted({int(nm[1:]) for nm in names if nm.startswith("f") and deg[nm] > 0})
        good = (not bs or max(bs) <= m - 2) and (not fs or max(fs) <= m - 2)
        ok &= good
        print(f"c{m}{j}: b degrees read {bs}, f read {fs}: {'<= m-2' if good else 'EXCEEDS m-2'}")
print("PASS lemma at m = 2..7" if ok else "FAIL")
