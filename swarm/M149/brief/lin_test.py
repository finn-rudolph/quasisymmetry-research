"""M149 brief writer, first test: the linearized periodic problem at real Killing points with h_F < 0.

At a real stationary point p of D (a Killing germ, constants real and fixed, h_F < 0; built as in check_q.py (c),
with the five level-5 constants a real solution of the level-5 rows), let J be the Jacobian of D (7 x 7, chart
coordinates t, c, d, a, u, v, e) and g_l the gradient of the row R_l at p. A solution of the system linearized at
p is d(s) = exp(sJ) d0 with g_l exp(sJ) d0 = 0 for all s, i.e. d0 in V = the largest J-invariant subspace of the
kernels of the g_l used. Small periodic orbits near p need eigenvalues of J|V on the imaginary axis.
Reported, exactly over Q(i) (characteristic polynomials), with numerical roots:
  level <= 3,4 without R0 (the flow D alone):   V = C^7;
  level <= 4 (R0):                               V_4;
  level <= 5 (R0..R7):                           V_5;
and the stationary directions ker J. Uses only the lane-facing loaders (laurent.py, qform.py).
"""
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
ATT = ROOT / "swarm/M149/attach/rows"
sys.path.insert(0, str(ATT))
import laurent  # noqa: E402
import qform  # noqa: E402
from qform import GQ  # noqa: E402

CH = laurent.CHART
L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")


def ev(f, pt):
    vals = [pt[n] for n in laurent.ALL]
    tot = GQ(0)
    for ex, co in f.items():
        term = GQ(co)
        for v, e in zip(vals, ex):
            if e:
                term = term * (v ** e)
        tot = tot + term
    return tot


def partial(f, i):
    out = {}
    for ex, co in f.items():
        if ex[i]:
            k = list(ex)
            k[i] -= 1
            out[tuple(k)] = out.get(tuple(k), 0) + co * ex[i]
    return out


def grad(f, pt):
    return [ev(partial(f, laurent.ALL.index(x)), pt) for x in CH]


