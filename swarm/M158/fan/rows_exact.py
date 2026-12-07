"""M158 engine 1, step 1: the 13 raw polarized rows as EXACT Laurent polynomials in T.

Engine: X78 continuation referee's face engine (swarm/X78/review/cont/wall/own_engine.py, face mode): x, l_k = D^k l,
Z_k = D^k Z exact symbols, D x = h - x^2 + b T Z_0 (level two), D T = -l_0 T/2.  Every row is a finite Laurent
polynomial in T; the engine keeps N+1 coefficients from the nominal minimum.  Exactness: computed at N and N+6, the
two must agree and the top 6 coefficients at N+6 must vanish (so nothing was cut).
Output: scratch/M158/rows_exact.pkl  {name: {(k, monomial exponent tuple): Fraction}} with the engine's variable names.
Usage: swarm/sw run M158 swarm/M158/fan/rows_exact.py [N]
"""
import sys, time, pickle, hashlib
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
from own_engine import load_raw, polarized, make_face, evaluate
from fractions import Fraction

N = int(sys.argv[1]) if len(sys.argv) > 1 else 14
keys = ["C3", "L4_W11", "W30", "W31"] + [f"H3{v}" for v in range(4)] + [f"H4{v}" for v in range(5)]
RAWMODE = len(sys.argv) > 2 and sys.argv[2] == "raw"   # the 13 unpolarized raw rows instead (for engine 2)
t0 = time.time()
raw = load_raw()
pol = polarized(raw)
if RAWMODE:
    keys = ["C3"] + [k for k in raw if k != "C3"]
    pol = {k: [(k, 1)] for k in keys}
out = {}
ok = True
ctxA = make_face(N=N)
ctxB = make_face(N=N + 6)
names = list(ctxA["R"].names())
assert names == list(ctxB["R"].names())
for key in keys:
    a = evaluate(ctxA, raw, pol[key])
    b = evaluate(ctxB, raw, pol[key])
    da = {}
    for i, c in enumerate(a.c):
        if c:
            for ex, co in c.to_dict().items():
                da[(a.m + i, ex)] = Fraction(int(co.p), int(co.q))
    db = {}
    for i, c in enumerate(b.c):
        if c:
            for ex, co in c.to_dict().items():
                db[(b.m + i, ex)] = Fraction(int(co.p), int(co.q))
    top_zero = all(not c for c in b.c[N + 1:])
    same = (da == db)
    ks = sorted({k for k, _ in da})
    print(f"{key:7s} T-exponents {ks[0]}..{ks[-1]}  terms {len(da)}  N={N} vs N+6 equal: {same}  top 6 zero: {top_zero}",
          flush=True)
    ok &= same and top_zero
    out[key] = da
print("names:", names)
print("EXACT" if ok else "NOT EXACT: increase N")
Path("scratch/M158").mkdir(parents=True, exist_ok=True)
blob = pickle.dumps({"names": names, "rows": out})
Path("scratch/M158/rows_exact_raw.pkl" if RAWMODE else "scratch/M158/rows_exact.pkl").write_bytes(blob)
print("sha256", hashlib.sha256(blob).hexdigest(), f"{time.time()-t0:.1f} s")
sys.exit(0 if ok else 3)
