"""M160-a: rows 0..K of the 9-row system (R0, R1, R2 and plain D-derivatives up to order K) at a random profile mod p,
exported by Singular (export.sing, cleared of 1/t, 1/c, 1/d), then msolve:
  (A) V(rows) on the chart (guards t, c, d) empty?    (B) if not: D Xi5 in the radical (target F)?
Optional slices (fixed coordinates) by NAME=value. Usage: ms_run.py CHAR SEED K TIMEOUT [name=value ...] [prof:k=v]"""
import random
import sys
from pathlib import Path
from qslib import singular, msolve

HERE = Path(__file__).resolve().parent
NAMES = "dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
char, seed, K, timeout = (int(x) for x in sys.argv[1:5])
extra = sys.argv[5:]
rnd = random.Random(seed)
vals = {n: str(rnd.randint(-30, 30) or 1) for n in NAMES}
vals.update(dict(a[5:].split("=", 1) for a in extra if a.startswith("prof:")))
fix = dict(a.split("=", 1) for a in extra if not a.startswith("prof:"))
print("constants:", vals, "fixed:", fix, flush=True)
head = (HERE/"head.sing").read_text().replace("P_CHAR", str(char)).replace("CONSTS", ",".join(vals[n] for n in NAMES))
src = (HERE/"export.sing").read_text().replace('< "HEAD";', head).replace("KMAX", str(K))
res = singular.run(src, timeout=600, max_rss_gb=1.2, cores="8-11")
print("export:", res.summary(), flush=True)
if not res.ok:
    print("FAILED", res.reason, res.error_lines[:5])
    raise SystemExit(3)
polys, cur = {}, None
for line in res.output.splitlines():
    if line.startswith("POLY "):
        cur = line[5:].strip()
        polys[cur] = ""
    elif cur is not None and line.strip():
        polys[cur] += line.strip()
VARS = ["t", "c", "d", "a", "u", "v", "e"]


def subst_fixed(text):
    if not fix:
        return text
    from flint import nmod_mpoly_ctx
    ctx = nmod_mpoly_ctx.get(tuple(VARS), modulus=char, ordering="degrevlex")
    gens = dict(zip(VARS, ctx.gens()))
    f = eval(text.replace("^", "**"), {}, dict(gens))
    vals_ = [ctx.constant(int(fix[v]) % char) if v in fix else gens[v] for v in VARS]
    return f.compose(*vals_)


rows = [k for k in polys if k.startswith("R")]
print("exported:", {k: len(v) for k, v in polys.items()}, flush=True)
free = [v for v in VARS if v not in fix]
gens_txt = [polys[k] for k in rows]
if fix:
    from flint import nmod_mpoly_ctx
    ctx2 = nmod_mpoly_ctx.get(tuple(free), modulus=char, ordering="degrevlex")
    def restrict(text):
        g = subst_fixed(text)
        d = {}
        for m, c in g.to_dict().items():
            d[tuple(e for v, e in zip(VARS, m) if v not in fix)] = int(c)
        return ctx2.from_dict(d)
    gens = [restrict(x) for x in gens_txt]
    gens = [g for g in gens if g != 0]
    F = restrict(polys["F"])
    guards = [ctx2.gens()[free.index(v)] for v in ("t", "c", "d") if v in free]
else:
    gens, F, guards = gens_txt, polys["F"], ["t", "c", "d"]
tag = "_".join(f"{k}{v}" for k, v in fix.items()) or "full"
out = HERE.parent/"scratch"/"dxi5"
out.mkdir(parents=True, exist_ok=True)
for label, target in (("A_empty", None), ("B_target_F", F)):
    path = out/f"s{seed}_K{K}_{tag}_{label}_p{char}.ms"
    info = msolve.write_input(path, gens, char, free, guards=guards, target=target)
    run = msolve.run_msolve(info.path, mode="g2", timeout=timeout, threads=4, cores="8-11")
    ans = run.answer
    print(label, ":", run.summary(), flush=True)
    if label == "A_empty" and ans is not None and ans.status == msolve.UNIT:
        print("V(rows 0..%d) on the chart%s is EMPTY (mod %d)" % (K, " ∩ slice" if fix else "", char), flush=True)
        break
