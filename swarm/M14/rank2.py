"""First-order rank test of the invariants along tangent directions at the translation-invariant point (M14).

At x0 the invariants have rank 1 (dtau ^ d(div n) = 0).  Along a deformation dn, the first-order variation of
dtau ^ d(div n) at the base point is  omega1 = dtau ^ d(delta div) + d(delta tau) ^ d(div n)  (3 components);
it vanishes along every rank-1 family, so omega1 != 0 proves that the direction raises the rank to 2.
Uses the cached kernel (second.py / symtest2.py).   usage: rank2.py M L
"""
import sys
import numpy as np
from tj import Cols, kernel, rank, rref, P, Jet, S3
from zjet import zjet

M, L = int(sys.argv[1]), int(sys.argv[2])
N = M + 3
SC = '/tmp/claude-1000/-home-d92-Code-mhd/0e6a3276-44be-4af9-8274-8821eef5b649/scratchpad'
K = np.load(f'{SC}/kerz_M{M}_P{P}.npy')
J0 = zjet(N)
colsL = Cols([-1] + list(range(0, L + 1)))
r, piv, R = rref(K[:colsL.n, :].T.copy())
Tb = R[:r, :].T % P


def tau_div(n):
    curl = [n[2].d(1) - n[1].d(2), n[0].d(2) - n[2].d(0), n[1].d(0) - n[0].d(1)]
    tau = n[0] * curl[0] + n[1] * curl[1] + n[2] * curl[2]
    dv = n[0].d(0) + n[1].d(1) + n[2].d(2)
    return tau, dv


def grad0(f):
    return np.array([int(f.d(i).a[0, 0, 0]) for i in range(3)], dtype=np.int64) % P


def wedge(a, b):
    return np.array([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]) % P


t0, d0 = tau_div(J0.n)
gt, gd = grad0(t0), grad0(d0)
print('rank-1 check at x0: dtau ^ ddiv =', wedge(gt, gd), flush=True)
# first-order variation: tau(n + e dn) - tau(n) linear part; compute via exact difference with e = 1 and quadratic
# correction: tau is quadratic in n, so  delta tau = [tau(n+dn) - tau(n-dn)]/2 ; div is linear.
W1 = []
for j in range(r):
    Jd = Jet(N)
    colsL.write(Jd, Tb[:, j])
    npl = [J0.n[i] + Jd.n[i] for i in range(3)]
    nmi = [J0.n[i] - Jd.n[i] for i in range(3)]
    h = pow(2, P - 2, P)
    dtau = (tau_div(npl)[0] - tau_div(nmi)[0]) * h
    ddiv = Jd.n[0].d(0) + Jd.n[1].d(1) + Jd.n[2].d(2)
    W1.append((wedge(gt, grad0(ddiv)) + wedge(grad0(dtau), gd)) % P)
W1 = np.array(W1).T % P
print('rank of omega1 over the', r, 'tangent directions:', rank(W1.copy()))
# restricted to the symmetric subspace: recompute T_sym(n) basis as in symtest2 (d_z dn in Killing images)
cLm1 = Cols([-1] + list(range(0, L)))
isn1 = np.array([w == 'n' for (w, c, m) in cLm1.items])
E = []
for k in range(6):
    a = np.zeros(3, dtype=np.int64)
    w = np.zeros(3, dtype=np.int64)
    (a if k < 3 else w)[k % 3] = 1
    x = [S3.var(i, N) for i in range(3)]
    eta = [S3.const(int(a[i]), N) + (x[(i + 2) % 3] * int(w[(i + 1) % 3]) - x[(i + 1) % 3] * int(w[(i + 2) % 3]))
           for i in range(3)]
    out = Jet(N)
    for i in range(3):
        s = S3.const(0, N)
        for q in range(3):
            s = s + eta[q] * J0.n[i].d(q)
        out.n[i] = s - (J0.n[(i + 2) % 3] * int(w[(i + 1) % 3]) - J0.n[(i + 1) % 3] * int(w[(i + 2) % 3]))
    E.append(cLm1.read(out)[isn1])
E = np.array(E).T % P
D = []
for j in range(r):
    Jd = Jet(N)
    colsL.write(Jd, Tb[:, j])
    Jz = Jet(N)
    Jz.n = [c.d(2) for c in Jd.n]
    D.append(cLm1.read(Jz)[isn1])
D = np.array(D).T % P
Kc = kernel(np.hstack([D, E]) % P)
Csym = Kc[:r, :] % P
print('dim T_sym(n):', rank(Csym.copy()), '; rank of omega1 on T_sym(n):', rank((W1 @ Csym) % P))
