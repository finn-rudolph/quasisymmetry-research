"""M291: omega2.py plus the O(delta^2) axis-closure correction. The first-order mode drives a mean drift
d = <A1 u1> + <V2(0)> at O(delta^2); the closed axis needs the n = 0 field delta^2 (alpha ln R + beta Z) with
(alpha, beta) = -d, whose linearisation [[alpha, 0], [2 beta, 0]] adds to G. So tr G_tot = tr G - 2 pi d_x (must be 0)
and omega_tot = omega + 2 pi d_y. omega2.py omitted this term (its trace was not zero).
Truncated jets as in omega2.py: the monodromy part uses jets of degree <= 3
(G needs derivatives of V up to order 2 at the axis), the residual part uses degree <= 5 (linear in the data).

B = grad(phi + delta chi), chi = Re[c(x,y) e^{i n phi}], x = R - 1, y = Z, c harmonic:
(1+x)^2 (c_xx + c_yy) + (1+x) c_x - n^2 c = 0 (Cauchy data c_p0, c_p1 free).
Field lines: d(x,y)/dphi = delta V1 + delta^2 V2 + ..., V1 = R^2 grad chi, V2 = -V1 chi_phi.
Monodromy M = I + delta^2 G, G = 2pi(<A2> + <A1 A1~>), A1 = DV1(0), A2 = D^2V1(0)[u1] + DV2(0), u1' = V1(0).
2 pi iota0 = delta^2 sqrt(det G); with S (symmetric part) cancelled, 2 pi |iota0| = delta^2 |omega|,
omega = (G01 - G10)/2 = a^T H conj(a).  Residual (circle.py): K(1/b) = delta Re[g e^{in phi}],
g = (1+x)((1+x) c_x + n^2 c).
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/omega3.py > swarm/M291/omega3.txt"""
import sys

import numpy as np
import sympy as sp

x, y, E = sp.symbols("x y E")


def jets(free, n, D):
    c = dict(free)
    for q in range(0, D - 1):
        for p in range(0, D - q - 1):
            val = -(p + 2) * (p + 1) * c.get((p + 2, q), 0)
            val += -sum((k + 1) * c.get((k + 1, q), 0) * (-1) ** (p - k) for k in range(0, p + 1))
            val += n ** 2 * sum(c.get((k, q), 0) * (p - k + 1) * (-1) ** (p - k) for k in range(0, p + 1))
            c[(p, q + 2)] = sp.expand(sp.Rational(1, (q + 2) * (q + 1)) * val)
    return sum(v * x ** p * y ** q for (p, q), v in c.items() if p + q <= D)


def trunc(expr, d):
    P = sp.Poly(sp.expand(expr), x, y)
    return sum(cf * x ** m[0] * y ** m[1] for m, cf in zip(P.monoms(), P.coeffs()) if sum(m) <= d)


def const(expr):
    return sp.expand(sp.expand(expr) * E ** 3).coeff(E, 3)


def antider(expr, n):
    expr = sp.expand(expr * E ** 3)
    return sum(expr.coeff(E, 3 + k) * E ** k / (sp.I * n * k) for k in (-2, -1, 1, 2))


K3 = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1), (2, 1)]
K5 = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1)]


