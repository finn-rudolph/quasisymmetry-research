"""X314 brief, first test (float64, exploratory, heuristic evidence only).

Regime of X142 (facts a182afb1, 513b380a, fa467271, 48d5c2f0): vacuum branches from grad(phi), both
tori resonant QA (helicity (1,0)), i.e. version (C). At first nonaxisymmetric order a QS torus over
the meridional curve gamma needs h(R,z) sin(n phi) harmonic with
    L_n h = h_RR + h_R/R + h_zz - n^2 h/R^2 = 0   and   W_n h = R h_R + n^2 h = 0 on gamma.
One curve leaves a two-dimensional real kernel per frequency (X142). A second, inner QS torus at
first order is a closed nodal loop of W_n h inside gamma for some h in that kernel.

Test: for random smooth outer curves gamma2 about (1,0), compute the two-dimensional kernel
(least squares with the regular solid harmonics r^l P_l^n(z/r), l = n..n+K-1, dense by Walsh-Runge),
check that exactly two singular values collapse as K grows, and scan the one-parameter family
h_a = cos(a) v1 + sin(a) v2 for closed nodal loops of W_n h_a strictly inside gamma2.
Control: the loop detector on (R-1)^2 + z^2 - 0.04.

Usage: SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X314 swarm/X314/brief/outer_kernel.py [ncurves [Kmax [n]]]
Archived: outer_kernel.txt (10 curves, Kmax 30), outer_kernel_n3_K40.txt (10 curves, Kmax 40, n = 3 only).
"""
import sys
import numpy as np
import sympy as sp
import contourpy
from numpy.polynomial import polynomial as P

Rs, zs, Xs, xs = sp.symbols("R z X x", real=True)


