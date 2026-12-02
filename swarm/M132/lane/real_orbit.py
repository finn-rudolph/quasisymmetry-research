"""M132: the candidate in its real embedding sigma+: integrate the level-<=4 ODE (X64 export) numerically and look at
the orbit (Xi_4 along s, |K|, Q, J, periodicity). Control: the same with rho perturbed (Xi_4 must then vary).
Usage: python real_orbit.py [S_MAX=60] [embedding +1|-1]
"""
import json, sys
from fractions import Fraction
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
import mpmath as mp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hz

SMAX = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
EMB = int(sys.argv[2]) if len(sys.argv) > 2 else 1
mp.mp.dps = 40
ex = json.loads((HERE / 'exact_point.json').read_text())
D = ex['D']


def val(name):
    a, b, _ = ex['coords'][name]
    return mp.mpf(Fraction(a).numerator) / Fraction(a).denominator + EMB * mp.mpf(Fraction(b).numerator) / Fraction(b).denominator * mp.sqrt(D)


g2, b2, gb = val('gam*gam'), val('bet*bet'), val('gam*bet')
gam = mp.sqrt(g2)
bet = gb / gam
pt = {'gam': gam, 'bet': bet, 'rho': val('rho'), 'hF': val('hF'), 'hFF': val('hFF'), 'omF': val('omF'),
      'lFF': val('lFF'), 'lGG': val('lGG')}
print('point (k = 1):', {k: mp.nstr(v, 15) for k, v in pt.items()})
print('bet^2 check:', mp.nstr(bet ** 2 - b2, 5))
c = [float(pt[k]) for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')]

mdl = hz.Model()
X = sp.symbols('x0:13')
C = sp.symbols('c0:5')


def topoly(P):
    e = 0
    for m, d in P.items():
        cf = 0
        for ce, (a, b) in d.items():
            cf += (sp.Rational(a.numerator, a.denominator) + sp.I * sp.Rational(b.numerator, b.denominator)) * \
                sp.Mul(*[C[i] ** ce[i] for i in range(5)])
        e += cf * sp.Mul(*[X[i] ** m[i] for i in range(13)])
    return e


exprs = [topoly(P) for P in mdl.polys]
subsinv = {X[9]: 1 / X[0], X[10]: 1 / X[1], X[11]: 1 / X[4], X[12]: 1 / X[5]}
fs = [sp.lambdify((X[:9], C), e.subs(subsinv), 'numpy') for e in exprs]


def rhs(s, y, cc):
    x = y[:9] + 1j * y[9:]
    v = np.array([complex(f(x, cc)) for f in fs[:9]])
    return np.concatenate([v.real, v.imag])


def xi(x, cc):
    return complex(fs[9](x, cc))


def run(rho_shift=0.0):
    I = 1j
    x0 = np.array([1, 1, I * float(gam), -I * float(gam), I * float(bet), -I * float(bet),
                   float(pt['rho']) + rho_shift, float(pt['rho']) + rho_shift, 0], dtype=complex)
    y0 = np.concatenate([x0.real, x0.imag])
    ss = np.linspace(0, SMAX, 26)
    sol = solve_ivp(rhs, (0, SMAX), y0, t_eval=ss, args=(c,), method='DOP853', rtol=1e-13, atol=1e-15)
    xs = sol.y[:9] + 1j * sol.y[9:]
    XI = np.array([xi(xs[:, i], c) for i in range(xs.shape[1])])
    return sol.t, xs, XI


for shift in (0.0, 1e-3):
    t, xs, XI = run(shift)
    print('\nrho shift %g: integrated to s = %.2f (%d points)' % (shift, t[-1], len(t)))
    print('  Xi_4: min %.12g max %.12g (spread %.3g); imag max %.3g' % (XI.real.min(), XI.real.max(),
                                                                       XI.real.max() - XI.real.min(), abs(XI.imag).max()))
    K = xs[0]
    print('  |K|: min %.6g max %.6g ; reality |Kb - conj K| max %.2g' % (abs(K).min(), abs(K).max(),
                                                                     abs(xs[1] - K.conj()).max()))
    print('  |Q|: min %.6g max %.6g ; J: min %.6g max %.6g (imag %.2g)' % (abs(xs[4]).min(), abs(xs[4]).max(),
          xs[8].real.min(), xs[8].real.max(), abs(xs[8].imag).max()))
    if shift == 0.0:
        Cc = float(pt['hF'] + gam ** 2 - 4 * bet * gam)
        tau = float(gam - 2 * bet)
        xcl = -np.sqrt(-Cc) * np.tan(np.sqrt(-Cc) * t)
        xnum = (xs[2] / xs[0]).real
        print('  closed form check: max |Re(g/K) - (-sqrt(-C) tan(sqrt(-C) s))| = %.3g; max |K - e^{i tau s}| = %.3g; '
              'max |Im(g/K) - gam| = %.3g' % (abs(xnum - xcl).max(), abs(xs[0] - np.exp(1j * tau * t)).max(),
                                             abs((xs[2] / xs[0]).imag - float(gam)).max()))
        for i in range(0, len(t), 5):
            print('   s=%6.2f |K|=%.6f argK=%+.4f |g|=%.6f |Q|=%.6f argQ=%+.4f Q1=%.5f%+.5fi J=%+.6f Xi=%.10f' % (
                t[i], abs(K[i]), np.angle(K[i]), abs(xs[2][i]), abs(xs[4][i]), np.angle(xs[4][i]),
                xs[6][i].real, xs[6][i].imag, xs[8][i].real, XI[i].real))
