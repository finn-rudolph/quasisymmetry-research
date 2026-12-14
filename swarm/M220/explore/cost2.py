"""M220: finer cost model of M213's degree-4 stages (products per component and key; derivative work).

Run from the repository root: swarm/sw run M220 swarm/M220/explore/cost2.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lean-pressure/gen"))
import pressure_quartic_tables as q4  # noqa: E402
import pressure_input_tables as m205  # noqa: E402
from pressure_input_tables import (B, addO, subO, mulO, mulR, hcO, cstO, const, shiftUO, shiftVO, RO, intVO, size)  # noqa

st = q4.stages4(mul=mulR, full=False)
I, X3 = st["I"], st["X3"]
TT = st["TT"]
Y = (X3[0], X3[1], subO(X3[2], TT))
Z = (addO(X3[0], st["A"]), X3[1], subO(X3[2], TT))
F = st["F"]


def keysz(t):
    return {k: len(p) for k, p in sorted(t[1].items())}


def rate_terms():
    return sum(len(Fj) for _, Fj in I.rs)


print("rates: components", len(I.rs), "terms", rate_terms())
print("speed", keysz(I.speed), "density", keysz(I.density))
for nm, t in (("X3", X3), ("Y", Y), ("Z", Z), ("F", F)):
    print(nm, [size(c) for c in t])
print("TT", keysz(TT))
print("A", keysz(st["A"]))
print("B", keysz(st["B"]))


def dwork(t, umax=99):
    """derivP traversals: |p| per rate term, per entry (Lean's derivD), restricted to u-degree <= umax."""
    return sum(len(p) * rate_terms() for (i, j), p in t[1].items() if i <= umax)


XlY = q4.XlO(4, I, Y)
WY = q4.WO(4, I, Y)
for c, nm in enumerate("NLT"):
    print(f"Y.{nm}: terms {size(Y[c])}, D work {dwork(Y[c]):,}, at u<=3 {dwork(Y[c], 3):,}")
    print(f"  XlY.{nm} {size(XlY[c])} keys {keysz(XlY[c])}")
    print(f"  WY.{nm} {size(WY[c])} keys {keysz(WY[c])}")


def prodcount(a, b, keep):
    n = 0
    for (i1, j1), p1 in a[1].items():
        for (i2, j2), p2 in b[1].items():
            if keep(i1 + i2, j1 + j2):
                n += len(p1) * len(p2)
    return n


print("a4 pieces (W_c Xl_c at key (i, 4-i)):")
tot = 0
for c, nm in enumerate("NLT"):
    row = [prodcount(WY[c], XlY[c], lambda i, j, ii=ii: (i, j) == (ii, 4 - ii)) for ii in range(5)]
    tot += sum(row)
    print(f"  {nm}: {row}")
print("  total", tot)
# b4: jac(Z) at degree 3 = det(Zu, Zv, Zl): minors m_c then m_c * Zl_c
Zu, Zv = q4.XuO(Z), q4.XvO(Z)
XlZ = q4.XlO(3, I, Z)
minors = [(1, 2), (2, 0), (0, 1)]
print("b4 minors (degree <= 3) and det pieces at key (i, 3-i):")
tot = 0
for c, (p, r) in enumerate(minors):
    m1 = prodcount(Zu[p], Zv[r], lambda i, j: i + j <= 3)
    m2 = prodcount(Zu[r], Zv[p], lambda i, j: i + j <= 3)
    M = subO(mulR(3, Zu[p], Zv[r]), mulR(3, Zu[r], Zv[p]))
    row = [prodcount(M, XlZ[c], lambda i, j, ii=ii: (i, j) == (ii, 3 - ii)) for ii in range(4)]
    tot += m1 + m2 + sum(row)
    print(f"  c={c}: minor products {m1:,} + {m2:,}, minor size {size(M)} keys {keysz(M)}; det {row}")
print("  total", tot)
print("W(F) mod u^2 sizes", [size(q4.ufO(1, c)) for c in q4.pvW(I, F)])
