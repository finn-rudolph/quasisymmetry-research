"""c7: lambda_B = d_w B / d_w W at the affine base, exact in L (every s), all profiles, o and c, d, V symbolic.
Chart: review/c6/free.py Frozen('exactL', 1): L, F, P exact parameters, small A, T, z. Effective rows R(z = Z),
Z from W31 = 0; at the base A = T = z = 0, F = L (P + V) - 16 P V (exact model, every row zero, c6/lin_exact.py):
  d_P R_eff = (R_P W31_z - R_z W31_P) / W31_z.
lambda_B = d (H41_P W31_z - H41_z W31_P) / (W30_P W31_z - W30_z W31_P)   (B = d H41, W = W30).
Claim to check: the factor of the denominator that vanishes at (L -> 0, f = 1/4) divides the numerator, so lambda_B is
regular on a neighbourhood of (s, f) = (0, 1/4); its s = 0 value is -3/4 in the angular normalization.
No lane code."""
import sys
import time
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "c6"))
from free import Frozen  # noqa: E402

T0 = time.time()
ch = Frozen("exactL", 1)
r = ch.r
print("exactL: C3, W11 pivots", ch.pivC3, ch.pivW11, flush=True)
rows = {k: ch.row(k) for k in ("W30", "W31", "H41", "H42")}
O = {s: r.zero for s in r.small}
syms = {nm: sp.Symbol(nm) for nm in r.names}
for u in r.units:
    syms["i" + u] = 1 / syms[u]


def S(p):
    return sum(sp.Rational(int(c.p), int(c.q)) * sp.prod([syms[nm] ** e for nm, e in zip(r.names, ex) if e])
               for ex, c in p.terms())


L, F, P, V, c, d, f, U = sp.symbols("L F P V c d f U")
base = {F: L * (P + V) - 16 * P * V}
J = {k: [sp.expand(S(r.subs(v.derivative(x), O)).subs(base)) for x in ("P", "z")] for k, v in rows.items()}
print("rows at the base vanish:", all(sp.expand(S(r.subs(v, O)).subs(base)) == 0 for v in rows.values()), flush=True)
w31P, w31z = J["W31"]
print("W31_z at the base:", sp.factor(w31z), flush=True)
DW = sp.factor(J["W30"][0] * w31z - J["W30"][1] * w31P)
DB = sp.factor(d * (J["H41"][0] * w31z - J["H41"][1] * w31P))
DB2 = sp.factor(d * (J["H42"][0] * w31z - J["H42"][1] * w31P))
print("D_W (P = U):", sp.factor(DW.subs(P, U)), flush=True)
print("D_B (P = U):", sp.factor(DB.subs(P, U)), flush=True)
for nm, num in (("B", DB), ("B2", DB2)):
    lam = sp.factor(sp.cancel(num / DW))
    print(f"lambda_{nm} = D_{nm} / D_W, cancelled:", lam, flush=True)
    # on the stationary conic: P = w L with w = phi = V (1 - f) / (16 V - L), F = V L f
    lam_phi = sp.factor(sp.cancel(lam.subs(P, V * (1 - f) * L / (16 * V - L))))
    den = sp.denom(sp.together(lam_phi))
    print(f"  at P = phi L: {lam_phi}", flush=True)
    print(f"  denominator at L = 0, f = 1/4:", sp.factor(den.subs({L: 0, f: sp.Rational(1, 4)})), flush=True)
    print(f"  value at L = 0:", sp.factor(lam_phi.subs(L, 0)), "| angular normalization (times c^3/V^2 / (c^3/V)):",
          sp.factor(lam_phi.subs(L, 0) / V), flush=True)
print("time", round(time.time() - T0, 1), flush=True)
