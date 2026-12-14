"""Numerical independent check of the signed Lemma 6 integral on the sheared ellipsoid e7.
No angular QS is assumed. The vacuum field, coordinate map and label use M188's chart.
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M188 swarm/M188/review/shear.py
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from web_test2 import member

f = member('e7')
L = 5*f.L


def line(u, n=1):
    s = solve_ivp(f.rhs, (0., L), (u, f.v0, 0.), method='DOP853',
                  atol=1e-14, rtol=5e-14, t_eval=np.linspace(0., L, n+1))
    if not s.success:
        raise RuntimeError(s.message)
    return s.y


def vfinal(u):
    return line(u)[1, -1] - f.v0


def deriv(fun, x, step):
    return (8*(fun(x+step)-fun(x-step)) - (fun(x+2*step)-fun(x-2*step)))/(12*step)


u0 = brentq(vfinal, f.u0+0.125/f.kappa, f.u0+0.208/f.kappa, xtol=1e-12)
n = 8192
u, v, potential = line(u0, n)
err = np.hypot(u[-1]-u0, v[-1]-f.v0)
rot = np.unwrap(np.arctan2(v-f.v0, u-f.u0))
print('u,v at zeta=0:', u0, f.v0, '5-turn section error', err, 'winding', (rot[-1]-rot[0])/(2*np.pi))
assert err < 1e-9 and abs(rot[-1]-rot[0]-2*np.pi) < 1e-8
u, v, z = u[:-1], v[:-1], np.arange(n)*L/n
assert np.all(np.abs(f.kappa*(u-f.u0)) < f.K) and np.all(np.abs(f.kappa*(v-f.v0)) < f.K)
assert np.all((u+v>0) & (u+v<4*f.Kg) & (np.abs(u-v)<4*f.Kg))
print('absolute label drift', np.ptp(f.psi(u, v, z)))
Bcoord = np.stack(f.contra(u,v,z)[:3], axis=1)
for step, dh in [(0.0006, 0.002), (0.0003, 0.001)]:
    # Columns of DX and the section label derivatives from the embedding and label alone.
    def jac(fun):
        def part(i):
            def shifted(delta):
                args = [u, v, z]
                args[i] = args[i]+delta
                return fun(*args).T
            return deriv(shifted, 0., step)
        return np.stack([part(i) for i in range(3)], axis=-1)
    DX, ds = jac(f.X), jac(f.psi)
    B = np.einsum('ijk,ik->ij', DX, Bcoord)
    sgrad = np.linalg.solve(DX.transpose(0, 2, 1), ds[..., None])[..., 0]
    s2 = np.einsum('ij,ij->i', sgrad, sgrad)
    nu = sgrad/np.sqrt(s2)[:, None]
    # H=tangent x normal.  tau_g dl = - H . d(normal).
    m = np.linalg.det(DX[0])*Bcoord[0,2]
    predicted = m*deriv(vfinal, u0, dh)/ds[0,0]**2
    print('spatial step', step, 'return step', dh, 'flux density', m, 'return shear', predicted)
    for stride in [2, 1]:
        w = nu[::stride]
        freq = np.fft.fftfreq(len(w), L/len(w))
        dn = np.fft.ifft(2j*np.pi*freq[:,None]*np.fft.fft(w, axis=0), axis=0).real
        integ = -2*L*np.mean(np.sum(np.cross(B[::stride], w)*dn, axis=1)/s2[::stride])
        rel = abs(integ/predicted-1)
        print('samples',len(w), 'torsion integral', integ, 'relative difference', rel)
        assert rel < 1e-6