def omega_form(n):
    a = {k: sp.Symbol(f"a{k[0]}{k[1]}") for k in K3}
    b = {k: sp.Symbol(f"b{k[0]}{k[1]}") for k in K3}
    C, Cb = jets(a, n, 3), jets(b, n, 3)
    chi = (C * E + Cb / E) / 2
    chi_phi = sp.I * n * (C * E - Cb / E) / 2
    R = 1 + x
    V1 = [trunc(R ** 2 * sp.diff(chi, v), 2) for v in (x, y)]
    V2 = [trunc(-trunc(V, 1) * trunc(chi_phi, 1), 1) for V in V1]
    at0 = lambda f: f.subs({x: 0, y: 0})
    u1 = [antider(at0(V), n) for V in V1]
    var = (x, y)
    A1 = [[at0(sp.diff(V1[i], var[j])) for j in range(2)] for i in range(2)]
    A2 = [[sum(at0(sp.diff(V1[i], var[k], var[j])) * u1[k] for k in range(2)) + at0(sp.diff(V2[i], var[j]))
           for j in range(2)] for i in range(2)]
    A1t = [[antider(A1[i][j], n) for j in range(2)] for i in range(2)]
    G = [[sp.expand(2 * sp.pi * (const(A2[i][j]) + const(sum(A1[i][k] * A1t[k][j] for k in range(2)))))
          for j in range(2)] for i in range(2)]
    d = [sp.expand(const(sum(A1[i][k] * u1[k] for k in range(2))) + const(at0(V2[i]))) for i in range(2)]
    trtot = sp.expand(G[0][0] + G[1][1] - 2 * sp.pi * d[0])
    omega = sp.expand((G[0][1] - G[1][0]) / 2 + 2 * sp.pi * d[1])
    S = (sp.expand((G[0][0] - G[1][1]) / 2), sp.expand((G[0][1] + G[1][0]) / 2))
    used = sorted({str(s) for s in omega.free_symbols if str(s).startswith("a")})
    keys = [k for k in K3 if f"a{k[0]}{k[1]}" in used]
    H = sp.Matrix([[sp.diff(omega, a[i], b[j]) for j in keys] for i in keys])
    return keys, H, trtot, S, a, b


NTH = 64
TH = 2 * np.pi * np.arange(NTH) / NTH


def hom(poly, j):
    P = sp.Poly(sp.expand(poly), x, y)
    return sum(cf * x ** m[0] * y ** m[1] for m, cf in zip(P.monoms(), P.coeffs()) if sum(m) == j)


def residual_maps(n):
    a = {k: sp.Symbol(f"a{k[0]}{k[1]}") for k in K5}
    C = jets(a, n, 5)
    g = sp.expand((1 + x) * ((1 + x) * sp.diff(C, x) + n ** 2 * C))
    Mj = []
    for j in range(5):
        hj = hom(g, j)
        cols = []
        for k in K5:
            f = sp.lambdify((x, y), sp.diff(hj, a[k]), "numpy")
            cols.append(np.broadcast_to(np.asarray(f(np.cos(TH), np.sin(TH)), dtype=complex), TH.shape))
        Mj.append(np.array(cols).T)
    return Mj


