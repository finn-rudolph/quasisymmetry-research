"""Referee check of endpoint_test.md (4): at k = tau = 1, q = i/4, p = 0, q1 = -1/2, J = 0, w = 3/2, hF = -3/4,
omG = 1/8, the angular moment M(a) = <bending, dXi4 mode> (both first harmonics) vanishes at the simple root of the
lane's P(a) in (69/25, 58/21). Referee engine only (numeric_main's machinery with this helix)."""
import sys
import mpmath as mp
import numeric_main as nm

mp.mp.dps = 25
nm.x0 = [mp.mpc(v) for v in (1, 0, 0, mp.mpf(1) / 4, mp.mpf(-1) / 2, 0, 0)]


def resonance(a, lfg, lgg):
    base = dict(hF=mp.mpc(-3) / 4, hFF=mp.mpc(0), hFFF=mp.mpc(0), omF=mp.mpc(a), omG=mp.mpc(1) / 8,
                lFF=mp.mpc(0), lFG=mp.mpc(lfg), lGG=mp.mpc(lgg))
    def det_at(lfg, lgg):
        c = dict(base); c["lFG"] = mp.mpc(lfg); c["lGG"] = mp.mpc(lgg)
        c = nm.stationary(c)
        L, dxi, dtau = nm.jac(nm.x0, c)
        return mp.det(nm.I * nm.SIG * mp.eye(7) - L), c, L, dxi, dtau
    x = [mp.mpf(lfg), mp.mpf(lgg)]
    for _ in range(30):
        D0, c, L, dxi, dtau = det_at(*x)
        h = mp.mpf(10) ** -8
        D1 = det_at(x[0] + h, x[1])[0]; D2 = det_at(x[0], x[1] + h)[0]
        Jm = mp.matrix([[mp.re(D1 - D0) / h, mp.re(D2 - D0) / h], [mp.im(D1 - D0) / h, mp.im(D2 - D0) / h]])
        dx = mp.lu_solve(Jm, mp.matrix([-mp.re(D0), -mp.im(D0)]))
        x = [x[0] + dx[0], x[1] + dx[1]]
        if abs(dx[0]) + abs(dx[1]) < mp.mpf(10) ** -20:
            break
    return det_at(*x)[1:], x


def Mfun(a, lg):
    (c, L, dxi, dtau), lg = resonance(a, *lg)
    v, res = nm.mode(L)
    Fz = sum(dxi[i] * v[i] for i in range(7))
    Bc = sum(dtau[i] * v[i] for i in range(7)) - v[0]
    return mp.re(Bc * mp.conj(Fz)), lg, c, L, dxi, Bc, Fz


lg = [0, 0]
a = mp.mpf("2.7605")
for it in range(30):
    M0, lg, c, L, dxi, Bc, Fz = Mfun(a, lg)
    h = mp.mpf(10) ** -8
    M1 = Mfun(a + h, lg)[0]
    da = -M0 * h / (M1 - M0)
    a += da
    print(f"it {it}: a = {mp.nstr(a, 20)}  M = {mp.nstr(M0, 5)}", flush=True)
    if abs(da) < mp.mpf(10) ** -18:
        break
import sympy as sp
P = sp.Poly(42807066624*sp.Symbol('u')**6 - 860557934592*sp.Symbol('u')**5 + 7213195984896*sp.Symbol('u')**4
            - 32274594201600*sp.Symbol('u')**3 + 81314664441216*sp.Symbol('u')**2 - 109384509857728*sp.Symbol('u')
            + 61374308169289)
roots = [sp.N(r, 20) for r in P.real_roots()]
print("lane's P(a) real roots:", roots)
print("referee root a* =", mp.nstr(a, 20), " dM/da =", mp.nstr((M1 - M0) / h, 8))
print("lane formulas at a*: lFG", -(18432*a**3 - 57600*a**2 - 309848*a + 1050421)/(192*(768*a**2 - 5408*a + 9539)),
      " lGG", (1253376*a**3 - 13161216*a**2 + 46626784*a - 55761031)/(576*(768*a**2 - 5408*a + 9539)))
print("referee lFG, lGG:", [mp.nstr(x, 15) for x in lg], " hFF", mp.nstr(mp.re(c['hFF']), 15), " lane hFF", 3*a/4 - mp.mpf(111)/16)
print("dXi/dJ:", mp.nstr(dxi[6], 15), " eigenvalues:", [mp.nstr(e, 8) for e in mp.eig(L)[0]])
