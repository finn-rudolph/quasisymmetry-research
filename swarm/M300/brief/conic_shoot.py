"""M300 brief writer, first test: the vacuum conic as a symmetric periodic orbit of M126's field X (X64's export),
and the conditioning of the symmetric shooting problem at it.

1. The conic's state at a symmetry point (kappa maximal): K = kappa, Q = i(om0/kappa^2 - tau)/2, g = 2 kappa Q,
   Q1, Q2 by Taylor series of M126 Thm 3(b) (as swarm/M277/review/m126_conic.py), J = Im(conj(Q) Q2).
   Constants: the referee's solved values (swarm/M277/review/m126_conic.txt).
2. Integrate X (r4_exact.json; K' = g - 2 Kb Q, g' = hF K - 2 gb Q, Q'' from Q2, J' = Im(Qb1 Q2) + ImQQ3) over half a
   cell T = pi/(2 om) and over a whole cell: Xi_4 - hFFF along the orbit, the rotated-Fix residuals at T.
3. Shooting residual F(k, gam, bet, rho, hF, hFF, omF, lFF, lGG, T) = (Xi_4(x(t_i)) - Xi_4(x0), i = 1..N; the four
   rotated-Fix conditions at T). Singular values of its Jacobian at the conic (one null direction expected: scaling).
4. Basin: Levenberg-Marquardt from perturbed starts (k fixed); only with the argument 'basin' (slow: several
   minutes per start in float64; not run by the brief writer).
float64 + DOP853.  Usage: python conic_shoot.py [basin]
"""
import json
import sys
import time

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

T0 = time.time()
mp.mp.dps = 30
d = json.load(open('swarm/X64/lane/r4_exact.json'))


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


def field(x, c):
    K, Kb, g, gb, Q, Qb, Q1, Qb1, J = x
    e = env(x, c)
    Q2, Qb2 = P['Q2'](**e), P['Qb2'](**e)
    Jd = (Qb1 * Q2 - Q1 * Qb2) / 2j + P['ImQQ3'](**e)
    return [g - 2*Kb*Q, gb - 2*K*Qb, c['hF']*K - 2*gb*Q, c['hF']*Kb - 2*g*Qb, Q1, Qb1, Q2, Qb2, Jd]


def Xi(x, c):
    return P['Xi'](**env(x, c))


# real coordinates: K, g, Q, Q1 complex (8 reals), J real; the conjugate slots are filled by conj
def to_c(y):
    K, g, Q, Q1 = y[0]+1j*y[1], y[2]+1j*y[3], y[4]+1j*y[5], y[6]+1j*y[7]
    return [K, np.conj(K), g, np.conj(g), Q, np.conj(Q), Q1, np.conj(Q1), y[8]+0j]


def rhs(t, y, c):
    f = field(to_c(y), c)
    return [f[0].real, f[0].imag, f[2].real, f[2].imag, f[4].real, f[4].imag, f[6].real, f[6].imag, f[8].real]


def fix_point(k, gam, bet, rho):
    """Fix (M128): K = Kb = k, g = i gam, Q = i bet, Q1 = Qb1 = rho, J = 0."""
    return np.array([k, 0, 0, gam, 0, bet, rho, 0, 0.0])


def fix_res(y):
    K, g, Q, Q1 = y[0]+1j*y[1], y[2]+1j*y[3], y[4]+1j*y[5], y[6]+1j*y[7]
    Kb = np.conj(K)
    s = abs(K)
    return np.array([(Kb*g).real / s**3, (Kb**2*Q).real / s**4, (Kb**2*Q1).imag / s**5, y[8] / s**4])


# ---------------------------------------------------------------- the conic (lane point, 20 digits suffice here)
A = mp.mpf('3.7481243052488845431594708')
n = mp.mpf('1.0245819880420186258')
om = mp.mpf('1.1116947849158417111')
Jc = (om - n) * A
e = mp.sqrt(A**2 - 1)
om0 = -n
C = dict(hF=float(-n**2), hFF=-5.404339557141555039, omF=4.106941986243369298, omG=0.0,
         lFF=-4.133318170409706785, lFG=0.0, lGG=0.02423658463139731204)
hFFF = -12.28074839495028563


def conic_state():
    # Taylor at s0 = 0 where kappa^2 = A + e cos(2 om s) is maximal
    NT = 6
    t = mp.mpf(0)
    kap2 = lambda s: A + e * mp.cos(2*om*s)
    kap = lambda s: mp.sqrt(kap2(s))
    tau = lambda s: Jc - om / kap2(s)
    a = lambda s: mp.diff(kap, s) / (om * kap(s))
    Th = lambda s: mp.quad(tau, [0, s])
    Qt = lambda s: (-(mp.diff(kap, s)/kap(s) + om0*a(s))/2 + 1j*(om0/kap2(s) - tau(s))/2)
    Qf = lambda s: Qt(s) * mp.exp(2j*Th(s))
    Q0 = Qf(t)
    Q1 = mp.diff(Qf, t, 1)
    Q2 = mp.diff(Qf, t, 2)
    k = kap(t)
    g = 1j * k * tau(t) + 2 * k * Q0          # g = K' + 2 Kb Q, K' = i kappa tau at Theta = 0, kappa' = 0
    J = mp.im(mp.conj(Q0) * Q2)
    return k, g, Q0, Q1, Q2, J


