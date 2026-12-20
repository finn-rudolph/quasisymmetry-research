"""M277. Closed force-free members of the conic family x31 (H = 0, pp = 0, two closure conditions).

Run: swarm/sw run M277 swarm/M277/forcefree_scan.py > swarm/M277/forcefree_scan.txt
Evidence level: numerical (float64 scan, RK4 with fixed step; candidates are polished in forcefree_polish.py).

Geometry of a conic in the unit 1/om (X31's convention, t = om l): Bishop curvature
    e^{i rho t} (a cos t - i b sin t),   a = alpha/om, b = 1/(alpha om), alpha^2 = A + e, rho = J/om.
Half a cell is t in [0, pi/2].  l1 = normal line at t = 0, l2 = normal line at t = pi/2.
Closed after q cells iff  f1 = 0 (the lines meet) and cos(angle) = d_x = cos(pi p/q).
For each rational angle the closed geometries form curves in (a, b, rho); seeds come from a grid in (a, b) at a few
rho, and all curves are followed in rho together (vectorized Newton).  On each closed geometry the transforms n are the
real roots of H(n)/n (degree 5); pp is evaluated at each; a sign change of pp along a branch of transforms is a closed
force-free third-order solution.
"""
import json
import numpy as np
import sympy as sp

data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
A_, J_, nu_, om_ = sp.symbols("A J nu om")
H = sp.cancel(sp.sympify(data["residuals"][0]) / nu_)
Hc = sp.lambdify((A_, J_, om_), sp.Poly(H, nu_).all_coeffs(), "numpy")
PP = sp.lambdify((A_, J_, om_, nu_), sp.sympify(data["Q2"]["pp"]), "numpy")
print("degree of H/n in n:", sp.Poly(H, nu_).degree(), flush=True)
NSTEP = 400


def closing(a, b, rho):
    """Vectorized over arrays a, b, rho of one shape (N,).  Returns f1, d_x."""
    a, b, rho = (np.asarray(z, dtype=float) for z in (a, b, rho))
    N = a.shape[0]
    y = np.zeros((12, N)); y[5] = 1; y[6] = 1; y[10] = 1

    def rhs(t, y):
        k1 = ((a + b) * np.cos((rho - 1) * t) + (a - b) * np.cos((rho + 1) * t)) / 2
        k2 = ((a + b) * np.sin((rho - 1) * t) + (a - b) * np.sin((rho + 1) * t)) / 2
        out = np.empty_like(y)
        out[0:3] = y[3:6]; out[3:6] = k1 * y[6:9] + k2 * y[9:12]; out[6:9] = -k1 * y[3:6]; out[9:12] = -k2 * y[3:6]
        return out
    h = (np.pi / 2) / NSTEP
    for i in range(NSTEP):
        t = i * h
        s1 = rhs(t, y); s2 = rhs(t + h / 2, y + h / 2 * s1); s3 = rhs(t + h / 2, y + h / 2 * s2); s4 = rhs(t + h, y + h * s3)
        y = y + h / 6 * (s1 + 2 * s2 + 2 * s3 + s4)
    c = rho * np.pi / 2
    d = -np.sin(c) * y[6:9] + np.cos(c) * y[9:12]
    return -y[1] * d[2] + y[2] * d[1], d[0]


def newton(a, b, rho, target, iters=6):
    """Vectorized Newton in (a, b) at fixed rho.  Returns a, b, residual."""
    a, b = a.copy(), b.copy()
    N = len(a)
    hh = 1e-6
    for _ in range(iters):
        f1, dx = closing(np.concatenate([a, a + hh, a]), np.concatenate([b, b, b + hh]), np.concatenate([rho, rho, rho]))
        F = np.stack([f1[:N], dx[:N] - target])
        Ja = np.stack([(f1[N:2 * N] - f1[:N]) / hh, (dx[N:2 * N] - dx[:N]) / hh])
        Jb = np.stack([(f1[2 * N:] - f1[:N]) / hh, (dx[2 * N:] - dx[:N]) / hh])
        det = Ja[0] * Jb[1] - Jb[0] * Ja[1]
        det = np.where(np.abs(det) < 1e-14, 1e-14, det)
        da = (F[0] * Jb[1] - Jb[0] * F[1]) / det
        db = (Ja[0] * F[1] - F[0] * Ja[1]) / det
        lim = np.maximum(1.0, np.maximum(np.abs(da), np.abs(db)) / 0.3)
        a -= da / lim; b -= db / lim
    f1, dx = closing(a, b, rho)
    return a, b, np.maximum(np.abs(f1), np.abs(dx - target))


def transforms(a, b, rho):
    om = 1 / np.sqrt(a * b)
    al2 = a / b
    A = (al2 + 1 / al2) / 2
    J = rho * om
    r = np.roots(np.array(Hc(A, J, om), dtype=float))
    out = []
    for z in r:
        if abs(z.imag) < 1e-7 * max(1.0, abs(z)) and abs(z.real) > 1e-7 and abs(z.real - om) > 1e-7:
            out.append((z.real, float(PP(A, J, om, z.real))))
    return A, om, J, sorted(out)


