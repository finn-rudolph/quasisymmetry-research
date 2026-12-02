"""First-order test of astra's exceptional case at a symmetric torus.

At (phi, m) = (phi0(x), m0(x)) every ratio passes (d/dy is a Killing field preserving m). Perturb
phi -> phi0 + dphi, log m -> log m0 + dl, with dphi, dl trigonometric polynomials of degree <= K in each variable.
Residual: astra's sextic values D_PQ(c) = f1(P) f2(Q) - f2(P) f1(Q) at 13 ratios, 12 points P, all grid points Q.
Its Jacobian (central differences) has as null space the first-order deformations along which every ratio still
passes. Perturbations depending on x only keep the symmetry (2(2K+1) of them). Extra null directions would be
first-order candidates for the exceptional case without a circle isometry.
"""
import sys
import numpy as np
from torus import Torus, fourier_field

N = int(sys.argv[1]) if len(sys.argv) > 1 else 32
K = int(sys.argv[2]) if len(sys.argv) > 2 else 3
G = [[1.0, 0.3], [0.3, 1.7]] if (len(sys.argv) <= 3 or sys.argv[3] != "square") else [[1.0, 0.0], [0.0, 1.0]]
rng = np.random.default_rng(7070)
phi0 = fourier_field(rng, 3, 0.6, "x")
lm0 = fourier_field(rng, 3, 0.6, "x")

modes = [(0, 0, "c")]
for kx in range(-K, K + 1):
    for ky in range(-K, K + 1):
        if (kx, ky) > (0, 0):
            modes += [(kx, ky, "c"), (kx, ky, "s")]
nm = len(modes)
P_pts = [tuple(rng.integers(0, N, 2)) for _ in range(12)]
thetas = np.linspace(0, np.pi, 13, endpoint=False)


def basisfun(md, X, Y):
    kx, ky, t = md
    return np.cos(kx * X + ky * Y) if t == "c" else np.sin(kx * X + ky * Y)


def residual(p):
    dphi = lambda X, Y: sum(p[i] * basisfun(modes[i], X, Y) for i in range(nm))
    dl = lambda X, Y: sum(p[nm + i] * basisfun(modes[i], X, Y) for i in range(nm))
    T = Torus(N, G, lambda X, Y: phi0(X, Y) + dphi(X, Y), lambda X, Y: np.exp(lm0(X, Y) + dl(X, Y)))
    out = []
    for t in thetas:
        _, f1, f2 = T.fpair((np.cos(t), np.sin(t)))
        for P in P_pts:
            out.append((f1[P] * f2 - f2[P] * f1).ravel())
    return np.concatenate(out)


p0 = np.zeros(2 * nm)
r0 = residual(p0)
print(f"N={N} K={K} G={G}: parameters {2*nm}, residual rows {r0.size}, |r(sym)|_max = {np.abs(r0).max():.2e}")
eps = 1e-5
J = np.empty((r0.size, 2 * nm))
for i in range(2 * nm):
    e = np.zeros(2 * nm)
    e[i] = eps
    J[:, i] = (residual(e) - residual(-e)) / (2 * eps)
s = np.linalg.svd(J, compute_uv=False)
print("singular values (largest, then the 30 smallest):", f"{s[0]:.3e}")
print(" ".join(f"{x:.2e}" for x in s[-30:]))
for thr in (1e-6, 1e-8, 1e-9, 1e-10):
    print(f"nullity at rel. threshold {thr:g}: {(s < thr * s[0]).sum()}")
sym = [i for i in range(nm) if modes[i][1] == 0]
print(f"expected (x-only perturbations of phi and log m): {2*len(sym)}")
# check that the x-only directions are in the numerical null space
Jsym = J[:, sym + [nm + i for i in sym]]
print(f"|J restricted to x-only directions|_max / |J|_max = {np.abs(Jsym).max() / np.abs(J).max():.2e}")
# null space vectors: which modes do they involve?
U, S, Vt = np.linalg.svd(J, full_matrices=False)
null = Vt[S < 1e-8 * S[0]]
if null.size:
    # remove the x-only part
    mask = np.ones(2 * nm, bool)
    mask[sym] = False
    mask[[nm + i for i in sym]] = False
    print("null vectors' weight outside x-only modes:", " ".join(f"{np.linalg.norm(v[mask]):.2e}" for v in null))
