"""M277. Polish the candidates of forcefree_scan.py: closed force-free members of the conic family x31.

Run: swarm/sw run M277 swarm/M277/forcefree_polish.py > swarm/M277/forcefree_closed.txt
Unknowns (a, b, rho, n); equations: f1 = 0 (normal lines meet), d_x = cos(pi p/q), H(n, om, A, J) = 0, pp = 0, with
om = 1/sqrt(a b), A = (a/b + b/a)/2, J = rho om (X31's closing map, float64, RK4 with 4000 steps per half cell;
X31's H and pp from swarm/X31/runs/pressure_frequency_solutions.json).  Newton with a finite-difference Jacobian.
Then the whole curve is integrated over q cells: closure error, tangent return, and the least distance between
points that are not neighbours along the curve (a crude embedding test on 400 q points).
Evidence level: numerical (float64).  Candidates with n -> 0 are sign changes of the factor n of pp, not solutions.
"""
import json
import numpy as np
import sympy as sp

data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
A_, J_, nu_, om_ = sp.symbols("A J nu om")
Hn = sp.lambdify((A_, J_, om_, nu_), sp.cancel(sp.sympify(data["residuals"][0]) / nu_), "numpy")
FORMS = {k: sp.lambdify((A_, J_, om_, nu_), sp.sympify(v), "numpy") for blk in ("Q2", "Q3") for k, v in data[blk].items()}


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


def geom(a, b, rho):
    om = 1 / np.sqrt(a * b)
    al2 = a / b
    return (al2 + 1 / al2) / 2, om, rho * om


def F(v, target):
    a, b, rho, n = v
    y, _ = path(a, b, rho, np.pi / 2, 4000)
    c = rho * np.pi / 2
    d = -np.sin(c) * y[6:9] + np.cos(c) * y[9:12]
    A, om, J = geom(a, b, rho)
    return np.array([-y[1] * d[2] + y[2] * d[1], d[0] - target, Hn(A, J, om, n), FORMS["pp"](A, J, om, n)])


cands = json.load(open("swarm/M277/forcefree_candidates.json"))
out = []
for c in cands:
    p, q = c["p"], c["q"]
    if abs(c["n"]) < 0.02:
        print(f"p/q = {p}/{q}, rho = {c['rho']:.4f}: n = {c['n']:.2e}: sign change of the factor n, skipped")
        continue
    target = np.cos(np.pi * p / q)
    v = np.array([c["a"], c["b"], c["rho"], c["n"]], dtype=float)
    okc = False
    for it in range(12):
        f0 = F(v, target)
        if np.max(np.abs(f0)) < 1e-11:
            okc = True
            break
        Jm = np.zeros((4, 4))
        for j in range(4):
            dv = np.zeros(4); dv[j] = 1e-6 * max(1.0, abs(v[j]))
            Jm[:, j] = (F(v + dv, target) - F(v - dv, target)) / (2 * dv[j])
        try:
            step = np.linalg.solve(Jm, f0)
        except np.linalg.LinAlgError:
            break
        lim = max(1.0, np.max(np.abs(step)) / 0.2)
        v = v - step / lim
    f0 = F(v, target)
    a, b, rho, n = v
    if not (np.max(np.abs(f0)) < 1e-9 and a > 0 and b > 0 and abs(n) > 1e-3):
        print(f"p/q = {p}/{q}, rho = {c['rho']:.4f}: Newton did not converge (residual {np.max(np.abs(f0)):.1e}); no result")
        continue
    A, om, J = geom(a, b, rho)
    I2 = J + (n - om) * A
    consts = {k: float(fn(A, J, om, n)) for k, fn in FORMS.items()}
    # the whole curve, in the unit 1/om: q cells = t in [0, q pi]
    nst = 4000 * q
    y, pts = path(a, b, rho, q * np.pi, nst, keep=nst // (400 * q))
    close = float(np.linalg.norm(y[:3]))
    tang = float(np.linalg.norm(y[3:6] - np.array([0, 0, 1.0])))
    N = len(pts)
    D = np.linalg.norm(pts[:, None, :] - pts[None, :, :], axis=2)
    idx = np.arange(N)
    sep = np.abs(idx[:, None] - idx[None, :]); sep = np.minimum(sep, N - sep)
    mind = float(D[sep > N // (8 * q)].min())
    diam = float(D.max())
    rec = dict(p=p, q=q, a=a, b=b, rho=rho, A=A, om=om, J=J, n=n, lam=n / om, I2=I2, w=q * n / (2 * om),
               residual=float(np.max(np.abs(f0))), closure=close / om, tangent=tang, min_distance=mind / om,
               diameter=diam / om, length=q * np.pi / om, kmin=float(np.sqrt(A - np.sqrt(A * A - 1))),
               kmax=float(np.sqrt(A + np.sqrt(A * A - 1))), **consts)
    out.append(rec)
    print(f"p/q = {p}/{q}: A = {A:.10f}, om = {om:.10f}, J = {J:.10f}, n = {n:.10f} (n/om = {n / om:.6f}), I2 = {I2:.8f}; "
          f"residual {rec['residual']:.1e}; pp = {consts['pp']:.1e}, I4 = {consts['I4']:.6f}, j2 = {consts['j2']:.6f}; "
          f"w = n g = {rec['w']:.6f}; whole curve: |x(L) - x(0)| = {rec['closure']:.1e}, |T(L) - T(0)| = {tang:.1e}, "
          f"L = {rec['length']:.4f}, diameter {rec['diameter']:.3f}, least distance of non-neighbours "
          f"{rec['min_distance']:.4f} ({'embedded on this grid' if rec['min_distance'] > 0.02 * rec['diameter'] else 'self-intersecting or nearly'})",
          flush=True)
json.dump(out, open("swarm/M277/forcefree_closed.json", "w"), indent=1)
print("closed force-free members of x31 found:", len(out), "| embedded on the grid:",
      sum(1 for r in out if r["min_distance"] > 0.02 * r["diameter"]))
