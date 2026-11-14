"""Validate the P1 <-> V(B) dictionary at M9's class-(b) jet (float64).  M8.

M9's swarm/M9/jets_Z_M2deg10.npz: Cartesian embedding x(psi, s, t) of a non-symmetric QS chart jet (P1 normal form,
rank M_6 = 162, v = d_s(E,F) in the kernel).  Here: invert x(q) at q = 0, B(X) = d_t x(q(X)), u(X) = d_s x(q(X)) as
Cartesian Taylor series at x0 = x(0); rescale X = R X'; build A_8(B) (float) and check A_8 u = 0, singular values,
and the strain of u.
usage: m9check.py [R]
"""
import sys
import itertools
import numpy as np

R = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
d = np.load('swarm/M9/jets_Z_M2deg10.npz', allow_pickle=True)
mon = d['monos']
vd = int(d['valid_degree'])
n = min(vd, 9)
print('valid degree', vd, 'using n =', n)


def mask(n):
    i = np.arange(n + 1)
    return (i[:, None, None] + i[None, :, None] + i[None, None, :]) <= n


class FS:
    def __init__(self, a):
        self.a = a

    @staticmethod
    def zero():
        return FS(np.zeros((n + 1,) * 3))

    @staticmethod
    def const(c):
        z = FS.zero()
        z.a[0, 0, 0] = c
        return z

    def __add__(self, o):
        return FS(self.a + (o.a if isinstance(o, FS) else FS.const(o).a))

    __radd__ = __add__

    def __sub__(self, o):
        return FS(self.a - (o.a if isinstance(o, FS) else FS.const(o).a))

    def __mul__(self, o):
        if not isinstance(o, FS):
            return FS(self.a * o)
        out = np.zeros_like(self.a)
        for (i, j, k) in np.argwhere(np.abs(self.a) > 0):
            out[i:, j:, k:] += self.a[i, j, k] * o.a[:n + 1 - i, :n + 1 - j, :n + 1 - k]
        out[~mask(n)] = 0
        return FS(out)

    __rmul__ = __mul__

    def d(self, ax):
        a = np.zeros_like(self.a)
        k = np.arange(1, n + 1, dtype=float)
        if ax == 0:
            a[:n] = self.a[1:] * k[:, None, None]
        elif ax == 1:
            a[:, :n] = self.a[:, 1:] * k[None, :, None]
        else:
            a[:, :, :n] = self.a[:, :, 1:] * k[None, None, :]
        return FS(a)


def from_monos(c):
    s = FS.zero()
    for (i, j, k), v in zip(mon, c):
        if i + j + k <= n:
            s.a[i, j, k] = v
    return s


def compose(f, Q):
    """f(Q0, Q1, Q2) for series Q without constant term."""
    pw = []
    for ax in range(3):
        row = [FS.const(1.0)]
        for _ in range(n):
            row.append(row[-1] * Q[ax])
        pw.append(row)
    out = FS.zero()
    for (i, j, k) in np.argwhere(np.abs(f.a) > 0):
        out = out + pw[0][i] * pw[1][j] * pw[2][k] * f.a[i, j, k]
    return out


X = [from_monos(d['x'][c]) for c in range(3)]
x0 = np.array([X[c].a[0, 0, 0] for c in range(3)])
Jq = np.array([[X[c].a[tuple(np.eye(3, dtype=int)[a])] for a in range(3)] for c in range(3)])   # dx_c/dq_a
Ji = np.linalg.inv(Jq)
# q(Y) with Y = local Cartesian (X - x0) / R scaled: x(q) - x0 = R Y
Y = [FS.zero() for _ in range(3)]
for c in range(3):
    e = [0, 0, 0]
    e[c] = 1
    Y[c].a[tuple(e)] = R
Nl = [X[c] - x0[c] for c in range(3)]
for c in range(3):           # nonlinear part of x(q) - x0
    for a in range(3):
        Nl[c].a[tuple(np.eye(3, dtype=int)[a])] = 0.0
q = [FS.zero() for _ in range(3)]
for it in range(n + 1):
    Nq = [compose(Nl[c], q) for c in range(3)]
    rhs = [Y[c] - Nq[c] for c in range(3)]
    q = [sum((rhs[c] * Ji[a, c] for c in range(3)), FS.zero()) for a in range(3)]
chk = [compose(X[c] - x0[c], q) - Y[c] for c in range(3)]
print('inversion residual', max(np.abs(c.a).max() for c in chk))
Bq = [X[c].d(2) for c in range(3)]
Uq = [X[c].d(1) for c in range(3)]
B = [compose(Bq[c], q) for c in range(3)]
U = [compose(Uq[c], q) for c in range(3)]
# vector fields in the scaled coordinates Y: B_Y = B / R (components), same direction; u_Y = u / R
L = 8
cm = [m for dd in range(L + 1) for m in itertools.product(range(dd + 1), repeat=3) if sum(m) == dd]
rm = [m for dd in range(L) for m in itertools.product(range(dd + 1), repeat=3) if sum(m) == dd]
cidx = {m: i for i, m in enumerate(cm)}
ridx = {m: i for i, m in enumerate(rm)}
nc, nr = len(cm), len(rm)
A = np.zeros((4 * nr, 3 * nc))
for c in range(3):
    for al in cm:
        if sum(al) == 0:
            continue
        col = c * nc + cidx[al]
        for i in range(3):
            if al[i] == 0:
                continue
            sig = list(al)
            sig[i] -= 1
            for (eq, comp) in ((i, c), (c, i)):
                Bc = B[comp].a
                for dl in itertools.product(range(L), repeat=3):
                    if sum(dl) > L - sum(al):
                        continue
                    tg = tuple(sig[t] + dl[t] for t in range(3))
                    if tg in ridx and Bc[dl] != 0:
                        A[eq * nr + ridx[tg], col] += al[i] * Bc[dl]
        if al[c] > 0:
            sig = list(al)
            sig[c] -= 1
            A[3 * nr + ridx[tuple(sig)], col] += al[c]
uvec = np.zeros(3 * nc)
for c in range(3):
    for m in cm:
        uvec[c * nc + cidx[m]] = U[c].a[m]
res = A @ uvec
print(f'|A_8 u| / (|A_8| |u|) = {np.linalg.norm(res) / (np.linalg.norm(A) * np.linalg.norm(uvec)):.2e}')
# by row degree
rdeg = np.array([sum(m) for m in rm] * 4)
print('  |A_8 u| by row degree:', [f'{np.linalg.norm(res[rdeg == k]):.1e}' for k in range(L)])
sv = np.linalg.svd(A, compute_uv=False)
print('singular values sigma_k/sigma_1 at k = 468..474:', [f'{sv[k - 1] / sv[0]:.1e}' for k in range(468, 475)])
G = np.array([[U[i].a[tuple(np.eye(3, dtype=int)[j])] for j in range(3)] for i in range(3)])
S = (G + G.T) / 2
b0 = np.array([B[c].a[0, 0, 0] for c in range(3)])
print('strain of u at x0 (scaled):', np.round(np.linalg.eigvalsh(S), 6), ' |S b0|/|S||b0| =',
      f'{np.linalg.norm(S @ b0) / (np.linalg.norm(S) * np.linalg.norm(b0)):.1e}')
