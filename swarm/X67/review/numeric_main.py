"""Referee check of the main control of mean_and_endpoint.md in high precision with the referee engine.

At k = tau = 1, q = 1/32 + i/4, p = 1/16, q1 = 2iq, J = 0, w = 3/2, hF = -191/256, for (a, g) = (omF, omG):
  stationarity -> hFF, lFF;  resonance +- i sqrt2 -> (lFG, lGG);  the complex eigenvector v (v_k = 1);
  F(a, g) = dXi . v (complex; zero iff both real first-harmonic coefficients vanish).
Solve F = 0 by Newton near the lane's interval and compare with the lane's degree-10 polynomial m(u).
Then: spectrum, bending, dXi/dJ, and the second harmonic c2 of Xi4 on the nonlinear branch.
"""
import sys
import mpmath as mp
from engine import Hierarchy, CQ, Jet, numeric_hierarchy, reduced_field

mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 50
H0 = Hierarchy()
conv = lambda c: mp.mpc(mp.mpf(c.re.numerator) / c.re.denominator, mp.mpf(c.im.numerator) / c.im.denominator)
H = numeric_hierarchy(H0, conv)
I = mp.mpc(0, 1)
SIG = mp.sqrt(2)
x0 = [mp.mpf(1), mp.mpf(1) / 16, mp.mpf(1) / 32, mp.mpf(1) / 4, mp.mpf(-1) / 2, mp.mpf(1) / 16, mp.mpf(0)]
x0 = [mp.mpc(v) for v in x0]
W = mp.mpc(mp.mpf(3) / 2)
CN = ["hF", "hFF", "hFFF", "omF", "omG", "lFF", "lFG", "lGG"]


def evalf(x, consts, order=0, v=None, dconst=None):
    """field, Xi, extra at x (order 0) or Taylor coefficients along x + e v (+ e dconst)."""
    if order == 0:
        return reduced_field(H, x, W, consts, mp.mpc(1), I)
    one = Jet([mp.mpc(1)] + [mp.mpc(0)] * order)
    xs = [Jet([a, b] + [mp.mpc(0)] * (order - 1)) for a, b in zip(x, v)]
    cs = {n: Jet([consts[n], (dconst or {}).get(n, mp.mpc(0))] + [mp.mpc(0)] * (order - 1)) for n in CN}
    return reduced_field(H, xs, one * W, cs, one, one * I)


def jac(x, consts):
    cols, dxi, dtau = [], [], []
    for i in range(7):
        v = [mp.mpc(1) if j == i else mp.mpc(0) for j in range(7)]
        f, Xi, ex = evalf(x, consts, 1, v)
        cols.append([fj.c[1] for fj in f]); dxi.append(Xi.c[1]); dtau.append(ex["tau"].c[1])
    return mp.matrix(cols).T, dxi, dtau


def stationary(consts):
    """hFF, lFF from field = 0 (affine): two components (Im q1', J')."""
    c = dict(consts)
    for _ in range(3):
        f, _, _ = evalf(x0, c)
        rows = []
        for n in ("hFF", "lFF"):
            fd, _, _ = evalf(x0, c, 1, [mp.mpc(0)] * 7, {n: mp.mpc(1)})
            rows.append([fd[5].c[1], fd[6].c[1]])
        M = mp.matrix(rows).T
        d = mp.lu_solve(M, mp.matrix([-f[5], -f[6]]))
        c["hFF"] += d[0]; c["lFF"] += d[1]
    f, _, _ = evalf(x0, c)
    assert max(abs(v) for v in f) < mp.mpf(10) ** (-mp.mp.dps + 10), f
    return c


