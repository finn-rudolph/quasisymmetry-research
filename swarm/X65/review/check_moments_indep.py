"""Independent check of X65's planar moment test on its example curve (referee, X65).

Does not use the lane's code or its integration-by-parts formula.  The curve is built from the support function
H(theta) = 1 - cos(2 theta)/12 - cos(3 theta)/64 as a plane space curve gamma = H e + H' e_perp.  Curvature, Frenet
normal, E = (kappa_s/kappa)^2 + kappa^2/4 and A_* = 2 (y E_s)_s (y = kappa^-2) are computed from gamma by symbolic
differentiation in theta (arclength derivative d/ds = |gamma_theta|^-1 d/dtheta), not from the radius of curvature.
Moments are arclength means, computed by the trapezoidal rule (spectrally accurate for periodic analytic integrands)
at 40 digits with N and 2N nodes; the difference bounds the quadrature error.

Output: the three columns C0 = M(1/y), C1 = M((y^2)'/y), C2 = M(A_*/y), the vector M(y), the coefficient c0 of
M(y) = c0 C0 + c1 C1 + c2 C2, and mean(y^2).  The lane claims c0 > 9/10 and mean(y^2) = 11517/8192 < 3/2.
"""
import sys
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
th = sp.symbols("theta", real=True)


def curve_data(Hexpr):
    e = sp.Matrix([sp.cos(th), sp.sin(th)])
    ep = sp.Matrix([-sp.sin(th), sp.cos(th)])
    g = Hexpr * e + sp.diff(Hexpr, th) * ep
    g1 = g.diff(th)
    g2 = g1.diff(th)
    sig = sp.sqrt(g1.dot(g1))
    kap = (g1[0] * g2[1] - g1[1] * g2[0]) / sig**3
    ds = lambda f: sp.diff(f, th) / sig
    y = 1 / kap**2
    E = (ds(kap) / kap) ** 2 + kap**2 / 4
    Astar = 2 * ds(y * ds(E))
    T = g1 / sig
    n = T.diff(th) / (sig * kap)          # Frenet normal T_s / kappa
    cols = {"C0": 1 / y, "C1": ds(y**2) / y, "C2": Astar / y, "My": y}
    fns = {}
    for name, f in cols.items():
        fns[name] = [sp.lambdify(th, f * n[0] * sig, "mpmath"),
                     sp.lambdify(th, f * n[1] * sig, "mpmath"),
                     sp.lambdify(th, f * n.dot(g) * sig, "mpmath")]
    fns["len"] = sp.lambdify(th, sig, "mpmath")
    fns["y2"] = sp.lambdify(th, y**2 * sig, "mpmath")
    fns["kap"] = sp.lambdify(th, kap, "mpmath")
    return fns


def trap(f, N):
    h = 2 * mp.pi / N
    return h * mp.fsum(f(k * h) for k in range(N))


def moments(fns, N):
    L = trap(fns["len"], N)
    out = {name: [trap(f, N) / L for f in fns[name]] for name in ("C0", "C1", "C2", "My")}
    out["y2"] = trap(fns["y2"], N) / L
    out["L"] = L
    return out


def solve(m):
    A = mp.matrix([[m["C0"][i], m["C1"][i], m["C2"][i]] for i in range(3)])
    b = mp.matrix([m["My"][i] for i in range(3)])
    return mp.lu_solve(A, b), mp.det(A)


if __name__ == "__main__":
    H = 1 - sp.cos(2 * th) / 12 - sp.cos(3 * th) / 64
    fns = curve_data(H)
    kmin = min(fns["kap"](2 * mp.pi * k / 2000) for k in range(2000))
    kmax = max(fns["kap"](2 * mp.pi * k / 2000) for k in range(2000))
    print("curvature range (sampled):", mp.nstr(kmin, 8), mp.nstr(kmax, 8), "(lane: 1/rho in [8/11, 8/5])")
    res = {}
    for N in (192, 384):
        m = moments(fns, N)
        c, det = solve(m)
        res[N] = (m, c, det)
        print(f"N={N}: length/2pi = {mp.nstr(m['L']/(2*mp.pi), 25)}")
        for name in ("C0", "C1", "C2", "My"):
            print(f"  {name} = (" + ", ".join(mp.nstr(v, 12) for v in m[name]) + ")")
        print(f"  det[C0 C1 C2] = {mp.nstr(det, 15)}")
        print(f"  c0 = {mp.nstr(c[0], 25)}  c1 = {mp.nstr(c[1], 15)}  c2 = {mp.nstr(c[2], 15)}")
        print(f"  mean y^2 = {mp.nstr(m['y2'], 25)}   11517/8192 = {mp.nstr(mp.mpf(11517)/8192, 25)}")
    (m1, c1, _), (m2, c2, _) = res[192], res[384]
    err = abs(c1[0] - c2[0]) + abs(m1["y2"] - m2["y2"])
    print("quadrature difference N vs 2N:", mp.nstr(err, 5))
    ok = c2[0] > mp.mpf(9) / 10 and abs(m2["y2"] - mp.mpf(11517) / 8192) < mp.mpf(10) ** -25 \
        and 3 * c2[0] > m2["y2"] and err < mp.mpf(10) ** -20
    # Lane's table (rows cos theta and H, outward normal; ours uses the Frenet (inward) normal: common sign -1).
    lane = {"C0": ((.014, .015), (1.054, 1.055)), "My": ((.049, .051), (1.082, 1.083)),
            "C2": ((-.582, -.580), (-.630, -.627))}
    for name, ((a, b), (c, d)) in lane.items():
        x, h = -m2[name][0], -m2[name][2]
        ok &= a < x < b and c < h < d
        print(f"  lane table {name}: cos-row {mp.nstr(x, 8)} in ({a},{b}); H-row {mp.nstr(h, 8)} in ({c},{d})")
    odd = -m2["C1"][1]
    print("  odd entry of C1 (outward sign):", mp.nstr(odd, 20), " lane: -1/32 =", -1 / 32)
    ok &= abs(odd + mp.mpf(1) / 32) < mp.mpf(10) ** -25
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)
