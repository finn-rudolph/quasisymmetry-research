"""M277. Closed members of the pair families on conics (and one control), on the closed conic geometries of
forcefree_scan.py (swarm/M277/closed_conic_branches.json: for each rational angle pi p/q, curves (rho, a, b)).

Run: swarm/sw run M277 swarm/M277/closed_pairs.py > swarm/M277/closed_pairs.txt
A closed conic geometry is (A, om, J) with om > 0 (the mirror image has all signs reversed).  Along each curve the
following functions are evaluated; a sign change is polished by Newton in (a, b, rho) with the two closure equations:
  control  M23 force-free:   n = om,     pp[M23] = 0        (M23 section 8: one member of the q = 3 family, between
                                                              I2/n = 0.2 and 0.4)
  S-       x31_m1_pair:      n = -om,    H(n, om, A, J) = 0  (second pair free; pp != 0 wanted for the radial convention)
  F+ plat  first_pair_p2:    n = 2 om,   Phi(A, om, I2) = 0  (plateau slice, first pair)
  F- plat  t_first:          n = -2 om,  63 A^3 W^2 + ... - 14 = 0   (X165's family; for comparison)
Then the whole curve is integrated over q cells (closure, least distance between non-neighbours).
Evidence level: numerical (float64, RK4).
"""
import json
import sys
import numpy as np
import sympy as sp

A_, J_, nu_, om_ = sp.symbols("A J nu om")
data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
Hn = sp.lambdify((A_, J_, om_, nu_), sp.cancel(sp.sympify(data["residuals"][0]) / nu_), "numpy")
X31 = {k: sp.lambdify((A_, J_, om_, nu_), sp.sympify(v), "numpy") for blk in ("Q2", "Q3") for k, v in data[blk].items()}
A, W = sp.symbols("A W", positive=True)
I2, pp = sp.symbols("I2 pp")
LOC = dict(A=A, W=W, I2=I2, pp=pp)
d1 = json.load(open("swarm/M277/pairs/pairs_2_1_shear.json"))
d2 = json.load(open("swarm/M277/pairs/pairs_2_1_plateau.json"))
q1 = sp.expand(sp.numer(sp.together(sp.sympify(d1["eqs"]["C32[0,0]"], locals=LOC))))
q2 = sp.expand(sp.numer(sp.together(sp.sympify(d2["eqs"]["Q3[2,0]"], locals=LOC))))
lin = sp.expand(q1 * sp.Poly(q2, pp).LC() - q2 * sp.Poly(q1, pp).LC())
pps = sp.solve(lin, pp)[0]
ppnum, ppden = sp.fraction(sp.together(pps))
Phi = sp.expand(sp.numer(sp.together(q1.subs(pp, pps))))
Phi_f = sp.lambdify((A, W, I2), Phi, "numpy")
pp_f = sp.lambdify((A, W, I2), pps, "numpy")
V1_f = sp.lambdify((A, W, I2, pp), sp.sympify(d1["solved"]["b1C"], locals=LOC), "numpy")
print("Phi (F+ plateau): terms", len(sp.Poly(Phi, A, W, I2).terms()), flush=True)


def geom(a, b, rho):
    om = 1 / np.sqrt(a * b)
    al2 = a / b
    return (al2 + 1 / al2) / 2, om, rho * om


def g_m23(a, b, rho):
    Av, om, J = geom(a, b, rho)
    n, i2 = om, J
    return n * (2 * Av**2 * i2**2 * n - Av * n - 2 * i2**2 * n + 4 * i2) / 2


def g_sm(a, b, rho):
    Av, om, J = geom(a, b, rho)
    return Hn(Av, J, om, -om)


def g_fp(a, b, rho):
    Av, om, J = geom(a, b, rho)
    return Phi_f(Av, om, J + om * Av)


def g_fm(a, b, rho):
    Av, om, J = geom(a, b, rho)
    i2 = J - 3 * om * Av
    return 63 * Av**3 * om**2 + 42 * Av**2 * i2 * om + 7 * Av * i2**2 + 81 * Av * om**2 - 54 * i2 * om - 14


FUN = {"control M23 force-free": g_m23, "S- (x31_m1_pair)": g_sm, "F+ plateau (first_pair_p2)": g_fp,
       "F- plateau (t_first)": g_fm}


def path(a, b, rho, tend, nstep, keep=0):
    y = np.zeros(12); y[5] = 1; y[6] = 1; y[10] = 1

    def rhs(t, y):
        k1 = ((a + b) * np.cos((rho - 1) * t) + (a - b) * np.cos((rho + 1) * t)) / 2
        k2 = ((a + b) * np.sin((rho - 1) * t) + (a - b) * np.sin((rho + 1) * t)) / 2
        out = np.empty(12)
        out[0:3] = y[3:6]; out[3:6] = k1 * y[6:9] + k2 * y[9:12]; out[6:9] = -k1 * y[3:6]; out[9:12] = -k2 * y[3:6]
        return out
    h = tend / nstep
    pts = []
    for i in range(nstep):
        t = i * h
        if keep and i % keep == 0:
            pts.append(y[:3].copy())
        s1 = rhs(t, y); s2 = rhs(t + h / 2, y + h / 2 * s1); s3 = rhs(t + h / 2, y + h / 2 * s2); s4 = rhs(t + h, y + h * s3)
        y = y + h / 6 * (s1 + 2 * s2 + 2 * s3 + s4)
    return y, np.array(pts)