def solid_poly(m, l):
    """r^l P_l^m(z/r) up to sign and scale, as a polynomial in R, z."""
    Pm = sp.Poly(sp.diff(sp.legendre(l, xs), xs, m), xs)
    r2 = Rs**2 + zs**2
    e = 0
    for (j,), a in Pm.terms():
        e += a * zs**j * r2 ** ((l - m - j) // 2)
    return sp.expand(Rs**m * e)


def coeff2d(expr):
    pe = sp.Poly(sp.expand(expr.subs(Rs, 1 + Xs)), Xs, zs)
    deg = max(sum(mon) for mon in pe.monoms())
    c = np.zeros((deg + 1, deg + 1))
    for (i, j), a in pe.terms():
        c[i, j] = float(a)
    return c


def W_basis(n, K):
    """coefficient arrays (in X = R-1, z) of u_l and W_n u_l for l = n..n+K-1, each normalised."""
    out, outu = [], []
    for l in range(n, n + K):
        u = solid_poly(n, l)
        lap = sp.expand(sp.diff(u, Rs, 2) * Rs**2 + sp.diff(u, Rs) * Rs + sp.diff(u, zs, 2) * Rs**2 - n**2 * u)
        assert lap == 0
        W = sp.expand(Rs * sp.diff(u, Rs) + n**2 * u)
        c = coeff2d(W)
        t = np.linspace(0, 2 * np.pi, 64, endpoint=False)
        s = max(abs(P.polyval2d(0.45 * np.cos(a), 0.45 * np.sin(a), c)) for a in t)
        out.append(c / s)
        outu.append(coeff2d(u) / s)
    return out, outu


def ev(cs, R, z):
    X = R - 1.0
    return np.array([P.polyval2d(X, z, c) for c in cs])


def closed_loops(xg, zg, F, inside_mask):
    lines = contourpy.contour_generator(xg, zg, np.ma.masked_array(F, mask=~inside_mask)).lines(0.0)
    return [L for L in lines if np.hypot(*(L[0] - L[-1])) < 1e-9 and len(L) > 8]


def random_curve(rng, N=480):
    t = np.linspace(0, 2 * np.pi, N, endpoint=False)
    a = rng.uniform(0.22, 0.34)
    r = a * (1 + sum(rng.uniform(-0.12, 0.12) / k * np.cos(k * t + rng.uniform(0, 2 * np.pi)) for k in range(2, 5)))
    ex = rng.uniform(0.75, 1.3)
    return 1.0 + r * np.cos(t) * np.sqrt(ex), r * np.sin(t) / np.sqrt(ex), a


def main():
    ncurves = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    Kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    only = int(sys.argv[3]) if len(sys.argv) > 3 else None  # compute only this n (curves still drawn in order)
    rng = np.random.default_rng(20261220)
    # detector control
    xg = np.linspace(0.6, 1.4, 161)
    RR, ZZ = np.meshgrid(xg, xg - 1.0)
    ctl = closed_loops(xg, xg - 1.0, (RR - 1) ** 2 + ZZ**2 - 0.04, np.ones_like(RR, bool))
    print(f"detector control: {len(ctl)} closed loop(s) for (R-1)^2+z^2-0.04 (expect 1)", flush=True)
    for n in (2, 3):
        if only is not None and n != only:
            for c in range(ncurves):
                random_curve(rng)
            continue
        Wb, Ub = W_basis(n, Kmax)
        print(f"=== n = {n}, basis l = {n}..{n + Kmax - 1}", flush=True)
        hits = 0
        for c in range(ncurves):
            Rc, zc, a = random_curve(rng)
            ds = np.hypot(np.diff(np.r_[Rc, Rc[0]]), np.diff(np.r_[zc, zc[0]]))
            A0 = (ev(Wb, Rc, zc) * np.sqrt(ds)).T
            # norm of h: values on the curve and on an interior disk grid (generalised SVD via QR)
            tt = np.linspace(0, 1, 9)[1:-1]
            Hpts = np.concatenate([ev(Ub, Rc, zc)] + [ev(Ub, 1 + f * (Rc - 1), f * zc) for f in tt], axis=1).T
            svs = {}
            for K in sorted({18, 24, 30, Kmax}):
                Q, Rr = np.linalg.qr(Hpts[:, :K])
                M = A0[:, :K] @ np.linalg.inv(Rr)
                svs[K] = np.linalg.svd(M, compute_uv=False)
            Q, Rr = np.linalg.qr(Hpts)
            _, s, Vt = np.linalg.svd(A0 @ np.linalg.inv(Rr), full_matrices=False)
            Rinv = np.linalg.inv(Rr)
            v1, v2 = Rinv @ Vt[-1], Rinv @ Vt[-2]
            # interior grid, strictly inside the curve (shrink by 6 percent about (1,0))
            poly = np.stack([1 + 0.94 * (Rc - 1), 0.94 * zc], axis=1)
            from matplotlib.path import Path
            xg = np.linspace(0.6, 1.4, 201)
            RR, ZZ = np.meshgrid(xg, xg - 1.0)
            inside = Path(poly).contains_points(np.stack([RR.ravel(), ZZ.ravel()], 1)).reshape(RR.shape)
            G = ev(Wb, RR, ZZ)
            found = []
            for al in np.linspace(0, np.pi, 90, endpoint=False):
                coef = np.cos(al) * v1 + np.sin(al) * v2
                F = np.tensordot(coef, G, axes=([0], [0]))
                Ls = closed_loops(xg, xg - 1.0, F, inside)
                if Ls:
                    found.append(al)
            hits += bool(found)
            sv_line = "; ".join(f"K={K}: s_min {svs[K][-1]:.1e}, s_2 {svs[K][-2]:.1e}, s_3 {svs[K][-3]:.1e}" for K in svs)
            print(f"curve {c + 1} (mean radius {a:.3f}): {sv_line}; angles with an interior closed loop of W: {len(found)}/90",
                  flush=True)
        print(f"n = {n}: outer curves whose first-order kernel has an interior closed nodal loop: {hits}/{ncurves}",
              flush=True)


if __name__ == "__main__":
    main()
