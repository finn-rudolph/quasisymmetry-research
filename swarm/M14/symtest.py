"""First-order symmetry test on the tangent space of the jet variety at a translation-invariant solution (M14).

T = projection to L-jets of ker(Jacobian of levels 0..M) at the z-family point (tangent.py).  A tangent vector
delta = (du, dn) keeps a Killing symmetry to first order iff  d_z delta + L_eta (u, n) = 0  for some Killing eta
(L_eta V = (eta.grad)V - omega x V for eta = a + omega x x).  Prints dim T and dim T_sym (at L-1 jets).
usage: symtest.py M L
"""
import sys
import numpy as np
from tj import Rows, Cols, jacobian, kernel, rank, residual, P, S3, Jet
from zjet import zjet

M = int(sys.argv[1]) if len(sys.argv) > 1 else 9
L = int(sys.argv[2]) if len(sys.argv) > 2 else 4
N = M + 3
J = zjet(N)
rows = Rows(range(0, M + 1))
levels = [-1] + list(range(0, M + 1))
cols = Cols(levels)
Jm = jacobian(J, rows, cols)
K = kernel(Jm)
# restrict to L-jets
colsL = Cols([-1] + list(range(0, L + 1)))
nL = colsL.n
T = K[:nL, :]
# basis of the projected space
from tj import rref
r, piv, R = rref(T.T.copy())
Tb = R[:r, :].T % P                       # nL x r basis
print('M', M, 'L', L, 'dim T (L-jets)', r, flush=True)


def vec_to_jet(v):
    Jd = Jet(N)
    colsL.write(Jd, v)
    return Jd


def jet_to_vecLm1(Jd):
    c = Cols([-1] + list(range(0, L)))     # (L-1)-jets: u up to degree L, n up to degree L-1
    return c.read(Jd)


def lie(eta_a, eta_w, U, Nn):
    """L_eta (U, Nn) for Killing eta = a + w x x, as Jet."""
    x = [S3.var(i, N) for i in range(3)]
    eta = [S3.const(int(eta_a[i]), N) + (x[(i + 2) % 3] * int(eta_w[(i + 1) % 3]) - x[(i + 1) % 3] * int(eta_w[(i + 2) % 3]))
           for i in range(3)]
    out = Jet(N)
    for which, V, dst in (('u', U, out.u), ('n', Nn, out.n)):
        for i in range(3):
            s = S3.const(0, N)
            for j in range(3):
                s = s + eta[j] * V[i].d(j)
            # - (w x V)_i
            wv = V[(i + 2) % 3] * int(eta_w[(i + 1) % 3]) - V[(i + 1) % 3] * int(eta_w[(i + 2) % 3])
            dst[i] = s - wv
    return out


# Killing images of the solution
E = []
for k in range(6):
    a = np.zeros(3, dtype=np.int64)
    w = np.zeros(3, dtype=np.int64)
    if k < 3:
        a[k] = 1
    else:
        w[k - 3] = 1
    E.append(jet_to_vecLm1(lie(a, w, J.u, J.n)))
E = np.array(E).T % P
print('rank of Killing images (L-1 jets):', rank(E.copy()))
# d_z of tangent vectors
D = []
for j in range(r):
    Jd = vec_to_jet(Tb[:, j])
    Jz = Jet(N)
    Jz.u = [c.d(2) for c in Jd.u]
    Jz.n = [c.d(2) for c in Jd.n]
    D.append(jet_to_vecLm1(Jz))
D = np.array(D).T % P
# dim of {c : D c in span E}: kernel of [D | E] projected to c
Kc = kernel(np.hstack([D, E]) % P)
dsym = rank(Kc[:r, :].copy()) if Kc.shape[1] else 0
print('dim T_sym (first-order symmetric tangent vectors):', dsym, 'of', r)
