"""M149 brief writer: checks of the q-form and of the periodic statement's real structure (exact, Gaussian rationals).

Uses only the lane-facing loaders in swarm/M149/attach/rows (laurent.py, qform.py; standard library).
 (a) The q-form derivation agrees with the chart derivation: at random chart points (q_j = c r_j, qb_j = d s_j from
     the chart recursion) D(C3) = D(W11) = 0 and D(R_l) (q-form) = D(R_l) (chart).
 (b) Real data: iota(R0) = R0 at chart points (the q-form R0 is real only modulo C3, W11 and their derivatives).
 (c) Known solutions: real Killing (stationary) points with h_F < 0. Real data omega, t > 0, q in Q(i) with
     tau = omega t - 2 Im q and tau^2 > 4|q|^2; q_j = (2 i tau)^j q, a = 2 Re q + i omega t, delta = -2 i omega.
     Then h_F = a^2 + 2 delta t q is real and equals 4|q|^2 - tau^2 < 0; C3, W11, R0 are solved (each linear) for
     hFF, lFF, hFFF, which come out real; the seven level-5 rows, affine in the five level-5 constants, have a real
     solution (real rank = augmented real rank).
"""
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ATT = ROOT / "swarm/M149/attach/rows"
sys.path.insert(0, str(ATT))
import laurent  # noqa: E402
import qform  # noqa: E402
from qform import GQ  # noqa: E402

L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")


def chart_to_q(L, pt, n=7):
    consts = {k: pt[k] for k in laurent.CONST}
    field = {k: laurent.specialize(f, consts) for k, f in L.field.items()}
    A = laurent.specialize(L.A, consts)
    u, v, e = laurent.var("u"), laurent.var("v"), laurent.var("e")
    r = {1: u, 2: laurent.add(A, e)}
    s = {1: v, 2: laurent.add(A, e, -1)}
    for j in range(2, n):
        r[j + 1] = laurent.add(L.D(r[j], field), laurent.mul(u, r[j]))
        s[j + 1] = laurent.add(L.D(s[j], field), laurent.mul(v, s[j]))
    qp = dict(consts, t=pt["t"], a=pt["a"], q0=pt["c"], qb0=pt["d"])
    for j in range(1, n + 1):
        qp[f"q{j}"] = pt["c"] * laurent.ev(r[j], pt)
        qp[f"qb{j}"] = pt["d"] * laurent.ev(s[j], pt)
    return qp


def rank(M):
    M = [row[:] for row in M]
    r = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def coef(f, pt, name):
    """f affine in pt[name] (checked): return (value at 0, slope)."""
    vals = [qform.ev(f, dict(pt, **{name: Fr(k)})) for k in (0, 1, 2)]
    assert vals[2] - vals[1] == vals[1] - vals[0], name
    return vals[0], vals[1] - vals[0]


def main():
    Q = qform.load(ATT)
    L = laurent.load(ATT)
    random.seed(149)
    rnd = lambda: Fr(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 5))
    # (a), (b)
    for trial in range(2):
        pt = {k: rnd() for k in laurent.ALL}
        qp = chart_to_q(L, pt)
        for name in ("C3", "W11"):
            assert qform.ev(qform.D(Q[name]), qp) == 0, name
        for name in laurent.ROWS:
            assert qform.ev(qform.D(Q[name]), qp) == laurent.ev(L.D(L.chart[name]), pt), name
        # iota: q_j <-> qb_j, a -> a + dl t, dl -> -dl
        ip = dict(qp, a=qp["a"] + qp["dl"] * qp["t"], dl=-qp["dl"])
        for j in range(8):
            ip[f"q{j}"], ip[f"qb{j}"] = qp[f"qb{j}"], qp[f"q{j}"]
        assert qform.ev(Q["R0_Xi"], ip) == qform.ev(Q["R0_Xi"], qp)
    print("(a) q-form D = chart D on C3, W11 (both 0) and on R0..R7, at 2 random chart points: PASS")
    print("(b) iota(R0) = R0 (q-form) at the same chart points: PASS")
    # (c)
    for trial in range(3):
        while True:
            om, t, q = rnd(), abs(rnd()), GQ(rnd(), rnd())
            tau = om * t - 2 * q.im
            if tau ** 2 > 4 * (q.re ** 2 + q.im ** 2):
                break
        dl = GQ(0, -2 * om)
        sig = dl * t + 2 * (q - q.conj())
        assert sig == GQ(0, -2 * tau)
        pt = {"t": GQ(t), "dl": dl, "a": GQ(2 * q.re, om * t)}
        for j in range(8):
            pt[f"q{j}"] = q * (GQ(0, 2 * tau) ** j)
            pt[f"qb{j}"] = pt[f"q{j}"].conj()
        hF = pt["a"] * pt["a"] + 2 * dl * t * q
        assert hF.im == 0 and hF.re == 4 * (q.re ** 2 + q.im ** 2) - tau ** 2 < 0
        pt["hF"] = hF
        # stationarity in the q-form: D t = D a = D q_j = 0
        for x in ("t", "a", "q0", "q3", "qb2"):
            assert qform.ev(qform.FIELD[x], pt) == 0, x
        for k in ("omF", "omG", "lFG", "lGG"):
            pt[k] = GQ(rnd())
        for row, name in (("C3", "hFF"), ("W11", "lFF"), ("R0_Xi", "hFFF")):
            for k in ("hFF", "lFF", "hFFF") + L5:
                pt.setdefault(k, GQ(0))
            v0, sl = coef(Q[row], pt, name)
            sol = -v0 / sl
            assert sol.im == 0, (name, sol)
            pt[name] = sol
            assert qform.ev(Q[row], pt) == 0
        # level 5, realified: unknowns are the five real constants
        M = []
        for name in qform.ROWS[3:]:
            base = dict(pt, **{k: GQ(0) for k in L5})
            v0 = qform.ev(Q[name], base)
            cols = [qform.ev(Q[name], dict(base, **{k: GQ(1)})) - v0 for k in L5]
            M.append([c.re for c in cols] + [v0.re])
            M.append([c.im for c in cols] + [v0.im])
        r5, ra = rank([row[:5] for row in M]), rank(M)
        print(f"(c) trial {trial}: omega={om}, t={t}, q={q}, tau={tau}, h_F={hF.re}; hFF, lFF, hFFF real; "
              f"level 5: real rank {r5}, augmented {ra}")
        assert r5 == ra
    print("(c) real Killing points with h_F < 0 satisfy all ten q-form rows at real constants: PASS")


if __name__ == "__main__":
    main()
