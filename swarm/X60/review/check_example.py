"""Referee check of the example at the end of X60 Section 4: near a spherical graph of the convex curve with radius of
curvature u(theta) = 1 + cos(2 theta)/2, vertical perturbations make the integral of tau/kappa^2 nonzero (level 2
then allows elliptic data, known result 3). Spectral differentiation, N = 256 (more points amplify rounding noise in the four derivatives)."""
import numpy as np
N = 256
th = 2*np.pi*np.arange(N)/N
kf = np.fft.fftfreq(N, 1/N)
def D(f): return np.real(np.fft.ifft(1j*kf*np.fft.fft(f)))
def prim(f):   # periodic primitive of a mean-zero function
    F = np.fft.fft(f); F[0] = 0; F[1:] = F[1:]/(1j*kf[1:]); return np.real(np.fft.ifft(F))
u = 1 + np.cos(2*th)/2
# planar curve: eta' = u (cos, sin) in theta
ex, ey = u*np.cos(th), u*np.sin(th)
assert abs(ex.mean()) < 1e-14 and abs(ey.mean()) < 1e-14
eta = np.array([prim(ex), prim(ey)])
eta -= eta.mean(axis=1, keepdims=True)
def curv_tors(X):
    X1, X2, X3 = (np.array([D(c) for c in X]), None, None)
    X2 = np.array([D(c) for c in X1]); X3 = np.array([D(c) for c in X2])
    c = np.cross(X1.T, X2.T).T
    sp = np.linalg.norm(X1, axis=0)
    kap = np.linalg.norm(c, axis=0)/sp**3
    tau = np.einsum('ij,ij->j', c, X3)/np.einsum('ij,ij->j', c, c)
    return kap, tau, sp
# C = y kappa + (y'/kappa)' on the planar curve (arclength derivatives), f' = C - mean(C)
kap0, tau0, sp0 = curv_tors(np.vstack([eta, 0*th]))
ds = lambda f, sp: D(f)/sp
y0 = kap0**-2
C = y0*kap0 + ds(ds(y0, sp0)/kap0, sp0)
Cbar = np.sum(C*sp0)/np.sum(sp0)
fprime_theta = (C - Cbar)*sp0          # df/dtheta
f = prim(fprime_theta)
print(f'planar: max|tau| = {np.max(np.abs(tau0)):.1e}; C at theta=0, pi/2: {C[0]:.4f}, {C[N//4]:.4f} '
      f'(lane: u + 2u_thth = -5/2, 9/2); first variation int (C-Cbar)^2 ds = {np.sum((C-Cbar)**2*sp0)*2*np.pi/N:.4f}')
for R in (5.0, 20.0):
    r2 = np.sum(eta**2, axis=0)
    base = np.vstack([eta, np.sqrt(R**2 - r2) - R])
    for eps in (0.0, 1e-3, -1e-3, 1e-2):
        X = base + np.vstack([0*th, 0*th, eps*f])
        kap, tau, sp = curv_tors(X)
        L = np.sum(sp)*2*np.pi/N
        I = np.sum(tau/kap**2*sp)*2*np.pi/N
        print(f'R = {R:5.1f}, eps = {eps:+.0e}: L = {L:.6f}, int y tau ds = {I:+.6e}, ratio to eps = '
              f'{(I/eps if eps else float("nan")):+.4f}')
