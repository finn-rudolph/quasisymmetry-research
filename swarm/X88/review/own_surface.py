"""X88 referee: own check of surface.md (2): quadratic part and spin derivative of t*C3 - 8 D^2 q.
Uses own.py's section and C3 only. y -> G, U -> P1, V -> P2 (spare variables of own.py's ring)."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from own import NAMES, IDX, X, R, ZERO, ONE, PROF, norm, raw, section_value

rows = raw()
t, ti, c, ci, d, di, dl = (X[k] for k in ("t", "ti", "c", "ci", "d", "di", "dl"))
y, U, V = X["G"], X["P1"], X["P2"]
env = {p: X[p] for p in PROF}
env.update(dl=dl, r1=X["u"], s1=X["v"], r2=ZERO, s2=ZERO)
_, rest = section_value(rows["C3"], env, False)
sigma = dl * t + 2 * (c - d)
a, u, v = c + d - (dl * t + y) / 2, U * ci - sigma, V * di + sigma
gens = list(R.gens())
gens[IDX["a"]], gens[IDX["u"]], gens[IDX["v"]] = a, u, v
Rm = norm(norm(t * rest.compose(*gens)) - 16 * c * d * u * v)   # t*C3 - 8 D^2 q, D^2 q = q(r2+s2+2uv)
ivel = [IDX["G"], IDX["P1"], IDX["P2"]]
parts = {}
for ex, co in zip(Rm.monoms(), Rm.coeffs()):
    k = sum(ex[i] for i in ivel)
    parts.setdefault(k, {})[ex] = co
print("velocity degrees present:", sorted(parts))
quad = R.from_dict(parts.get(2, {}))
print("quadratic part = -2y(dU+cV) + (4-omF) y^2/(4t):", not norm(quad - (-2 * y * (d * U + c * V) + (4 - X["omF"]) * ti * y * y / 4)))
spin = norm(c * Rm.derivative(IDX["P1"]) - d * Rm.derivative(IDX["P2"]))
print("spin derivative = -(c-d)/t + 4 dl t c d:", not norm(spin - (-(c - d) * ti + 4 * dl * t * c * d)))
