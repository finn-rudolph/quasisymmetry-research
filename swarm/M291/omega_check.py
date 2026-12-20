"""M291: direct numerical check of the near-circle O(delta^2) monodromy generator G_tot of omega3.py.

For given Cauchy data (n, c) build chi = Re[c(x,y) e^{in phi}] (harmonic completion to degree 3, as in omega3.py),
the closure field delta^2 (alpha ln R + beta Z) with (alpha, beta) = -d, and integrate the exact field-line ODE
  d(x,y)/dphi = R^2 (d_R Phi, d_Z Phi) / (1 + delta chi_phi),  Phi = phi + delta chi + delta^2 (alpha ln R + beta Z).
Find the closed orbit (Newton on the return map), the monodromy M (central differences), and compare
(M - I)/delta^2 (Richardson in delta) with G_tot = G + 2 pi [[alpha, 0], [2 beta, 0]] from the sympy formulas.
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/omega_check.py > swarm/M291/omega_check.txt"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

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


def const(expr):
    return sp.expand(sp.expand(expr) * E ** 3).coeff(E, 3)


def antider(expr, n):
    expr = sp.expand(expr * E ** 3)
    return sum(expr.coeff(E, 3 + k) * E ** k / (sp.I * n * k) for k in (-2, -1, 1, 2))


def gtot(C, n):
    Cb = sp.conjugate(C)
    Cb = sp.expand(Cb.subs({sp.conjugate(x): x, sp.conjugate(y): y}))
    chi = (C * E + Cb / E) / 2
    chi_phi = sp.I * n * (C * E - Cb / E) / 2
    R = 1 + x
    V1 = [sp.expand(R ** 2 * sp.diff(chi, v)) for v in (x, y)]
    V2 = [sp.expand(-V * chi_phi) for V in V1]
    at0 = lambda f: sp.expand(f.subs({x: 0, y: 0}))
    u1 = [antider(at0(V), n) for V in V1]
    var = (x, y)
    A1 = [[at0(sp.diff(V1[i], var[j])) for j in range(2)] for i in range(2)]
    A2 = [[sum(at0(sp.diff(V1[i], var[k], var[j])) * u1[k] for k in range(2)) + at0(sp.diff(V2[i], var[j]))
           for j in range(2)] for i in range(2)]
    A1t = [[antider(A1[i][j], n) for j in range(2)] for i in range(2)]
    G = np.array([[complex(sp.N(2 * sp.pi * (const(A2[i][j]) + const(sum(A1[i][k] * A1t[k][j] for k in range(2))))))
                   for j in range(2)] for i in range(2)]).real
    d = np.array([complex(sp.N(const(sum(A1[i][k] * u1[k] for k in range(2))) + const(at0(V2[i])))) for i in range(2)]).real
    al, be = -d[0], -d[1]
    return G + 2 * np.pi * np.array([[al, 0.0], [2 * be, 0.0]]), al, be, chi


def run(n, free, label):
    C = jets(free, n, 3)
    Gt, al, be, chi = gtot(C, n)
    ph = sp.Symbol("ph", real=True)
    chi_f = chi.subs(E, sp.exp(sp.I * n * ph))
    fx = sp.lambdify((x, y, ph), sp.re(sp.expand(sp.diff(chi_f, x))), "numpy")
    fy = sp.lambdify((x, y, ph), sp.re(sp.expand(sp.diff(chi_f, y))), "numpy")
    fp = sp.lambdify((x, y, ph), sp.re(sp.expand(sp.diff(chi_f, ph))), "numpy")
    print(f"## {label} (n = {n}): closure alpha = {al:+.6f}, beta = {be:+.6f}")
    print(f"   G_tot (sympy) = {np.round(Gt, 5).tolist()}, trace {np.trace(Gt):+.1e}, "
          f"omega = {(Gt[0,1]-Gt[1,0])/2:+.5f}, det = {np.linalg.det(Gt):+.5f}")
    res = {}
    for delta in (2e-3, 1e-3):
        def rhs(p, u):
            X, Y = u
            R = 1 + X
            dR = delta * fx(X, Y, p) + delta ** 2 * al / R
            dZ = delta * fy(X, Y, p) + delta ** 2 * be
            den = 1 + delta * fp(X, Y, p)
            return [R ** 2 * dR / den, R ** 2 * dZ / den]

        def ret(u0):
            s = solve_ivp(rhs, (0, 2 * np.pi), u0, rtol=1e-13, atol=1e-16, method="DOP853")
            return s.y[:, -1]

        u = np.zeros(2)
        for it in range(8):
            F = ret(u) - u
            h = 1e-7
            Jm = np.array([(ret(u + h * e) - ret(u - h * e)) / (2 * h) for e in np.eye(2)]).T
            u = u - np.linalg.solve(Jm - np.eye(2), F)
            if np.linalg.norm(F) < 1e-15:
                break
        h = 1e-6
        M = np.array([(ret(u + h * e) - ret(u - h * e)) / (2 * h) for e in np.eye(2)]).T
        res[delta] = (M - np.eye(2)) / delta ** 2
        tr = np.trace(M)
        iota = np.arccos(np.clip(tr / 2, -1, 1)) / (2 * np.pi) if abs(tr) <= 2 else float("nan")
        print(f"   delta = {delta:.0e}: closed orbit {u}, |F| {np.linalg.norm(F):.1e}, (M-I)/delta^2 = "
              f"{np.round(res[delta], 4).tolist()}, det M - 1 = {np.linalg.det(M)-1:+.1e}, iota0 = {iota:.4e} "
              f"(pred sqrt(det G)/2pi delta^2 = {np.sqrt(max(np.linalg.det(Gt),0))/(2*np.pi)*delta**2:.4e})")
    Gr = 2 * res[1e-3] - res[2e-3]
    print(f"   Richardson (M-I)/delta^2 = {np.round(Gr, 4).tolist()}, max |diff to G_tot| = {np.abs(Gr - Gt).max():.2e}")


n = 2
b = {(0, 0): 1, (1, 0): -4, (2, 0): 10}                 # breathing, n = 2
w = {(0, 1): 1, (1, 1): -4}                             # wobble, n = 2
run(2, {**b, **{k: sp.I * v for k, v in w.items()}}, "breathing + i wobble")
run(2, w, "wobble alone")
run(2, b, "breathing alone")
run(2, {(2, 0): 1, (1, 1): 2 * sp.I}, "rotating ellipse (x+iy)^2")
