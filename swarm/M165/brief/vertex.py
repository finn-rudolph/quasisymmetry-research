"""M165 brief writer, first test: the pure-z vertices of X89's scalars at q come from the layers.

(1) On h = 0 the pivot algebra is x^2 = U x (s0(z,0) = 0, s1(z,0) = U), so the norm of row 1's residual factorizes:
    F(z,0) = r0 * rU, r0 = A_1(z,0) (residual at x = 0), rU = A_1(z,0) + B_1(z,0) U (residual at x = U).
    x = 0 and x = U are the two isolated boundary points (0,U,-U/2), (U,0,U/2) (M148's (d), (e)).
    Check: F(z,0)'s lowest z-coefficient equals X89's printed P(0) (k free: z^10) resp. P(0,g) (k = 0: z^12), and
    print the two factors.
(2) At k = 0 the pure-z vertex of D_*/h (X89's Q(0,g), coefficient of h z^9) and, at g = k = 0, its expression
    through the depth-6 second layer [z^6 h]A_j and the boundary coefficients [z^3]B_j(z,0).
Engine: the X89 referee's own implementation (swarm/X89/review/indep_face.py, rows from X88's raw.py) and its
line normalization (the one that reproduces X89's printed faces). All 13 profiles symbolic.
Usage: swarm/sw run M165 swarm/M165/brief/vertex.py [C0 D0]
"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/X89/review"))
import indep_face as IF  # noqa: E402
from indep_rows import rows as export  # noqa: E402
import sympy as sp  # noqa: E402

a = [int(x) for x in sys.argv[1:]]
C0, D0 = (a[0], a[1]) if len(a) >= 2 else (3, 5)
t0 = time.time()
R = export(None, log=lambda s: None)
rows = IF.line_rows_symbolic(R, C0, D0, False)   # k free
CTX = IF.CTX
names = CTX.names()
params = names[2:]
Z, H = IF.Z, IF.H
P = IF.PAR
wz, wh, top = 1, 3, 15          # A, B exact through weight 12: h^0 to z^12, h^1 to z^9
s = IF.Solver(rows, wz, wh, top)
vals, AB = s.solve((0, 3, 6))
(v0, v1), (e0, e1), (s0, s1) = vals
print(f"line (1,{C0},{D0}), weights (1,3), A,B exact through weight 12 [{time.time()-t0:.0f}s]", flush=True)
W = 12


def layer(p, n, zmax):
    """h^n part of p through z^zmax, as {z-power: coefficient polynomial in the profiles}."""
    out = {}
    for m, c in zip(p.monoms(), p.coeffs()):
        if m[1] == n and m[0] <= zmax:
            key = tuple(int(x) for x in m[2:])
            out.setdefault(int(m[0]), {})[key] = out.setdefault(int(m[0]), {}).get(key, 0) + c
    return out


def tosym(d):
    syms = sp.symbols(params)
    e = 0
    for key, c in d.items():
        term = sp.Rational(int(c.p), int(c.q))
        for sy, ex in zip(syms, key):
            term *= sy ** ex
        e += term
    return sp.factor(sp.expand(e))


A1, B1 = AB[1]
s0h0 = layer(s.cut(s0, W), 0, W)
s1h0 = layer(s.cut(s1, W), 0, W)
print("s0(z,0):", {k: str(tosym(v)) for k, v in s0h0.items()})
print("s1(z,0) = U:", {k: str(tosym(v)) for k, v in s1h0.items()})
r0 = s.cut(A1, W)
rU = s.cut(A1 + B1 * s1, W)
F0 = s.cut(A1 * A1 + A1 * B1 * s1 - B1 * B1 * s0, W)
prod = s.cut(r0 * rU, W)
print("F(z,0) == r0 * rU through z^12:", layer(F0, 0, W) == layer(prod, 0, W))
for nm, p in (("r0 = A_1(z,0)        [x = 0]", r0), ("rU = A_1 + B_1 U     [x = U]", rU)):
    L = layer(p, 0, 6)
    print(nm, {k: str(tosym(v)) for k, v in sorted(L.items())})
LF = layer(F0, 0, W)
print("F(z,0) coefficients z^10, z^11, z^12:", {k: str(tosym(v)) for k, v in sorted(LF.items()) if k <= 12})
gi = params.index("g")
ki = params.index("k")
z12k0 = {key: c for key, c in LF.get(12, {}).items() if key[ki] == 0}
print("F(z,0) at z^12, k = 0:", tosym(z12k0))

# (2) D_* at k = 0: its h z^9 coefficient, and the second-layer decomposition at g = k = 0
Dm = {j: s.cut(A1 * b - B1 * aa, W) for j, (aa, b) in AB.items() if j != 1}
Ds = 20 * Dm[2] - 9 * Dm[4] + 9 * Dm[7]


def at_k0(d):
    return {key: c for key, c in d.items() if key[ki] == 0}


L0 = layer(Ds, 0, W)
print("D_* h^0 part at k = 0 through z^12:", {k: str(tosym(at_k0(v))) for k, v in sorted(L0.items()) if at_k0(v)})
L1 = layer(Ds, 1, 9)
print("D_* [h z^9] at k = 0 (X89's Q(0,g) up to a constant):", tosym(at_k0(L1.get(9, {}))))


def at_gk0(d):
    return {key: c for key, c in d.items() if key[ki] == 0 and key[gi] == 0}


g6 = {}
b3 = {}
for j in (1, 2, 4, 7):
    aa, b = AB[j]
    g6[j] = tosym(at_gk0(layer(aa, 1, 6).get(6, {})))
    b3[j] = tosym(at_gk0(layer(b, 0, 3).get(3, {})))
    lo = [m for m in layer(aa, 1, 5)]
    print(f"row {j}: [z^6 h]A_j at g=k=0 = {g6[j]};  [z^3]B_j(z,0) at g=0 = {b3[j]};  [z^m h]A_j, m<=5, at g=k=0:",
          {m: str(tosym(at_gk0(layer(aa, 1, 5)[m]))) for m in lo})
mult = {2: 20, 4: -9, 7: 9}
pred = sp.expand(sum(mu * (g6[1] * b3[j] - g6[j] * b3[1]) for j, mu in mult.items()))
print("sum_j m_j ([z^6h]A_1 [z^3]B_j - [z^6h]A_j [z^3]B_1) =", pred)
print("D_* [h z^9] at g = k = 0 =", tosym(at_gk0(L1.get(9, {}))))
print(f"done [{time.time()-t0:.0f}s]")