TARGETS = [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (1, 6), (5, 6), (1, 7), (2, 7), (3, 7)]
DR = 0.02
RMAX = 2.0
ag = np.linspace(0.3, 6.0, 96)
bg = np.linspace(0.04, 3.0, 96)
AA, BB = np.meshgrid(ag, bg, indexing="ij")
branches = {}          # (p, q, id) -> dict rho_index -> (a, b)
for rho0 in (0.0, 0.5, -0.5, 1.0, -1.0, 1.5, -1.5):
    f1, dx = closing(AA.ravel(), BB.ravel(), np.full(AA.size, rho0))
    f1 = f1.reshape(AA.shape); dx = dx.reshape(AA.shape)
    for (p, q) in TARGETS:
        target = np.cos(np.pi * p / q)
        g = dx - target
        sa, sb = [], []
        for i in range(len(ag) - 1):
            for j in range(len(bg) - 1):
                if bg[j + 1] >= ag[i]:
                    continue
                c1 = [f1[i, j], f1[i + 1, j], f1[i, j + 1], f1[i + 1, j + 1]]
                c2 = [g[i, j], g[i + 1, j], g[i, j + 1], g[i + 1, j + 1]]
                if min(c1) < 0 < max(c1) and min(c2) < 0 < max(c2):
                    sa.append((ag[i] + ag[i + 1]) / 2); sb.append((bg[j] + bg[j + 1]) / 2)
        if not sa:
            continue
        a, b, res = newton(np.array(sa), np.array(sb), np.full(len(sa), rho0), target, iters=8)
        seeds = []
        for x, y, r in zip(a, b, res):
            if r < 1e-8 and x > y > 0.01 and x < 12 and all(abs(x - s[0]) + abs(y - s[1]) > 1e-5 for s in seeds):
                seeds.append((x, y))
        i0 = int(round(rho0 / DR))
        new = []
        for s in seeds:
            known = False
            for key, br in branches.items():
                if key[0] == p and key[1] == q and i0 in br and abs(br[i0][0] - s[0]) + abs(br[i0][1] - s[1]) < 1e-4:
                    known = True
            if not known:
                new.append(s)
        if not new:
            continue
        # follow all new seeds in both directions
        for direction in (1, -1):
            a = np.array([s[0] for s in new]); b = np.array([s[1] for s in new])
            pa, pb = a.copy(), b.copy()
            alive = np.ones(len(new), dtype=bool)
            for m, s in enumerate(new):
                branches.setdefault((p, q, f"{rho0}:{m}"), {})[i0] = (s[0], s[1])
            idx = i0
            while alive.any() and abs((idx + direction) * DR) <= RMAX + 1e-9:
                idx += direction
                rho = np.full(len(new), idx * DR)
                ga, gb = 2 * a - pa, 2 * b - pb
                na, nb, res = newton(ga, gb, rho, target, iters=4)
                ok = alive & (res < 1e-8) & (np.abs(na - a) + np.abs(nb - b) < 0.4) & (nb > 0.01) & (na < 12)
                # a < b is the same curve with the roles of the two extrema exchanged; keep following
                for m in range(len(new)):
                    if ok[m]:
                        branches[(p, q, f"{rho0}:{m}")][idx] = (na[m], nb[m])
                alive = ok
                pa, pb = np.where(ok, a, pa), np.where(ok, b, pb)
                a, b = np.where(ok, na, a), np.where(ok, nb, b)
    print(f"seeds at rho = {rho0} done; branches so far {len(branches)}", flush=True)

json.dump([dict(p=key[0], q=key[1], id=key[2], points=[[i * DR, float(br[i][0]), float(br[i][1])] for i in sorted(br)])
           for key, br in sorted(branches.items())], open("swarm/M277/closed_conic_branches.json", "w"))
allcand = []
for key in sorted(branches):
    br = branches[key]
    p, q, _ = key
    idxs = sorted(br)
    rows = [(i * DR, br[i], *transforms(br[i][0], br[i][1], i * DR)) for i in idxs]
    print(f"angle pi*{p}/{q}, branch {key[2]}: rho from {rows[0][0]:.2f} to {rows[-1][0]:.2f} ({len(rows)} points); "
          f"A from {min(r[2] for r in rows):.3f} to {max(r[2] for r in rows):.3f}", flush=True)
    for i in range(0, len(rows), 12):
        rho, v, A, om, J, tr = rows[i]
        print(f"    rho {rho:6.2f} a {v[0]:.5f} b {v[1]:.5f} A {A:.5f} om {om:.5f} | (n, pp):",
              [(round(t[0], 4), round(t[1], 4)) for t in tr], flush=True)
    for r0, r1 in zip(rows[:-1], rows[1:]):
        if abs(r1[0] - r0[0]) > DR * 1.01 or len(r0[5]) != len(r1[5]):
            continue
        for t0, t1 in zip(r0[5], r1[5]):
            if t0[1] * t1[1] < 0 and abs(t0[0] - t1[0]) < 0.3 * max(abs(t0[0]), 0.05) and abs(t0[1]) < 50 and abs(t1[1]) < 50:
                w = t0[1] / (t0[1] - t1[1])
                cand = dict(p=p, q=q, rho=r0[0] + w * (r1[0] - r0[0]), a=r0[1][0] + w * (r1[1][0] - r0[1][0]),
                            b=r0[1][1] + w * (r1[1][1] - r0[1][1]), n=t0[0] + w * (t1[0] - t0[0]), branch=key[2])
                allcand.append(cand)
                print("    CANDIDATE force-free closed:", cand, flush=True)
json.dump(allcand, open("swarm/M277/forcefree_candidates.json", "w"), indent=1)
print("candidates:", len(allcand))
