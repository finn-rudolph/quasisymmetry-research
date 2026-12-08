"""M162: the faces at q of the norms N_i and the minors D_1j, symbolic profiles; structure of the nuisance part.

k = 0: weights (2,3); faces of D_1j at weight 21 split as (g-only part) + (part with other constants). Prints the
nuisance part of each D_1j face, factored, and the rank of the nuisance parts across j.
k free: weights (4,5); prints the faces of N_1, D_12 and the next weights of D_12 (36..39).
Usage: swarm/sw run M162 swarm/M162/q/faces.py [kzero]
"""
import sys
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402

kzero = "kzero" in sys.argv
wz, wh, fw, dw = (2, 3, 24, 21) if kzero else (4, 5, 40, 35)
TOP = fw + wh + (0 if kzero else 4)
t0 = time.time()
R = export(None, log=lambda s: None)
rows = IF.line_rows_symbolic(R, 3, 5, kzero)
names = IF.CTX.names()
S = sp.symbols(names)
s = IF.Solver(rows, wz, wh, TOP)
vals, AB = s.solve((0, 3, 6))
(v0, v1), (e0, e1), (s0, s1) = vals
print(f"solved, weights ({wz},{wh}), top {TOP} [{time.time()-t0:.0f}s]", flush=True)


def tosym(p):
    return sum((sp.Rational(int(c.p), int(c.q)) * sp.Mul(*[x**int(e) for x, e in zip(S, m)])
                for m, c in zip(p.monoms(), p.coeffs())), sp.Integer(0))


def part(p, w):
    return tosym(s.part(p, w))


A1, B1 = AB[1]
z, h = S[0], S[1]
g = S[names.index("g")]
others = [x for x in S[2:] if str(x) not in ("g", "k")]
if kzero:
    nuis = {}
    for j in sorted(AB):
        if j == 1:
            continue
        A, B = AB[j]
        D = s.cut(A1 * B - A * B1, dw)
        f = sp.expand(part(D, dw))
        core = f.subs({x: 0 for x in others})
        nz = sp.expand(f - core)
        nuis[j] = nz
        print(f"D1{j}: face g-part {sp.factor(core)}", flush=True)
        print(f"      nuisance {sp.factor(nz)}", flush=True)
    # rank of nuisance parts over Q(g): coefficient vectors in monomials of z, h and nuisance constants
    keys = sorted({m for nz in nuis.values() for m in sp.Poly(nz, z, h, *others).monoms()})
    M = sp.Matrix([[sp.Poly(nuis[j], z, h, *others).as_dict().get(m, 0) for m in keys] for j in sorted(nuis)])
    print("rank of the nuisance parts across j over Q(g):", M.rank(simplify=True), flush=True)
else:
    N1 = s.cut(A1 * A1 + s1 * A1 * B1 - s0 * B1 * B1, fw + 4)
    print("N1 face 40:", sp.factor(part(N1, 40)), flush=True)
    for w in range(41, fw + 5):
        print(f"N1 weight {w}:", sp.factor(part(N1, w)), flush=True)
    A2, B2 = AB[2]
    D = s.cut(A1 * B2 - A2 * B1, fw + 4)
    for w in range(35, fw + 5):
        print(f"D12 weight {w}:", sp.factor(part(D, w)), flush=True)
print(f"done [{time.time()-t0:.0f}s]")