def F(v, target, g):
    a, b, rho = v
    y, _ = path(a, b, rho, np.pi / 2, 3000)
    c = rho * np.pi / 2
    d = -np.sin(c) * y[6:9] + np.cos(c) * y[9:12]
    return np.array([-y[1] * d[2] + y[2] * d[1], d[0] - target, g(a, b, rho)])


branches = json.load(open("swarm/M277/closed_conic_branches.json"))
print("closed conic branches:", len(branches), "| points:", sum(len(b["points"]) for b in branches), flush=True)
MAXPER = int(sys.argv[1]) if len(sys.argv) > 1 else 6      # candidates polished per family
results = {name: [] for name in FUN}
for name, g in FUN.items():
    cands = []
    for br in branches:
        pts = br["points"]
        vals = [g(a, b, rho) for rho, a, b in pts]
        for (r0, a0, b0), (r1, a1, b1), v0, v1 in zip(pts[:-1], pts[1:], vals[:-1], vals[1:]):
            if abs(r1 - r0) < 0.021 and np.isfinite(v0) and np.isfinite(v1) and v0 * v1 < 0:
                w = v0 / (v0 - v1)
                cands.append((br["p"], br["q"], a0 + w * (a1 - a0), b0 + w * (b1 - b0), r0 + w * (r1 - r0)))
    print(f"\n== {name}: {len(cands)} sign changes on the closed conic geometries", flush=True)
    # polish at most MAXPER, smallest q first
    cands.sort(key=lambda c: (c[1], c[0]))
    done = 0
    for (p, q, a, b, rho) in cands:
        if done >= MAXPER:
            break
        target = np.cos(np.pi * p / q)
        v = np.array([a, b, rho])
        scale = None
        for it in range(10):
            f0 = F(v, target, g)
            Jm = np.zeros((3, 3))
            for j in range(3):
                dv = np.zeros(3); dv[j] = 1e-6
                Jm[:, j] = (F(v + dv, target, g) - F(v - dv, target, g)) / 2e-6
            if scale is None:
                scale = max(1.0, float(np.linalg.norm(Jm[2])))
            if max(abs(f0[0]), abs(f0[1]), abs(f0[2]) / scale) < 1e-11:
                break
            try:
                step = np.linalg.solve(Jm, f0)
            except np.linalg.LinAlgError:
                break
            v = v - step / max(1.0, np.max(np.abs(step)) / 0.2)
        f0 = F(v, target, g)
        a, b, rho = v
        if not (max(abs(f0[0]), abs(f0[1]), abs(f0[2]) / scale) < 1e-9 and a > 0 and b > 0):
            print(f"   p/q = {p}/{q}: Newton did not converge; no result")
            continue
        Av, om, J = geom(a, b, rho)
        nst = 3000 * q
        y, pts = path(a, b, rho, q * np.pi, nst, keep=nst // (300 * q))
        N = len(pts)
        D = np.linalg.norm(pts[:, None, :] - pts[None, :, :], axis=2)
        idx = np.arange(N)
        sep = np.abs(idx[:, None] - idx[None, :]); sep = np.minimum(sep, N - sep)
        mind, diam = float(D[sep > N // (8 * q)].min()) / om, float(D.max()) / om
        extra = ""
        if name.startswith("S-"):
            n = -om
            extra = (f"n = {n:.8f}, I2 = {J + (n - om) * Av:.8f}, pp = {float(X31['pp'](Av, J, om, n)):.6f}, "
                     f"j2 = {float(X31['j2'](Av, J, om, n)):.6f}, I4 = {float(X31['I4'](Av, J, om, n)):.6f}, w = {q * n / (2 * om):.3f}")
        elif name.startswith("F+"):
            n, i2 = 2 * om, J + om * Av
            pv = float(pp_f(Av, om, i2))
            extra = f"n = {n:.8f}, I2 = {i2:.8f}, pp = {pv:.6f}, V1 = {float(V1_f(Av, om, i2, pv)):.6f}, j2 = 0, w = {q * n / (2 * om):.3f}"
        elif name.startswith("F-"):
            n = -2 * om
            extra = f"n = {n:.8f}, I2 = {J - 3 * om * Av:.8f}, j2 = 0, w = {q * n / (2 * om):.3f}"
        else:
            extra = f"n = om, I2/n = rho = {rho:.8f}, pp = 0"
        rec = dict(family=name, p=p, q=q, a=a, b=b, rho=rho, A=Av, om=om, J=J, closure=float(np.linalg.norm(y[:3])) / om,
                   min_distance=mind, diameter=diam, info=extra)
        results[name].append(rec)
        done += 1
        print(f"   p/q = {p}/{q}: A = {Av:.9f}, om = {om:.9f}, J = {J:.9f} (rho = {rho:.6f}); {extra}; "
              f"|x(L) - x(0)| = {rec['closure']:.1e}, diameter {diam:.3f}, least distance of non-neighbours {mind:.4f} "
              f"({'embedded on this grid' if mind > 0.02 * diam else 'self-intersecting or nearly'})", flush=True)
json.dump(results, open("swarm/M277/closed_pairs.json", "w"), indent=1)
print("\nsummary:", {k: len(v) for k, v in results.items()})
