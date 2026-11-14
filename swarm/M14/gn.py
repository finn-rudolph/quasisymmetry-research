"""Gauss-Newton / LM search of the formal (u, n) solution variety in floats (M14).

Gauge: n_0 = e_z, sym grad u_1(0) = diag(1, -1, 0) (rotations + scale of u); the rest free.  Optional constraints
(twist, div n, |kappa| at 0 fixed to target values) keep the search away from the degenerate classes.
After convergence: invariants at 0 and the Killing test: singular values of the 6 jets L_eta(u, n) (eta in e(3)),
a (near-)zero singular value = a Killing symmetry of the configuration (to the jet order used).
usage: gn.py M seed [iters] [tw dv]
"""
import sys
import numpy as np
import tjf

M = int(sys.argv[1]) if len(sys.argv) > 1 else 6
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
iters = int(sys.argv[3]) if len(sys.argv) > 3 else 60
targets = [float(v) for v in sys.argv[4:6]] if len(sys.argv) > 5 else None
rng = np.random.default_rng(seed)
lay = tjf.Layout(M)
N = lay.N
ncol = len(lay.cols)
idx = {c: k for k, c in enumerate(lay.cols)}
fixed = {}
for c in range(3):
    fixed[idx[('n', c, (0, 0, 0))]] = 1.0 if c == 2 else 0.0
E = np.eye(3, dtype=int)
Sfix = np.diag([1.0, -1.0, 0.0])
# u_1: grad u_1 = S + A; parametrise A by free antisymmetric entries: keep u_i,(e_j) for i<j free, set the others
free = [k for k in range(ncol) if k not in fixed]
# constraint rows for the symmetric part of grad u_1 (added as equations, exact linear)
symrows = []
for i in range(3):
    for j in range(i, 3):
        a = np.zeros(ncol)
        a[idx[('u', i, tuple(E[j]))]] += 0.5
        a[idx[('u', j, tuple(E[i]))]] += 0.5
        symrows.append((a, Sfix[i, j]))


def inv0(x):
    return tjf.invariants(lay, x)


def F(x):
    r = tjf.residual(lay, x)
    extra = [a @ x - v for a, v in symrows]
    if targets is not None:
        tw, k, dv, S0 = inv0(x)
        extra += [tw - targets[0], dv - targets[1]]
    return np.concatenate([r, extra])


def Jac(x):
    J = tjf.jacobian(lay, x)
    extra = [a for a, v in symrows]
    if targets is not None:
        h = 1e-7
        for t in range(2):
            g = np.zeros(ncol)
            for k in range(ncol):
                if lay.cols[k][0] == 'n' and sum(lay.cols[k][2]) <= 1:
                    e = np.zeros(ncol)
                    e[k] = h
                    g[k] = (inv0(x + e)[[0, 2][t]] - inv0(x - e)[[0, 2][t]]) / (2 * h)
            extra.append(g)
    return np.vstack([J, np.array(extra)])


x = rng.standard_normal(ncol) * 0.5
for k, v in fixed.items():
    x[k] = v
lam = 1e-3
f = F(x)
print('start |F|', np.linalg.norm(f), flush=True)
for it in range(iters):
    Jm = Jac(x)[:, free]
    A = np.vstack([Jm, np.sqrt(lam) * np.eye(len(free))])
    b = np.concatenate([-f, np.zeros(len(free))])
    d = np.linalg.lstsq(A, b, rcond=None)[0]
    xn = x.copy()
    xn[free] += d
    fn = F(xn)
    if np.linalg.norm(fn) < np.linalg.norm(f):
        x, f = xn, fn
        lam = max(lam / 3, 1e-12)
    else:
        lam *= 10
    if it % 5 == 0 or np.linalg.norm(f) < 1e-12:
        print(f'it {it} |F| {np.linalg.norm(f):.3e} lam {lam:.1e}', flush=True)
    if np.linalg.norm(f) < 1e-13:
        break
tw, k, dv, S0 = inv0(x)
print(f'final |F| {np.linalg.norm(f):.3e}; twist {tw:.4f} |kappa| {k:.4f} div n {dv:.4f}')
# Killing test on jets up to level M-2
u, n = lay.to_arrays(x)
mk = lay.mask
Ls = []
for t in range(6):
    a = np.zeros(3)
    w = np.zeros(3)
    if t < 3:
        a[t] = 1
    else:
        w[t - 3] = 1
    xs = [np.zeros((N + 1,) * 3) for _ in range(3)]
    for i in range(3):
        xs[i][tuple(E[i])] = 1.0
    eta = [a[i] + w[(i + 1) % 3] * xs[(i + 2) % 3] - w[(i + 2) % 3] * xs[(i + 1) % 3] for i in range(3)]
    vec = []
    for V in (u, n):
        for i in range(3):
            s = sum(tjf.mul(eta[j], tjf.dif(V[i], j), mk) for j in range(3))
            s = s - (w[(i + 1) % 3] * V[(i + 2) % 3] - w[(i + 2) % 3] * V[(i + 1) % 3])
            vec.append(s[lay.deg <= M - 2])
    Ls.append(np.concatenate(vec))
sv = np.linalg.svd(np.array(Ls), compute_uv=False)
print('Killing-image singular values:', np.array2string(sv, precision=3))
np.save(f'/tmp/claude-1000/-home-d92-Code-mhd/0e6a3276-44be-4af9-8274-8821eef5b649/scratchpad/gn_M{M}_s{seed}.npy', x)