for n in range(1, 7):
    keys, H, tr, S, a, b = omega_form(n)
    Hn = np.array(H.evalf(), dtype=complex)
    herm = (sp.expand(H - H.H) == sp.zeros(len(keys)))
    print(f"## n = {n}: trace G_tot (must be 0) = {tr};  omega depends on Cauchy data {keys};  H hermitian: {herm}")
    print("   H/pi =", [[sp.nsimplify(sp.expand(h / sp.pi)) for h in row] for row in H.tolist()])
    print("   eigenvalues of H:", np.round(np.linalg.eigvalsh(Hn), 5))
    sys.stdout.flush()

    def om(vec):
        return float(np.real(sum(vec.get(ki, 0) * Hn[i, j] * np.conj(vec.get(kj, 0))
                                 for i, ki in enumerate(keys) for j, kj in enumerate(keys))))

    tests = {"wobble y - n^2 xy": {(0, 1): 1, (1, 1): -n ** 2},
             "breathing 1 - n^2 x + n^2(n^2+1)/2 x^2": {(0, 0): 1, (1, 0): -n ** 2, (2, 0): n ** 2 * (n ** 2 + 1) / 2},
             "ellipse (x+iy)^2": {(2, 0): 1, (1, 1): 2j}, "ellipse (x-iy)^2": {(2, 0): 1, (1, 1): -2j},
             "shift 1 - x + x^2": {(0, 0): 1, (1, 0): -1, (2, 0): 1}, "tilt y - xy": {(0, 1): 1, (1, 1): -1}}
    for lab, vec in tests.items():
        print(f"   omega[{lab}] = {om(vec):+.6f}")
    sys.stdout.flush()

    vb = {(0, 0): 1, (1, 0): -n ** 2, (2, 0): n ** 2 * (n ** 2 + 1) / 2}
    vw = {(0, 1): 1, (1, 1): -n ** 2}
    Hbw = np.array([[om(vb), 0], [0, om(vw)]], complex)
    cross = 0.5 * (om({**vb, **{k: 1j * v for k, v in vw.items()}}) - om({**vb, **{k: -1j * v for k, v in vw.items()}}))
    cross_r = 0.5 * (om({**vb, **vw}) - om({**vb, **{k: -v for k, v in vw.items()}}))
    print(f"   span(breathing, wobble): omega(b) = {om(vb):+.5f}, omega(w) = {om(vw):+.5f}, "
          f"cross Re-part {cross_r:+.5f}, cross with phase i {cross:+.5f}")
    sys.stdout.flush()
    Mj = residual_maps(n)
    low = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)]
    hi = [k for k in K5 if k not in low]
    il = [K5.index(k) for k in low]
    ih = [K5.index(k) for k in hi]
    wv = np.zeros(len(K5), complex)
    wv[K5.index((0, 1))] = 1
    wv[K5.index((1, 1))] = -n ** 2
    Acon = np.vstack([Mj[j][:, ih] for j in range(3)])
    bcon = -np.concatenate([Mj[j] @ wv for j in range(3)])
    z0, *_ = np.linalg.lstsq(Acon, bcon, rcond=None)
    U, s, Vh = np.linalg.svd(Acon)
    rank = int(np.sum(s > 1e-9 * s[0]))
    null = Vh[rank:].conj().T
    consres = np.linalg.norm(Acon @ z0 - bcon)
    r3 = Mj[3][:, ih] @ z0 + Mj[3] @ wv
    z = z0
    if null.shape[1]:
        w, *_ = np.linalg.lstsq(Mj[3][:, ih] @ null, -r3, rcond=None)
        z = z0 + null @ w
    full = wv.copy()
    full[ih] = z
    g3 = Mj[3] @ full
    g3n = np.sqrt(0.5 * np.mean(np.abs(g3) ** 2))
    ow = om({(0, 1): 1, (1, 1): -n ** 2})
    cw = g3n * np.sqrt(2 * np.pi / abs(ow)) if abs(ow) > 1e-12 else np.inf
    print(f"   wobble route: g_0..g_2 = 0 solvable (lstsq residual {consres:.1e}); min ||g_3|| = {g3n:.5f}; "
          f"omega = {ow:+.5f}; c_wob = ||g_3|| sqrt(2pi/|omega|) = {cw:.4f}")
    P = sum((Mj[j].conj().T @ Mj[j]) * 0.5 / NTH for j in range(4))
    Pll, Plh, Phh = P[np.ix_(il, il)], P[np.ix_(il, ih)], P[np.ix_(ih, ih)]
    Ps = Pll - Plh @ np.linalg.pinv(Phh) @ Plh.conj().T
    Ps = (Ps + Ps.conj().T) / 2
    Hl = np.zeros((len(low), len(low)), complex)
    for i, ki in enumerate(low):
        for j, kj in enumerate(low):
            if ki in keys and kj in keys:
                Hl[i, j] = Hn[keys.index(ki), keys.index(kj)]
    psev = np.linalg.eigvalsh(Ps)
    if psev.min() > 1e-12:
        L = np.linalg.cholesky(Ps)
        Li = np.linalg.inv(L)
        ev = np.linalg.eigvalsh(Li @ Hl @ Li.conj().T)
        lam = np.max(np.abs(ev))
        print(f"   crude (flat circles, degrees 0-3 only): inf Gamma_<=3 / sqrt(|w0|) = {np.sqrt(2*np.pi/lam):.4f}"
              f"   (Schur eigenvalues {np.round(psev, 6)})")
    else:
        print(f"   crude: Schur complement singular, eigenvalues {np.round(psev, 8)}")
    sys.stdout.flush()
