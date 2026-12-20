"""M300: validation of engine A (eng.py).
1. Homogeneity: the scaling weights of the constants and of Xi_4.
2. A random point of Fix: the series against DOP853 on the brief's complex field (brief/conic_shoot.py's formulas).
3. The conic and P*: the even coefficients xi_2m of Xi_4 (float64 and mpmath), the Killing conditions.
Usage: swarm/sw run M300 swarm/M300/code/validate.py
"""
import json
import sys
import time

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, 'swarm/M300/code')
import eng  # noqa: E402
import pts  # noqa: E402

T0 = time.time()
d = eng.DATA
# ---- 1. weights: unknown w for PARS and for the three polynomials; state weights K 1, g 2, Q 1, Q1 2, J 4
SW = {'K0': 1, 'Kb0': 1, 'g0': 2, 'gb0': 2, 'Q0': 1, 'Qb0': 1, 'Q1': 2, 'Qb1': 2, 'J': 4, 'u0': -1, 'ub0': -1,
      'q0': -1, 'qb0': -1, 'I': 0, 'hF': 2}
unk = ['hFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'W_Q2', 'W_ImQQ3', 'W_Xi']
rows, rhs = [], []
for key in ('Q2', 'ImQQ3', 'Xi'):
    for num, den, mons in d[key]:
        r = [0.0] * len(unk)
        b = 0.0
        for v, e in mons:
            if v in SW:
                b -= SW[v] * e
            else:
                r[unk.index(v)] += e
        r[unk.index('W_' + key)] -= 1
        rows.append(r)
        rhs.append(b)
A = np.array(rows)
sol, res, rk, sv = np.linalg.lstsq(A, np.array(rhs), rcond=None)
print('1. scaling weights (K 1, g 2, Q 1, Q1 2, J 4, hF 2): rank %d of %d, residual %.1e' % (rk, len(unk), np.max(abs(A @ sol - rhs))))
print('   ', dict(zip(unk, np.round(sol, 6))))


# ---- 2. random Fix point against the complex field
def compile_poly(terms):
    parts = []
    for num, den, mons in terms:
        f = ['(%d/%d)' % (num, den)]
        for v, e in mons:
            f.append(('1j' if v == 'I' else v) + ('' if e == 1 else '**%d' % e))
        parts.append('*'.join(f))
    return eval('lambda K0,Kb0,g0,gb0,Q0,Qb0,Q1,Qb1,J,u0,ub0,q0,qb0,hF,hFF,omF,omG,lFF,lFG,lGG: ' + '+'.join(parts))


P = {k: compile_poly(v) for k, v in d.items()}


def env(x, c):
    K, Kb, g, gb, Q, Qb, Q1, Qb1, J = x
    return dict(K0=K, Kb0=Kb, g0=g, gb0=gb, Q0=Q, Qb0=Qb, Q1=Q1, Qb1=Qb1, J=J, u0=1/K, ub0=1/Kb, q0=1/Q, qb0=1/Qb, **c)


def to_c(y):
    K, g, Q, Q1 = y[0]+1j*y[1], y[2]+1j*y[3], y[4]+1j*y[5], y[6]+1j*y[7]
    return [K, np.conj(K), g, np.conj(g), Q, np.conj(Q), Q1, np.conj(Q1), y[8]+0j]


def rhs_c(t, y, c):
    x = to_c(y)
    K, Kb, g, gb, Q, Qb, Q1, Qb1, J = x
    e = env(x, c)
    Q2, Qb2 = P['Q2'](**e), P['Qb2'](**e)
    Jd = (Qb1 * Q2 - Q1 * Qb2) / 2j + P['ImQQ3'](**e)
    f = [g - 2*Kb*Q, 0, c['hF']*K - 2*gb*Q, 0, Q1, 0, Q2, 0, Jd]
    return [f[0].real, f[0].imag, f[2].real, f[2].imag, f[4].real, f[4].imag, f[6].real, f[6].imag, f[8].real]


def cdict(z):
    return dict(hF=z[4], hFF=z[5], omF=z[6], omG=0.0, lFF=z[7], lFG=0.0, lGG=z[8])


rng = np.random.default_rng(1)
z = np.array([1.0, 0.3, -0.4, 0.2, -0.7, 0.5, 1.1, -0.6, 0.8]) + 0.1 * rng.normal(size=9)
N = 24
X, xi, _ = eng.series_np(z, N)
print('\n2. random Fix point z =', np.array2string(z, precision=4))
print('   odd xi_n (must vanish): max %.1e;  even xi_2m: %s' % (np.max(abs(xi[0, 1::2])), np.array2string(xi[0, 0:10:2], precision=5)))
y0 = np.array([z[0], 0, 0, z[1], 0, z[2], z[3], 0, 0.0])
c = cdict(z)
for t in (0.05, 0.1, 0.2):
    sol = solve_ivp(rhs_c, (0, t), y0, args=(c,), method='DOP853', rtol=1e-13, atol=1e-15)
    y = sol.y[:, -1]
    tau = 1j * t
    pw = tau ** np.arange(N+1)
    Ks, gs, Qs, Q1s, Js = (X[0, 0] @ pw, 1j * (X[2, 0] @ pw), 1j * (X[4, 0] @ pw), X[6, 0] @ pw, 1j * (X[8, 0] @ pw))
    err = max(abs(Ks - (y[0]+1j*y[1])), abs(gs - (y[2]+1j*y[3])), abs(Qs - (y[4]+1j*y[5])), abs(Q1s - (y[6]+1j*y[7])), abs(Js - y[8]))
    xiv = P['Xi'](**env(to_c(y), c))
    print('   t = %.2f: |series - DOP853| = %.1e;  Xi_4(x(t)) = %.12f, series %.12f (diff %.1e, imag %.1e)'
          % (t, err, xiv.real, (xi[0] @ pw).real, abs(xiv - xi[0] @ pw), abs((xi[0] @ pw).imag)))
# Qb2 is the conjugate polynomial
e = env(to_c(sol.y[:, -1]), c)
print('   Qb2 = conj(Q2) on a real state: %.1e' % abs(P['Qb2'](**e) - np.conj(P['Q2'](**e))))

# ---- 3. conic and P*
zc, info = pts.conic()
zp = pts.pstar(+1, +1)
zq = pts.pstar(+1, -1)
print('\n3. known points (float64, N = 24): xi_2m, m = 1..12, and the Killing conditions')
for nm, zz in (('conic (kappa max)', zc), ('P* (gam > 0)', zp), ('P* (gam < 0)', zq)):
    zf = np.array([float(v) for v in zz])
    r, kc, xi = eng.resid_np(zf, 12)
    print('  %s: z = %s' % (nm, np.array2string(zf, precision=8)))
    print('     Xi_4 = %.12f; xi_2m: %s' % (xi[0, 0], np.array2string(r[0], precision=2)))
    print('     KC = %s' % np.array2string(kc[0], precision=4))
mp.mp.dps = 40
for nm, zz in (('conic', zc), ('P*', zp)):
    t1 = time.time()
    X, xi = eng.series_mp(zz, 24, mp)
    print('  mpmath 40 digits, %s: Xi_4 = %s, max |xi_2m| (m = 1..12) = %s, max |xi_odd| = %s  (%.1f s)'
          % (nm, mp.nstr(xi[0], 20), mp.nstr(max(abs(v) for v in xi[2::2]), 3), mp.nstr(max(abs(v) for v in xi[1::2]), 3), time.time() - t1))
    print('     xi_2m:', [mp.nstr(v, 3) for v in xi[2::2]])
print('time %.1f s' % (time.time() - T0))
