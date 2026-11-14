"""Exact second-order obstruction test for the non-symmetric drift directions (M14).

x0 = translation-invariant point, J = Jacobian of all levels 0..M (kernel K cached by symtest2.py), F quadratic with
F(x0) = 0, so F(x0 + a) = J a + Q(a, a).  For a kernel vector v0 whose 5-jet is a non-symmetric direction, and junk
k in K_junk (kernel vectors with zero projection to levels <= L), Q(k, k) only enters levels >= 2L+2 > M, so the
second-order condition  J w + Q(v0 + k, v0 + k) = 0  is AFFINE in (w, k):
      J w + 2 Q(v0, k) = -Q(v0, v0),   2Q(v0, k) = F(x0+v0+k) - F(x0+v0) - F(x0+k).
Solvable  <=> the direction is unobstructed at second order inside W_M.
usage: second.py M L ntrials [mode]   mode = ns (default: random combination of the 3 non-symmetric directions)
                                       or sym (control: random symmetric direction, must be solvable)
"""
import sys
import numpy as np
from tj import Rows, Cols, jacobian, residual, kernel, rank, rref, P, Jet, S3
from zjet import zjet

M, L, ntr = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
mode = sys.argv[4] if len(sys.argv) > 4 else 'ns'
N = M + 3
SC = '/tmp/claude-1000/-home-d92-Code-mhd/0e6a3276-44be-4af9-8274-8821eef5b649/scratchpad'
import os
J0 = zjet(N)
rows = Rows(range(0, M + 1))
cols = Cols([-1] + list(range(0, M + 1)))
x0 = cols.read(J0)
Jm = jacobian(J0, rows, cols)
fK = f'{SC}/kerz_M{M}_P{P}.npy'
if os.path.exists(fK):
    K = np.load(fK)
else:
    K = kernel(Jm.copy())
    np.save(fK, K)
print('dim T (5-jet projection):', rank(K[:Cols([-1] + list(range(0, L + 1))).n, :].copy()), flush=True)
nL = Cols([-1] + list(range(0, L + 1))).n
rng = np.random.default_rng(7)

# low projection, symmetric subspace (n keeps the d_z symmetry to first order: d_z dn in span of Killing images)
Klow = K[:nL, :] % P
cLm1 = Cols([-1] + list(range(0, L)))
isn1 = np.array([w == 'n' for (w, c, m) in cLm1.items])
colsL = Cols([-1] + list(range(0, L + 1)))


def dz_n(vlow):
    Jd = Jet(N)
    colsL.write(Jd, vlow)
    Jz = Jet(N)
    Jz.n = [c.d(2) for c in Jd.n]
    return cLm1.read(Jz)[isn1]


def lie_n(a, w):
    x = [S3.var(i, N) for i in range(3)]
    eta = [S3.const(int(a[i]), N) + (x[(i + 2) % 3] * int(w[(i + 1) % 3]) - x[(i + 1) % 3] * int(w[(i + 2) % 3]))
           for i in range(3)]
    out = Jet(N)
    for i in range(3):
        s = S3.const(0, N)
        for j in range(3):
            s = s + eta[j] * J0.n[i].d(j)
        out.n[i] = s - (J0.n[(i + 2) % 3] * int(w[(i + 1) % 3]) - J0.n[(i + 1) % 3] * int(w[(i + 2) % 3]))
    return cLm1.read(out)[isn1]


E = []
for t in range(6):
    a = np.zeros(3, dtype=np.int64)
    w = np.zeros(3, dtype=np.int64)
    (a if t < 3 else w)[t % 3] = 1
    E.append(lie_n(a, w))
E = np.array(E).T % P
D = np.array([dz_n(Klow[:, j]) for j in range(K.shape[1])]).T % P
# coefficients c (on K) with d_z dn(K c) in span E  -> symmetric kernel combinations
Kc = kernel(np.hstack([D, E]) % P)
Csym = Kc[:K.shape[1], :] % P                    # columns: coefficient vectors of symmetric kernel elements
Kj = kernel(Klow.copy())                          # coefficient vectors of junk (zero low projection)
print('kernel', K.shape[1], ' junk', Kj.shape[1], ' symmetric (incl. junk)', rank(Csym.copy()), flush=True)
Vjunk = (K @ Kj) % P


def Fres(x):
    Jx = Jet(N)
    cols.write(Jx, x % P)
    return residual(Jx, rows)


Fj = [Fres(x0 + Vjunk[:, j]) for j in range(Vjunk.shape[1])]   # = Q(k,k) (zero in rows <= M by levels)
print('max nonzero entries of Q(k,k) over junk:', max(int(np.count_nonzero(f)) for f in Fj), flush=True)
fW = f'{SC}/cokerz_M{M}_P{P}.npy'
if os.path.exists(fW):
    W = np.load(fW)
else:
    W = kernel(Jm.T.copy()).T % P        # left kernel of J (cokernel basis), computed once
    np.save(fW, W)
print('cokernel of J:', W.shape[0], flush=True)


def mdot(A, v):
    """(A @ v) mod P without int64 overflow (inner dimension split into blocks of 512)."""
    out = np.zeros(A.shape[0], dtype=np.int64)
    for i in range(0, A.shape[1], 512):
        out = (out + (A[:, i:i + 512] % P) @ (v[i:i + 512] % P)) % P
    return out
for tr in range(ntr):
    if mode == 'sym':
        c = (Csym @ rng.integers(0, P, size=Csym.shape[1])) % P
    else:
        c = rng.integers(0, P, size=K.shape[1])
    v0 = (K @ c) % P
    is_sym = rank(np.hstack([Csym, c[:, None]]) % P) == rank(Csym.copy())
    Q00 = Fres(x0 + v0)
    WB = np.array([mdot(W, (Fres(x0 + v0 + Vjunk[:, j]) - Q00 - Fj[j]) % P) for j in range(Vjunk.shape[1])]).T
    b = (-mdot(W, Q00)) % P
    rA = rank(WB.copy())
    rAb = rank(np.hstack([WB, b[:, None]]) % P)
    print(f'trial {tr} ({mode}, v0 symmetric: {is_sym}): |W Q(v0,v0)| nonzero {int(np.count_nonzero(b))}, '
          f'rank WB {rA}, rank [WB|b] {rAb} -> '
          f'{"SOLVABLE (unobstructed at 2nd order)" if rAb == rA else "OBSTRUCTED at 2nd order"}', flush=True)