k0, g0, Q0, Q1, Q2n, J0 = conic_state()
print('conic symmetry point: k = %s, g = %s, Q = %s, Q1 = %s, J = %s' % tuple(mp.nstr(v, 12) for v in (k0, g0, Q0, Q1, J0)))
y0 = fix_point(float(k0), float(mp.im(g0)), float(mp.im(Q0)), float(mp.re(Q1)))
x0 = to_c(y0)
print('Fix check: |Re g| %.1e |Re Q| %.1e |Im Q1| %.1e |J| %.1e' % (abs(mp.re(g0)), abs(mp.re(Q0)), abs(mp.im(Q1)), abs(J0)))
Q2X = P['Q2'](**env(x0, C))
print('Q2 from X vs Taylor: %.3e (|Q2| = %.3f)' % (abs(Q2X - complex(Q2n)), abs(complex(Q2n))))
print('Xi_4(x0) = %.15f   hFFF (referee) = %.15f   diff %.2e' % (Xi(x0, C).real, hFFF, abs(Xi(x0, C) - hFFF)))

T = float(mp.pi / (2*om))
for L, lab in ((T, 'half cell'), (2*T, 'whole cell')):
    ts = np.linspace(0, L, 41)
    sol = solve_ivp(rhs, (0, L), y0, args=(C,), method='DOP853', rtol=1e-13, atol=1e-14, t_eval=ts)
    xi = np.array([Xi(to_c(sol.y[:, i]), C).real for i in range(len(ts))])
    print('%s T = %.6f: max |Xi_4 - Xi_4(0)| = %.2e; rotated-Fix residuals at T: %s; |K(T)|^2 = %.6f (A -/+ e = %.6f, %.6f)'
          % (lab, L, np.max(abs(xi - xi[0])), np.array2string(fix_res(sol.y[:, -1]), precision=2),
             abs(sol.y[0, -1] + 1j*sol.y[1, -1])**2, float(A - e), float(A + e)))

# ---------------------------------------------------------------- shooting residual and its Jacobian
NS = 24


def unpack(z):
    k, gam, bet, rho, hF, hFF, omF, lFF, lGG, L = z
    return fix_point(k, gam, bet, rho), dict(hF=hF, hFF=hFF, omF=omF, omG=0.0, lFF=lFF, lFG=0.0, lGG=lGG), L


def F(z):
    y, c, L = unpack(z)
    ts = np.linspace(0, L, NS + 1)
    try:
        sol = solve_ivp(rhs, (0, L), y, args=(c,), method='DOP853', rtol=1e-12, atol=1e-13, t_eval=ts)
    except (ZeroDivisionError, FloatingPointError):
        return np.full(NS + 4, 1e3)
    if sol.status != 0 or sol.y.shape[1] != NS + 1:
        return np.full(NS + 4, 1e3)
    xi = np.array([Xi(to_c(sol.y[:, i]), c).real for i in range(1, NS + 1)])
    xi0 = Xi(to_c(y), c).real
    return np.concatenate([(xi - xi0) / (1 + abs(xi0)), fix_res(sol.y[:, -1])])


zc = np.array([y0[0], y0[3], y0[5], y0[6], C['hF'], C['hFF'], C['omF'], C['lFF'], C['lGG'], T])
Fc = F(zc)
print('\n|F(conic)| = %.2e' % np.linalg.norm(Fc))
h = 1e-6
Jm = np.array([(F(zc + h*np.eye(10)[i]*max(1, abs(zc[i]))) - F(zc - h*np.eye(10)[i]*max(1, abs(zc[i]))))
               / (2*h*max(1, abs(zc[i]))) for i in range(10)]).T
sv = np.linalg.svd(Jm, compute_uv=False)
print('Jacobian (%d x 10) singular values: %s' % Jm.shape, np.array2string(sv, precision=3))
Jk = Jm[:, 1:]
print('k fixed (%d x 9): %s' % Jk.shape, np.array2string(np.linalg.svd(Jk, compute_uv=False), precision=3))

# ---------------------------------------------------------------- basin
if 'basin' not in sys.argv[1:]:
    print('basin test skipped (argument basin)\ntime %.1f s' % (time.time() - T0))
    sys.exit(0)
rng = np.random.default_rng(7)
print('\nbasin (k fixed, relative perturbation of the 9 other unknowns):')
for eps in (1e-2, 1e-1):
    hits = 0
    ntry = 3
    for _ in range(ntry):
        z = zc.copy()
        z[1:] *= 1 + eps * rng.normal(size=9)
        G = lambda w: F(np.concatenate([[zc[0]], w]))
        r = least_squares(G, z[1:], method='lm', xtol=1e-14, ftol=1e-14, max_nfev=60)
        dist = np.max(abs(r.x - zc[1:]) / np.maximum(1, abs(zc[1:])))
        hits += (np.linalg.norm(r.fun) < 1e-9 and dist < 1e-6)
        other = np.linalg.norm(r.fun) < 1e-9 and dist >= 1e-6
        if other:
            print('   zero elsewhere:', np.array2string(r.x, precision=6), 'res %.1e' % np.linalg.norm(r.fun))
    print('  eps = %.0e: back to the conic %d/%d  (%.0f s)' % (eps, hits, ntry, time.time() - T0), flush=True)
print('time %.1f s' % (time.time() - T0))
sys.exit(0)