def resonance(a, g, lfg, lgg):
    """Newton on det(i sqrt2 - L) = 0 in (lFG, lGG); returns constants, L, dXi, dtau."""
    base = dict(hF=mp.mpc(-191) / 256, hFF=mp.mpc(0), hFFF=mp.mpc(0), omF=mp.mpc(a), omG=mp.mpc(g),
                lFF=mp.mpc(0), lFG=mp.mpc(lfg), lGG=mp.mpc(lgg))
    def det_at(lfg, lgg):
        c = dict(base); c["lFG"] = mp.mpc(lfg); c["lGG"] = mp.mpc(lgg)
        c = stationary(c)
        L, dxi, dtau = jac(x0, c)
        return mp.det(I * SIG * mp.eye(7) - L), c, L, dxi, dtau
    x = [mp.mpf(lfg), mp.mpf(lgg)]
    for it in range(40):
        D0, c, L, dxi, dtau = det_at(*x)
        h = mp.mpf(10) ** (-mp.mp.dps // 3)
        D1 = det_at(x[0] + h, x[1])[0]; D2 = det_at(x[0], x[1] + h)[0]
        Jm = mp.matrix([[mp.re(D1 - D0) / h, mp.re(D2 - D0) / h], [mp.im(D1 - D0) / h, mp.im(D2 - D0) / h]])
        dx = mp.lu_solve(Jm, mp.matrix([-mp.re(D0), -mp.im(D0)]))
        x = [x[0] + dx[0], x[1] + dx[1]]
        if abs(dx[0]) + abs(dx[1]) < mp.mpf(10) ** (-mp.mp.dps + 15):
            break
    D0, c, L, dxi, dtau = det_at(*x)
    return c, L, dxi, dtau, x


def mode(L):
    """complex eigenvector of L at i sqrt2, normalised v_k = 1."""
    M = I * SIG * mp.eye(7) - L
    # solve M v = 0 with v_0 = 1: drop row 0
    A = mp.matrix(6, 6); b = mp.matrix(6, 1)
    for r in range(6):
        for cidx in range(6):
            A[r, cidx] = M[r + 1, cidx + 1]
        b[r] = -M[r + 1, 0]
    y = mp.lu_solve(A, b)
    v = [mp.mpc(1)] + [y[i] for i in range(6)]
    res = M * mp.matrix(v)
    return v, max(abs(res[i]) for i in range(7))


def F(a, g, lguess):
    c, L, dxi, dtau, lam = resonance(a, g, *lguess)
    v, res = mode(L)
    return sum(dxi[i] * v[i] for i in range(7)), c, L, dxi, dtau, lam, v, res


if __name__ == "__main__":
    # start at the lane's interval for omF and solve F = 0 for (omF, omG)
    a = mp.mpf(sys.argv[2]) if len(sys.argv) > 2 else mp.mpf("3.8865")
    g = mp.mpf(sys.argv[3]) if len(sys.argv) > 3 else mp.mpf("0.0")
    lguess = [mp.mpf(0), mp.mpf(0)]
    # coarse scan of g for a sign change is unnecessary if Newton converges; use a 2D secant-Newton
    for it in range(60):
        F0, c, L, dxi, dtau, lguess, v, res = F(a, g, lguess)
        h = mp.mpf(10) ** (-mp.mp.dps // 3)
        Fa = F(a + h, g, lguess)[0]; Fg = F(a, g + h, lguess)[0]
        Jm = mp.matrix([[mp.re(Fa - F0) / h, mp.re(Fg - F0) / h], [mp.im(Fa - F0) / h, mp.im(Fg - F0) / h]])
        d = mp.lu_solve(Jm, mp.matrix([-mp.re(F0), -mp.im(F0)]))
        a, g = a + d[0], g + d[1]
        print(f"it {it}: a={mp.nstr(a, 20)} g={mp.nstr(g, 20)} |F|={mp.nstr(abs(F0), 5)}", flush=True)
        if abs(d[0]) + abs(d[1]) < mp.mpf(10) ** (-mp.mp.dps + 12):
            break
    F0, c, L, dxi, dtau, lguess, v, res = F(a, g, lguess)
    print("solution omF =", mp.nstr(a, 40)); print("solution omG =", mp.nstr(g, 40))
    print("|F| =", mp.nstr(abs(F0), 5), " eigen-residual", mp.nstr(res, 5), " det J(a,g) =", mp.nstr(mp.det(Jm), 10))
    print("constants:", {k: mp.nstr(mp.re(val), 25) for k, val in c.items()})
    print("max |Im const|:", mp.nstr(max(abs(mp.im(val)) for val in c.values()), 5))
    ev = mp.eig(L)[0]
    print("eigenvalues of L:", [mp.nstr(e, 12) for e in ev])
    # bending: delta tau = dtau . Re(v e^{i sig s});  B = k dtau - tau dk = dtau.v - v_k (complex: cos part = Re, sin part)
    Bc = sum(dtau[i] * v[i] for i in range(7)) - v[0]
    print("complex bending coefficient (k dtau - tau dk on v):", mp.nstr(Bc, 15))
    print("dXi/dJ:", mp.nstr(dxi[6], 15), " Xi4 at the helix:", mp.nstr(evalf(x0, c)[1], 20))
    # second harmonic
    f2, Xi2, _ = evalf(x0, c, 2, v)
    E2X = mp.matrix([fj.c[2] for fj in f2]); E2Xi = Xi2.c[2]
    u2 = mp.lu_solve(2 * I * SIG * mp.eye(7) - L, E2X / 4)
    c2 = sum(dxi[i] * u2[i] for i in range(7)) + E2Xi / 4
    print("second harmonic coefficient c2 of Xi4 (real mode delta k = t cos(sig s), coefficient of t^2 e^{2 i sig s}):",
          mp.nstr(c2, 20), " |c2| =", mp.nstr(abs(c2), 10))
