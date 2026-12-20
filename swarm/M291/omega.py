"""M291: on-axis transform of near-circle vacuum fields at second order, and the cost of the transform-carrying modes.

B = grad(phi + delta chi), chi = Re[c(x,y) e^{i n phi}], x = R - 1, y = Z, c harmonic:
(1+x)^2 (c_xx + c_yy) + (1+x) c_x - n^2 c = 0 (Cauchy data c_p0, c_p1 free).
Field lines: d(x,y)/dphi = delta V1 + delta^2 V2 + ..., V1 = R^2 grad chi, V2 = -V1 chi_phi.
Axis u* = delta u1 + .., u1' = V1(0,phi). Monodromy M = I + delta^2 G, G = 2pi(<A2> + <A1 A1~>),
A1 = DV1(0), A2 = D^2V1(0)[u1] + DV2(0), A1~ = zero-mean antiderivative of A1.
2 pi iota0 = delta^2 sqrt(det G); with the symmetric part S cancelled (free O(delta^2) n = 0 Hessian),
2 pi |iota0| = delta^2 |omega|, omega = (G01 - G10)/2.  omega = a^T H conj(a) on the Cauchy data a.
First-order QA residual (circle.py): K(1/b) = delta Re[g e^{in phi}], g = (1+x)((1+x) c_x + n^2 c).
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/omega.py > swarm/M291/omega.txt"""
import numpy as np
import sympy as sp

x, y, E = sp.symbols("x y E")
D = 5


def jets(free, n):
    c = dict(free)
    for q in range(0, D - 1):
        for p in range(0, D - q - 1):
            val = -(p + 2) * (p + 1) * c.get((p + 2, q), 0)
            val += -sum((k + 1) * c.get((k + 1, q), 0) * (-1) ** (p - k) for k in range(0, p + 1))
            val += n ** 2 * sum(c.get((k, q), 0) * (p - k + 1) * (-1) ** (p - k) for k in range(0, p + 1))
            c[(p, q + 2)] = sp.expand(sp.Rational(1, (q + 2) * (q + 1)) * val)
    return sum(v * x ** p * y ** q for (p, q), v in c.items())


def const(expr):
    return sp.expand(sp.expand(expr) * E ** 3).coeff(E, 3)


def antider(expr, n):
    expr = sp.expand(expr)
    out = 0
    for k in (-2, -1, 1, 2):
        out += sp.expand(expr * E ** 3).coeff(E, 3 + k) * E ** k / (sp.I * n * k)
    return out


KEYS = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1)]


def setup(n):
    a = {k: sp.Symbol(f"a{k[0]}{k[1]}") for k in KEYS}
    b = {k: sp.Symbol(f"b{k[0]}{k[1]}") for k in KEYS}
    C = jets(a, n)
    Cb = jets(b, n)
    chi = (C * E + Cb / E) / 2
    chi_phi = (sp.I * n * C * E - sp.I * n * Cb / E) / 2
    R = 1 + x
    V1 = [sp.expand(R ** 2 * sp.diff(chi, v)) for v in (x, y)]
    V2 = [sp.expand(-V * chi_phi) for V in V1]
    at0 = lambda f: f.subs({x: 0, y: 0})
    u1 = [antider(at0(V), n) for V in V1]
    var = (x, y)
    A1 = [[at0(sp.diff(V1[i], var[j])) for j in range(2)] for i in range(2)]
    A2 = [[sum(at0(sp.diff(V1[i], var[k], var[j])) * u1[k] for k in range(2)) + at0(sp.diff(V2[i], var[j]))
           for j in range(2)] for i in range(2)]
    A1t = [[antider(A1[i][j], n) for j in range(2)] for i in range(2)]
    G = [[2 * sp.pi * (const(A2[i][j]) + const(sum(A1[i][k] * A1t[k][j] for k in range(2)))) for j in range(2)]
         for i in range(2)]
    g = sp.expand((1 + x) * ((1 + x) * sp.diff(C, x) + n ** 2 * C))
    return a, b, G, g


def hom(poly, j):
    """degree-j homogeneous part of a polynomial in x, y."""
    P = sp.Poly(poly, x, y)
    return sum(cf * x ** m[0] * y ** m[1] for m, cf in zip(P.monoms(), P.coeffs()) if sum(m) == j)


NTH = 64
TH = 2 * np.pi * np.arange(NTH) / NTH


def circ_matrix(hj, keys, a):
    """matrix mapping the Cauchy data (complex) to the values of h_j on the unit circle."""
    cols = []
    for k in keys:
        f = sp.lambdify((x, y), sp.diff(hj, a[k]), "numpy")
        cols.append(np.broadcast_to(np.asarray(f(np.cos(TH), np.sin(TH)), dtype=complex), TH.shape))
    return np.array(cols).T


