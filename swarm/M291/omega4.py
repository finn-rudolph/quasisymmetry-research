"""M291: omega4 = omega3 (closure-corrected omega) + the clean lowest-degree constants:
c_2(n) = inf ||g_2|| sqrt(2 pi/|omega|) over first-order perturbations that are QS through degree 1 (low content in
span{breathing, wobble}, degree-3 data free), and the crude inf of Gamma_<=3 for n = 1 with the rigid kernel removed.
Based on omega3.py: The first-order mode drives a mean drift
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
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/omega4.py > swarm/M291/omega4.txt"""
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
    Mj = residual_maps(n)
    low = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)]
    Hl = np.zeros((5, 5), complex)
    for i, ki in enumerate(low):
        for j, kj in enumerate(low):
            if ki in keys and kj in keys:
                Hl[i, j] = Hn[keys.index(ki), keys.index(kj)]
    il = [K5.index(k) for k in low]
    hi = [k for k in K5 if k not in low]
    ih = [K5.index(k) for k in hi]
    # (i) degree-2 route: basis of the low content with g_0 = g_1 = 0 (from the residual maps), degree-3+ data free
    Al = np.vstack([Mj[0][:, il], Mj[1][:, il]])
    Ah = np.vstack([Mj[0][:, ih], Mj[1][:, ih]])
    # g_0, g_1 depend on jets <= 2 only: check Ah = 0, then the admissible low content is null(Al)
    print(f"## n = {n}: |d(g0,g1)/d(higher data)| = {np.abs(Ah).max():.1e}")
    U, s_, Vh = np.linalg.svd(Al)
    rk = int(np.sum(s_ > 1e-9 * s_[0]))
    N1 = Vh[rk:].conj().T                       # (5, k) basis of low content with g_0 = g_1 = 0
    print(f"   low content with residual O(rho^2): dim {N1.shape[1]}")
    if N1.shape[1]:
        # g_2 = M2_l N1 alpha + M2_h z ; minimise over z (Schur complement), then over alpha
        M2l, M2h = Mj[2][:, il] @ N1, Mj[2][:, ih]
        P = (M2l.conj().T @ M2l - M2l.conj().T @ M2h @ np.linalg.pinv(M2h.conj().T @ M2h) @ M2h.conj().T @ M2l) * 0.5 / NTH
        P = (P + P.conj().T) / 2
        Hk = N1.T @ Hl @ N1.conj()             # omega(N1 alpha) = alpha^T Hk conj(alpha)
        Hk = (Hk + Hk.conj().T) / 2
        pe = np.linalg.eigvalsh(P)
        if pe.min() > 1e-12:
            Li = np.linalg.inv(np.linalg.cholesky(P))
            lam = np.max(np.abs(np.linalg.eigvalsh(Li @ Hk.T @ Li.conj().T)))
            print(f"   degree-2 route: inf ||g_2||^2/|omega| eigen -> c_2 = inf ||g_2|| sqrt(2pi/|omega|) = {np.sqrt(2*np.pi/lam):.4f}"
                  f"  (P eigenvalues {np.round(pe, 6)}, omega eigenvalues {np.round(np.linalg.eigvalsh(Hk), 4)})")
        else:
            print(f"   degree-2 route: P singular {np.round(pe, 8)}; omega eigenvalues {np.round(np.linalg.eigvalsh(Hk), 4)}")
    # (ii) crude Gamma_<=3 over all low content, rigid kernel removed (pseudo-inverse square root)
    P = sum((Mj[j].conj().T @ Mj[j]) * 0.5 / NTH for j in range(4))
    Pll, Plh, Phh = P[np.ix_(il, il)], P[np.ix_(il, ih)], P[np.ix_(ih, ih)]
    Ps = Pll - Plh @ np.linalg.pinv(Phh) @ Plh.conj().T
    Ps = (Ps + Ps.conj().T) / 2
    w_, V_ = np.linalg.eigh(Ps)
    keep = w_ > 1e-9 * w_.max()
    T = V_[:, keep] / np.sqrt(w_[keep])
    # check omega vanishes on the dropped kernel
    Kd = V_[:, ~keep]
    leak = np.abs(Kd.T @ Hl @ Kd.conj()).max() if Kd.shape[1] else 0.0
    lam = np.max(np.abs(np.linalg.eigvalsh(T.T @ Hl @ T.conj())))
    print(f"   crude Gamma_<=3 (flat circles): inf / sqrt(|w0|) = {np.sqrt(2*np.pi/lam):.4f}; kernel dim {Kd.shape[1]}, "
          f"omega on kernel {leak:.1e}")
    sys.stdout.flush()
