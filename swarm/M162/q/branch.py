"""M162: k = 0 face (weights 2,3): faces of the discriminant, of B_j and of At_j = A_j + B_j s1/2 (the coefficient
after centring x~ = x - s1/2, x~^2 = disc/4), to compare with the common factor phi of the minors' nuisance part.
Usage: swarm/sw run M162 swarm/M162/q/branch.py
"""
import sys
import time
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402

wz, wh = 2, 3
t0 = time.time()
R = export(None, log=lambda s: None)
rows = IF.line_rows_symbolic(R, 3, 5, True)
names = IF.CTX.names()
S = sp.symbols(names)
s = IF.Solver(rows, wz, wh, 27)
vals, AB = s.solve((0, 3, 6))
(v0, v1), (e0, e1), (s0, s1) = vals


def tosym(p):
    return sum((sp.Rational(int(c.p), int(c.q)) * sp.Mul(*[x**int(e) for x, e in zip(S, m)])
               for m, c in zip(p.monoms(), p.coeffs())), sp.Integer(0))


def face(p):
    ws = [wz * int(m[0]) + wh * int(m[1]) for m in p.monoms()]
    w0 = min(ws)
    return w0, sp.factor(tosym(s.part(p, w0)))


disc = s.cut(s1 * s1 + 4 * s0, 24)
print("disc face", face(disc), flush=True)
print("s1 face", face(s1), flush=True)
for j in (1, 2, 4, 7):
    A, B = AB[j]
    At = s.cut(A + B * s1 * IF.fmpq(1, 2), 24)
    print(f"B{j} face", face(B), flush=True)
    print(f"At{j} face", face(At), flush=True)
    w0, f0 = face(At)
    print(f"At{j} next weights:", [sp.factor(tosym(s.part(At, w))) for w in (w0 + 1, w0 + 2, w0 + 3)], flush=True)
print(f"[{time.time()-t0:.0f}s]")