for n in range(1, 7):
    a, b, G, g = setup(n)
    tr = sp.simplify(G[0][0] + G[1][1])
    omega = sp.expand((G[0][1] - G[1][0]) / 2)
    used = sorted({str(s) for s in omega.free_symbols})
    keys = [k for k in KEYS if f"a{k[0]}{k[1]}" in used]
    H = sp.Matrix([[sp.diff(omega, a[i], b[j]) for j in keys] for i in keys])
    herm = sp.simplify(H - H.H) == sp.zeros(len(keys))
    print(f"## n = {n}: trace G = {tr};  omega depends on {keys};  H hermitian: {herm}")
    Hn = np.array(H.evalf(), dtype=complex)
    print("   H/pi =", sp.nsimplify(H / sp.pi).tolist())
    print("   eigenvalues of H:", np.round(np.linalg.eigvalsh(Hn), 5))

    def om(vec):
        return complex(sum(vec.get(ki, 0) * Hn[i, j] * np.conj(vec.get(kj, 0))
                           for i, ki in enumerate(keys) for j, kj in enumerate(keys))).real

    tests = {"wobble y - n^2 xy": {(0, 1): 1, (1, 1): -n ** 2},
             "breathing 1 - n^2 x + n^2(n^2+1)/2 x^2": {(0, 0): 1, (1, 0): -n ** 2, (2, 0): n ** 2 * (n ** 2 + 1) / 2},
             "ellipse (x+iy)^2": {(2, 0): 1, (1, 1): 2j}, "ellipse (x-iy)^2": {(2, 0): 1, (1, 1): -2j},
             "shift 1 - x + x^2": {(0, 0): 1, (1, 0): -1, (2, 0): 1}, "tilt y - xy": {(0, 1): 1, (1, 1): -1}}
    for lab, vec in tests.items():
        print(f"   omega[{lab}] = {om(vec):+.6f}")

    # residual jets: g_j for j <= 4, as linear maps of the Cauchy data
    allk = KEYS
    Mj = [circ_matrix(hom(g, j), allk, a) if hom(g, j) != 0 else np.zeros((NTH, len(allk)), complex) for j in range(5)]
    low = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)]
    hi = [k for k in allk if k not in low]
    il = [allk.index(k) for k in low]
    ih = [allk.index(k) for k in hi]
    # wobble route: low data fixed to the wobble, choose higher data to kill g_0..g_2, minimise ||g_3||
    wv = np.zeros(len(allk), complex)
    wv[allk.index((0, 1))] = 1
    wv[allk.index((1, 1))] = -n ** 2
    Acon = np.vstack([Mj[j][:, ih] for j in range(3)])
    bcon = -np.concatenate([Mj[j] @ wv for j in range(3)])
    # parametrise solutions of Acon z = bcon (least squares + null space)
    z0, res, rk, sv = np.linalg.lstsq(Acon, bcon, rcond=None)
    U, s, Vh = np.linalg.svd(Acon)
    null = Vh[np.sum(s > 1e-9 * s[0]):].conj().T
    consres = np.linalg.norm(Acon @ z0 - bcon)
    M3 = Mj[3][:, ih]
    r3 = M3 @ z0 + Mj[3] @ wv
    if null.shape[1]:
        w, *_ = np.linalg.lstsq(M3 @ null, -r3, rcond=None)
        z = z0 + null @ w
    else:
        z = z0
    full = wv.copy()
    full[ih] = z
    g3 = Mj[3] @ full
    g3n = np.sqrt(0.5 * np.mean(np.abs(g3) ** 2))      # torus L2 norm of Re[g3 e^{in phi}] on the unit circle
    ow = om({(0, 1): 1, (1, 1): -n ** 2})
    cw = g3n * np.sqrt(2 * np.pi / abs(ow)) if abs(ow) > 1e-12 else np.inf
    print(f"   wobble route: g_0..g_2 = 0 solvable (residual {consres:.1e}); min ||g_3|| = {g3n:.5f}; "
          f"omega = {ow:+.5f}; c_wob = ||g_3|| sqrt(2pi/|omega|) = {cw:.4f}  (||U_3|| = c_wob sqrt|w0|)")
    # crude Gamma_<=3 / sqrt(|omega|) over all low content (flat circles, shape corrections ignored)
    P = sum((Mj[j].conj().T @ Mj[j]) * 0.5 / NTH for j in range(4))
    Pll, Plh, Phh = P[np.ix_(il, il)], P[np.ix_(il, ih)], P[np.ix_(ih, ih)]
    Ps = Pll - Plh @ np.linalg.pinv(Phh) @ Plh.conj().T
    Hl = np.zeros((len(low), len(low)), complex)
    for i, ki in enumerate(low):
        for j, kj in enumerate(low):
            if ki in keys and kj in keys:
                Hl[i, j] = Hn[keys.index(ki), keys.index(kj)]
    ev = np.linalg.eigvals(np.linalg.solve(Ps, Hl))
    lam = np.max(np.abs(ev.real))
    print(f"   crude: min over low content of Gamma_<=3^2/(|omega|/2pi) = {2*np.pi/lam:.4f} -> c* ~ {np.sqrt(2*np.pi/lam):.4f}"
          f"   (Ps eigenvalues {np.round(np.linalg.eigvalsh((Ps+Ps.conj().T)/2), 6)})")
