"""M297. Two-end test over F_p with T a root of a given polynomial f(T^2)=0 and an independent conjugate T'.

usage: gbt.py N rows pairs c0,c1,...   (f(T) = c0 + c1 T + ... mod p, coefficients in T itself)
The conjugate end has j -> -j, its own jets, its own T' (any nonzero value: weaker than T' = conj T)."""
import sys, time
sys.path.insert(0, "swarm/M297/review/code")
sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx, fmpq
from qslib import singular
from fractions import Fraction

import os
P = int(os.environ.get('QP', '65537'))
JV = next(x for x in range(2, P) if x * x % P == P - 1) if P != 65537 else 256
NVAL = int(os.environ.get('NVAL', '1'))
N = int(sys.argv[1]); ROWS = sys.argv[2]; pk = sys.argv[3]
fco = [int(c) for c in sys.argv[4].split(",")]
extra = {"0": [], "1": ["lam", "O"]}[pk]
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"]
vars_ = ["j", "T", "n", "h"] + extra + PROF + unk
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
pairs = {}
if pk == "1":
    j, n, lam, O = G["j"], G["n"], G["lam"], G["O"]
    pairs = {"a": (1, [j * n * lam, R.constant(0), j * n * O]), "b": (1, [-n * lam, R.constant(0), n * O])}
S, eqs = expand(R, G, N, pairs=pairs, verbose=False, rows=ROWS)
eql = [c for ser in eqs.values() for c in ser if c]
names = list(R.names())


def fp(c):
    return int(c.p) * pow(int(c.q), -1, P) % P


copies = [(JV, {u: u for u in unk + extra} | {"T": "T"}), (P - JV, {u: u + "c" for u in unk + extra} | {"T": "Tc"})]
allv = PROF + unk + extra + [u + "c" for u in unk + extra] + ["T", "Tc", "sT", "sTc"]
gens = []
for jv, ren in copies:
    for p in eql:
        terms = {}
        for mono, c in p.to_dict().items():
            e = dict(zip(names, map(int, mono)))
            coef = fp(c) * pow(jv, e["j"], P) % P
            coef = coef * pow(NVAL, e["n"], P) * pow(pow(NVAL, -1, P), e["h"], P) % P
            key = [0] * len(allv)
            for nm, d in e.items():
                if d and nm not in ("j", "n", "h"):
                    key[allv.index(ren.get(nm, nm))] += d
            key = tuple(key)
            terms[key] = (terms.get(key, 0) + coef) % P
        terms = {k: v for k, v in terms.items() if v}
        if terms:
            gens.append(terms)
z = tuple(0 for _ in allv)
def mono(**kw):
    return tuple(kw.get(v, 0) for v in allv)
gens.append({mono(T=1, sT=1): 1, z: P - 1})
gens.append({mono(Tc=1, sTc=1): 1, z: P - 1})
fT = {}
for i, c in enumerate(fco):
    if c % P:
        fT[mono(T=i)] = c % P
gens.append(fT)
script = singular.ring(P, allv, "dp") + "\n"
script += singular.ideal([{k: Fraction(v) for k, v in g.items()} for g in gens], allv, char=P, name="I0") + "\n"
script += "option(redSB);\nideal G = std(I0);\n"
script += singular.emit("one", "reduce(1,G)") + "\n" + singular.emit("dim", "dim(G)") + "\n"
t0 = time.time()
run = singular.run(script, timeout=1500, max_rss_gb=2.5, cores="12-13")
print(f"[N={N} rows={ROWS} pairs={pk} f={fco}] ok={run.ok} {time.time()-t0:.1f}s", end=" ")
if not run.ok:
    print(run.summary()); sys.exit(3)
print("reduce(1,G) =", run.values["one"], " dim =", run.values["dim"])