def nullspace(M, n):
    """Exact null space (list of column vectors) of the rows M (each of length n) over Q(i)."""
    M = [row[:] for row in M]
    piv_cols, r = [], 0
    for col in range(n):
        piv = next((i for i in range(r, len(M)) if not M[i][col] == 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = M[r][col].inv()
        M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and not M[i][col] == 0:
                f = M[i][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv_cols.append(col)
        r += 1
    free = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fcol in free:
        v = [GQ(0)] * n
        v[fcol] = GQ(1)
        for i, pc in enumerate(piv_cols):
            v[pc] = -M[i][fcol]
        basis.append(v)
    return basis


def matvec(J, v):
    return [sum((J[i][k] * v[k] for k in range(len(v))), GQ(0)) for i in range(len(J))]


def charpoly_on(J, V):
    """Characteristic polynomial (numpy complex coefficients) of J restricted to the J-invariant span V."""
    if not V:
        return np.array([1.0])
    Vn = np.array([[complex(float(x.re), float(x.im)) for x in v] for v in V]).T
    JV = np.array([[complex(float(x.re), float(x.im)) for x in matvec(J, v)] for v in V]).T
    B, res, *_ = np.linalg.lstsq(Vn, JV, rcond=None)
    assert np.allclose(Vn @ B, JV, atol=1e-8), "V not invariant"
    return np.poly(B)


def stationary_point(rnd, Q):
    while True:
        om, t, q = rnd(), abs(rnd()), GQ(rnd(), rnd())
        tau = om * t - 2 * q.im
        if tau ** 2 > 4 * (q.re ** 2 + q.im ** 2):
            break
    dl = GQ(0, -2 * om)
    qp = {"t": GQ(t), "dl": dl, "a": GQ(2 * q.re, om * t)}
    for j in range(8):
        qp[f"q{j}"] = q * (GQ(0, 2 * tau) ** j)
        qp[f"qb{j}"] = qp[f"q{j}"].conj()
    qp["hF"] = qp["a"] * qp["a"] + 2 * dl * t * q
    for k in ("omF", "omG", "lFG", "lGG"):
        qp[k] = GQ(rnd())
    for k in ("hFF", "lFF", "hFFF") + L5:
        qp[k] = GQ(0)
    for row, name in (("C3", "hFF"), ("W11", "lFF"), ("R0_Xi", "hFFF")):
        v0 = qform.ev(Q[row], dict(qp, **{name: GQ(0)}))
        v1 = qform.ev(Q[row], dict(qp, **{name: GQ(1)}))
        qp[name] = -v0 / (v1 - v0)
        assert qp[name].im == 0
    # level-5 constants: a real solution of the realified affine system (exact elimination)
    M = []
    for name in qform.ROWS[3:]:
        base = dict(qp, **{k: GQ(0) for k in L5})
        v0 = qform.ev(Q[name], base)
        cols = [qform.ev(Q[name], dict(base, **{k: GQ(1)})) - v0 for k in L5]
        M.append([c.re for c in cols] + [-v0.re])
        M.append([c.im for c in cols] + [-v0.im])
    # solve with free variables set to random rationals
    sol = solve_real(M, rnd)
    for k, x in zip(L5, sol):
        qp[k] = GQ(x)
    for name in qform.ROWS:
        assert qform.ev(Q[name], qp) == 0, name
    pt = {k: qp[k] for k in laurent.CONST}
    pt.update(t=qp["t"], c=qp["q0"], d=qp["qb0"], a=qp["a"], u=qp["q1"] / qp["q0"], v=qp["qb1"] / qp["qb0"],
              e=(qp["q2"] / qp["q0"] - qp["qb2"] / qp["qb0"]) * Fr(1, 2))
    return pt, (om, t, q, tau, qp["hF"].re)


def solve_real(M, rnd):
    n = len(M[0]) - 1
    M = [row[:] for row in M]
    piv_cols, r = [], 0
    for col in range(n):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        M[r] = [x / M[r][col] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv_cols.append(col)
        r += 1
    assert all(all(x == 0 for x in M[i]) for i in range(r, len(M))), "inconsistent"
    x = [Fr(0)] * n
    for c in range(n):
        if c not in piv_cols:
            x[c] = rnd()
    for i, pc in enumerate(piv_cols):
        x[pc] = M[i][n] - sum(M[i][c] * x[c] for c in range(n) if c != pc)
    return x


def main():
    Q = qform.load(ATT)
    L = laurent.load(ATT)
    random.seed(1492)
    rnd = lambda: Fr(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 5))
    for trial in range(3):
        pt, info = stationary_point(rnd, Q)
        for x in CH:
            assert ev(L.field[x], pt) == 0, x
        J = [grad(L.field[x], pt) for x in CH]
        g = {name: grad(L.chart[name], pt) for name in laurent.ROWS}
        om, t, q, tau, hF = info
        sigma2 = 1 / t + tau ** 2  # kappa^2 + tau^2
        print(f"trial {trial}: omega={om} t={t} q={q} tau={tau} h_F={hF}  (kappa^2+tau^2 = {float(sigma2):.6g})")
        kerJ = nullspace([row[:] for row in J], 7)
        print(f"  ker J (stationary directions at fixed constants): dim {len(kerJ)}")
        for label, names in (("flow D alone", ()), ("level <= 4 (R0)", ("R0_Xi",)),
                             ("level <= 5 (R0..R7)", laurent.ROWS)):
            rows = []
            for name in names:
                v = g[name]
                for k in range(7):
                    rows.append(v)
                    v = [sum((v[i] * J[i][j] for i in range(7)), GQ(0)) for j in range(7)]
            V = nullspace(rows, 7) if rows else [[GQ(int(i == j)) for i in range(7)] for j in range(7)]
            cp = charpoly_on(J, V)
            ev_ = np.roots(cp) if len(cp) > 1 else np.array([])
            ev_ = sorted(ev_, key=lambda z: (round(abs(z.real), 6), round(z.imag, 6)))
            s = ", ".join(f"{z.real:+.4g}{z.imag:+.4g}i" for z in ev_)
            print(f"  {label}: dim V = {len(V)}; eigenvalues of J|V: {s}")


if __name__ == "__main__":
    main()
