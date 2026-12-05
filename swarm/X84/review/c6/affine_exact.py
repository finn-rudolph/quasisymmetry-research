"""Fork V5, item (b1)/(e) exact in s: on the unconstrained affine chart (P = U and L exact, F = L(P+V) - 16PV + n,
normals n, z, small A, T), the W30/W31 graph; det^3 R|graph to weight 2 by the projection
Pi(R) = det R - (R_n W31_z - R_z W31_n) W30 - (R_z W30_n - R_n W30_z) W31 and the first displacements.
Claim (speed_faces.md:15): H41, H42, DW30, DW31, DH41, DH42 have zero coefficients at 1, A, T, A^2; the regular H30
(k = 0) has zero coefficient at A. Plain derivatives (see report). All profiles and o symbolic. No lane code."""
import time
from free import Frozen
T0 = time.time()
ch = Frozen("affine2", 2, extra_params=("u",))
r = ch.r
g = r.g
print("affine2: C3, W11 pivots", ch.pivC3, ch.pivW11, flush=True)
rows = {k: ch.row(k) for k in ("W30", "W31", "H30", "H41", "H42")}
for k in ("W30", "W31", "H41", "H42"):
    rows["D" + k] = ch.E(rows[k])
rows["H30"] = r.subs(rows["H30"], {"k": r.zero})
O = {s: r.zero for s in r.small}


def d0(R, v):
    return r.part(r.subs(R.derivative(v), O), 0)


W30, W31 = rows["W30"], rows["W31"]
an, az, bn, bz = d0(W30, "n"), d0(W30, "z"), d0(W31, "n"), d0(W31, "z")
det = r.red(an * bz - az * bn)
print("det terms", len(det), "| rows at origin zero:", all(r.subs(v, O) == 0 for v in rows.values()), flush=True)
lin = lambda R: r.part(r.subs(R, {"n": r.zero, "z": r.zero}), 1)  # noqa: E731
N1 = r.red(-(bz * lin(W30) - az * lin(W31)))
Z1 = r.red(-(an * lin(W31) - bn * lin(W30)))
u = g["u"]
for k, R in rows.items():
    if k in ("W30", "W31"):
        continue
    Rn, Rz = d0(R, "n"), d0(R, "z")
    Pi = r.red(det * R - (Rn * bz - Rz * bn) * W30 - (Rz * an - Rn * az) * W31)
    G = r.subs(Pi, {"n": r.red(N1 * u), "z": r.red(Z1 * u)})
    G2 = r.zero
    for e in range(3):
        G2 += r.red(r.coeff(G, "u", e) * det ** (2 - e))
    G2 = r.red(G2)
    c0 = r.part(G2, 0)
    cA = r.coeff(r.coeff(r.part(G2, 1), "A", 1), "T", 0)
    cT = r.coeff(r.coeff(r.part(G2, 1), "T", 1), "A", 0)
    cAA = r.coeff(r.part(G2, 2), "A", 2)
    cAT = r.coeff(r.coeff(r.part(G2, 2), "A", 1), "T", 1)
    cTT = r.coeff(r.part(G2, 2), "T", 2)
    print(k, "det^3 R|graph: coefficient zero at 1:", c0 == 0, " A:", cA == 0, " T:", cT == 0, " A^2:", cAA == 0,
          "| A T, T^2 nonzero:", cAT != 0, cTT != 0, flush=True)
print("time", round(time.time() - T0, 1), flush=True)
