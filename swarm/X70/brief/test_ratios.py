"""(a) generic tori, (b) symmetric controls, (c) cheap candidates for 'all ratios pass' without a symmetry.

For each configuration: the PDE residual, the scan over ratios theta in [0, pi) of s_min/s_max of the N^2 x 2
matrix [f1_c, f2_c] (0 iff the ratio passes), its minimum, and the real roots of astra's sextic at a few point
pairs (with their common roots).
"""
import sys
import numpy as np
from torus import Torus, fourier_field

N = int(sys.argv[1]) if len(sys.argv) > 1 else 48
rng = np.random.default_rng(70)
G_gen = [[1.0, 0.3], [0.3, 1.7]]


def pos(f, base=1.0):
    return lambda X, Y: base * np.exp(f(X, Y))


def report(name, T, ntheta=720):
    th = np.linspace(0, np.pi, ntheta, endpoint=False)
    r = np.array([T.sigma_ratio((np.cos(t), np.sin(t)))[0] for t in th])
    i = np.argmin(r)
    # local minima
    locmin = [j for j in range(ntheta) if r[j] <= r[j - 1] and r[j] <= r[(j + 1) % ntheta]]
    locmin = sorted(locmin, key=lambda j: r[j])[:6]
    print(f"== {name}: PDE residual {T.last_res:.1e}; s_min/s_max over ratios: min {r[i]:.3e} at theta={th[i]:.4f}; "
          f"max {r.max():.3e}; local minima " + ", ".join(f"{th[j]:.3f}:{r[j]:.2e}" for j in locmin))
    # sextics at a few pairs
    rng2 = np.random.default_rng(1)
    roots_all = []
    for _ in range(4):
        P = tuple(rng2.integers(0, T.N, 2))
        Q = tuple(rng2.integers(0, T.N, 2))
        coef, fit = T.sextic(P, Q)
        scale = np.abs(coef).max()
        # roots in tan(theta) = c2/c1: sum coef_i c1^(6-i) c2^i, set c1 = 1: poly in u = c2/c1
        pc = coef[::-1]  # highest power of u first
        rts = np.roots(pc) if scale > 1e-12 else np.array([])
        real = sorted(np.arctan(r_.real) % np.pi for r_ in rts if abs(r_.imag) < 1e-6 * (1 + abs(r_)))
        roots_all.append(real)
        print(f"   pair {P},{Q}: max|coef| {scale:.3e}, fit err {fit:.1e}, real ratio roots theta = "
              + ", ".join(f"{x:.4f}" for x in real))
    return r


cases = []
# (a) generic tori
for k in range(3):
    phi = fourier_field(rng, 3, 0.6)
    lm = fourier_field(rng, 3, 0.6)
    cases.append((f"generic {k}", Torus(N, G_gen, phi, pos(lm))))
# (b) symmetric controls
phi = fourier_field(rng, 3, 0.6, "x")
lm = fourier_field(rng, 3, 0.6, "x")
cases.append(("symmetric: phi(x), m(x) (dy Killing)", Torus(N, G_gen, phi, pos(lm))))
phi = fourier_field(rng, 3, 0.6, "x-y")
lm = fourier_field(rng, 3, 0.6, "x-y")
cases.append(("symmetric: phi(x-y), m(x-y) (dx+dy Killing)", Torus(N, G_gen, phi, pos(lm))))
# (c) candidates
phi = fourier_field(rng, 3, 0.6, "x")
lm = fourier_field(rng, 3, 0.6, "y")
cases.append(("candidate: phi(x), m(y)", Torus(N, [[1, 0], [0, 1]], phi, pos(lm))))
phi = fourier_field(rng, 3, 0.6, "x-y")
lm = fourier_field(rng, 3, 0.6, "x+y")
cases.append(("candidate: phi(x-y), m(x+y)", Torus(N, [[1, 0], [0, 1]], phi, pos(lm))))
phi = fourier_field(rng, 3, 0.6, "x")
cases.append(("candidate: phi(x), m = 1 (g has the symmetry, m trivially)", Torus(N, G_gen, phi, lambda X, Y: 1 + 0 * X)))
lm = fourier_field(rng, 3, 0.6)
cases.append(("candidate: phi = 0 (flat g), m generic", Torus(N, G_gen, lambda X, Y: 0 * X, pos(lm))))
lm = fourier_field(rng, 3, 0.6)
cases.append(("candidate: phi = log m / 2 + 0, m generic (|beta|^2 weighted)", Torus(N, G_gen, lambda X, Y: 0.5 * lm(X, Y), pos(lm))))
lm = fourier_field(rng, 3, 0.6)
cases.append(("candidate: phi = -log m, m generic", Torus(N, G_gen, lambda X, Y: -lm(X, Y), pos(lm))))

for name, T in cases:
    report(name, T)
