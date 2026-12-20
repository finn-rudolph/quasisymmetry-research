"""Probe of trace.py at small eps: which Fourier modes of A, C are large, and which equation carries the residual."""
import sys, numpy as np
sys.path.insert(0, 'swarm/M289')
import trace as T
eps = float(sys.argv[1]); M = int(sys.argv[2])
u, modes, nrm = T.solve(eps, M, verbose=False)
mA, mC = modes
nA, nC = len(mA), len(mC)
a = np.hypot(u[:nA], u[nA:2*nA]); c = np.hypot(u[2*nA:2*nA+nC], u[2*nA+nC:2*nA+2*nC])
print("eps", eps, "M", M, "residual", nrm)
print("largest A modes (m,n,amp):", [(int(mA[i,0]), int(mA[i,1]), float('%.2e' % a[i])) for i in np.argsort(-a)[:14]])
print("largest C modes with n != 0:", [(int(mC[i,0]), int(mC[i,1]), float('%.2e' % c[i])) for i in np.argsort(-c*(mC[:,1]!=0))[:10]])
# A modes with n = -1 or +1 versus m
for n in (-1, 1):
    sel = mA[:,1] == n
    print("A, n = %d, amplitude by m:" % n, ["%d:%.1e" % (m, x) for m, x in zip(mA[sel,0], a[sel])])
th, ph, shape = T.grid(4*M)
bA, bC = T.Basis(mA, th, ph), T.Basis(mC, th, ph)
R = T.resid(*T.unpack(u, bA, bC), th, ph, eps, shape)
E1, E2 = R[:R.size//2].reshape(shape), R[R.size//2:].reshape(shape)
print("max|E1| %.2e max|E2| %.2e" % (np.abs(E1).max(), np.abs(E2).max()))
for name, E in (("E1", E1), ("E2", E2)):
    F = np.abs(np.fft.fft2(E)) / E.size
    k = np.fft.fftfreq(shape[0], 1.0/shape[0]).astype(int)
    idx = np.dstack(np.unravel_index(np.argsort(-F.ravel())[:8], F.shape))[0]
    print(name, "largest residual harmonics (m,n,amp):", [(int(k[i]), int(k[j]), float('%.1e' % F[i,j])) for i, j in idx])
