"""Referee check of X75's alternative-2 row expansions (pole_series.py) by an independent construction.

Own derivation (REVIEW.md, verdict 1): in the frame K = 1/t, Kb = -4/t (a constant rotation of the Frenet frame,
c^2 = K/Kb = -1/4), with ell = -2v/t, beta/k = -beta t^2/4, z = beta/k - 2 i tau:
    a = x + beta/k,  b = x - beta/k,  g = a K,  gb = b Kb,
    Q^F = (a - ell/2 - i tau)/2,  Qb^F = (b - ell/2 + i tau)/2   (from g = DK + 2 Kb Q in the Bishop frame),
    Q = c^2 Q^F,  Qb = Qb^F / c^2,  Q_{j+1} = (D + 2 i tau) Q_j,  Qb_{j+1} = (D - 2 i tau) Qb_j,  D = v d/dt,
    v dx/dt = hF - x^2 + beta z/k          (level 2 for x = (a+b)/2, derived in the review).
The rows (C3 and res_L45.json, I stripped) are evaluated with the referee's Series class and compared, coefficient
by coefficient through relative order n, with the lane's Expansion(n).row(name) in the same polynomial ring.

    swarm/sw run X75 swarm/X75/review/alt2_rows_compare.py [n]
"""
import sys
from pathlib import Path

from flint import fmpq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
from bishop_series import Series, evaluate, load_rows  # noqa: E402
from pole_series import Expansion  # noqa: E402  (the lane's generator, only for the comparison)

n = int(sys.argv[1]) if len(sys.argv) > 1 else 7
e = Expansion(n)
R, G = e.ring, e.vars
c = R.constant
beta = G["b"]
v = Series(0, [c(1)] + [G[f"v{i}"] for i in range(1, n + 1)])
z = Series(0, [G[f"z{i}"] for i in range(n + 1)])
# x from v x' = hF - x^2 + beta z/k, beta z/k = -beta z t^2/4, solved for the Taylor coefficients of x
xs = [G["X"]]
for i in range(n):
    # coefficient of t^i: sum_j v_j (i-j+1) x_{i-j+1} = [i=0] hF - sum x_j x_{i-j} - beta z_{i-2}/4
    rhs = (G["hF"] if i == 0 else c(0)) - sum((xs[j] * xs[i - j] for j in range(i + 1)), c(0))
    if i >= 2:
        rhs -= beta * z.c[i - 2] * fmpq(1, 4)
    rhs -= sum((v.c[j] * (i - j + 1) * xs[i - j + 1] for j in range(1, i + 1)), c(0))
    xs.append(rhs * fmpq(1, i + 1))
x = Series(0, xs)
t2 = Series(2, [c(1)] + [c(0)] * n)           # t^2
bk = t2.scale(beta * fmpq(-1, 4))             # beta/k
ell = Series(-1, v.c).scale(c(-2))            # -2 v / t
itau = (bk - z).scale(c(fmpq(1, 2)))          # i tau = (beta/k - z)/2
a = x + bk
b = x - bk
K = Series(-1, [c(1)] + [c(0)] * n)
Kb = Series(-1, [c(-4)] + [c(0)] * n)
u = Series(1, [c(1)] + [c(0)] * n)
ub = Series(1, [c(fmpq(-1, 4))] + [c(0)] * n)
g = a * K
gb = b * Kb
QF = (a - ell.scale(c(fmpq(1, 2))) - itau).scale(c(fmpq(1, 2)))
QbF = (b - ell.scale(c(fmpq(1, 2))) + itau).scale(c(fmpq(1, 2)))
Q = QF.scale(c(fmpq(-1, 4)))
Qb = QbF.scale(c(-4))


def D(f):
    return v * f.deriv()


base = {"K0": K, "Kb0": Kb, "g0": g, "gb0": gb, "u0": u, "ub0": ub}
q, qb = Q, Qb
for j in range(8):
    base[f"Q{j}"], base[f"Qb{j}"] = q, qb
    q = D(q) + itau.scale(c(2)) * q
    qb = D(qb) - itau.scale(c(2)) * qb
for name in ["hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]:
    base[name] = G[name]
rows = load_rows()
bad = 0
for name in rows:
    mine = evaluate(rows[name], base, {})
    lane = e.row(name)
    lo = min(lane)
    # compare on the common range of known orders
    for k in range(min(lo, mine.val), max(mine.prec, lo + n) + 1):
        lv = lane.get(k, None)
        mv = mine.coeff(k) if mine.val <= k <= mine.prec else None
        if lv is None and mv is None:
            continue
        if lv is None or mv is None:
            if (lv if lv is not None else mv) != 0 and (lo <= k <= lo + n) and (mine.val <= k <= mine.prec):
                bad += 1
            continue
        if lv != mv:
            bad += 1
            print("DIFFER", name, k, len(lv), len(mv), flush=True)
    print(name, "lane orders", lo, "..", lo + n, "mine", mine.val, "..", mine.prec, flush=True)
print("mismatches:", bad)
