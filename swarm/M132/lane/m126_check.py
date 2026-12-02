"""M132: check the candidate against M126's level-3 and level-4 residuals BEFORE the reduction of Prop. 7.1
(swarm/M126/lane/code/level4.py: C3, w11, e03, e12 from the near-axis expansion), not against the X64 export.

The candidate's orbit (hz.py, mod a large prime P where the exact point of Q(sqrt D) reduces) gives the jets
K_j, g_j, Q_j, Qb_j at s = 0. For a residual E (a polynomial in K0, Kb0, g0, gb0, u0, ub0, Q_j, Qb_j and the
constants), D^k E evaluated on the jets is the k-th s-derivative of E along the solution (the level-2 rule of
level4.py is the same as hz.py's K', g'). hFFF (absent from the export; Xi_4 = const fixes it) is solved from
e03(s = 0) = 0. Expected: C3, w11, e12 and e03 vanish with all their derivatives (orders 0..M).
Usage: python m126_check.py [M=6]
"""
import sys
from fractions import Fraction
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / 'M126' / 'lane' / 'code'))
import hz
from orbit_ideal import pick_prime, point
from sympy import sqrt_mod
import level4, dalg

M = int(sys.argv[1]) if len(sys.argv) > 1 else 6
P, cm = pick_prime(10 ** 15)
gam, bet = point(P, cm)
I = int(sqrt_mod(-1, P))
c = [cm[k] for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')]
N = M + 8
mdl = hz.Model()
xi, A = mdl.run(hz.fix_state(gam, bet, cm['rho'], I, P), c, N, P, I)
env = {'K0': A[0][0], 'Kb0': A[1][0], 'g0': A[2][0], 'gb0': A[3][0], 'u0': pow(A[0][0], -1, P),
       'ub0': pow(A[1][0], -1, P), 'I': I, 'hF': c[0], 'hFF': c[1], 'omF': c[2], 'lFF': c[3], 'lGG': c[4],
       'omG': 0, 'lFG': 0}
for j in range(N + 1):
    env['Q%d' % j] = A[4][j]
    env['Qb%d' % j] = A[5][j]


def ev(p, hfff=None):
    tot = 0
    for m, cf in p.d.items():
        t = cf.numerator * pow(cf.denominator, -1, P) % P
        for v, e in m:
            if v == 'hFFF':
                if hfff is None:
                    raise KeyError('hFFF')
                val = hfff
            else:
                val = env[v]
            t = t * pow(val, e, P) % P
        tot = (tot + t) % P
    return tot


d = level4.compute(3, verbose=False)      # sets the derivation (level4.rule)
print('prime P = %d; jets to order %d; X^j Xi_4 = 0 for j = 1..%d (hz): %s' % (P, N, N, all(v == 0 for v in xi[1:])))
# hFFF from e03 = 0 at s = 0 (e03 is affine in hFFF)
e03 = d['e03']
assert e03.degree_in('hFFF') == 1
a1 = ev(e03.coeff('hFFF', 1))
a0 = ev(e03.coeff('hFFF', 0))
hfff = (-a0) * pow(a1, -1, P) % P
print('hFFF from e03(0) = 0: %d (mod P)' % hfff)
for name in ('C3', 'w11', 'e12', 'e03'):
    E = d[name]
    vals = []
    for k in range(M + 1):
        vals.append(ev(E, hfff))
        E = E.D()
    print('%-4s and its s-derivatives 0..%d along the orbit: %s' % (name, M, ['0' if v == 0 else 'NONZERO' for v in vals]),
          flush=True)
# control: the same with a perturbed rho (a non-V orbit): e03 derivatives must not all vanish
xi2, A2 = mdl.run(hz.fix_state(gam, bet, cm['rho'] + 1, I, P), c, N, P, I)
for j in range(N + 1):
    env['Q%d' % j] = A2[4][j]; env['Qb%d' % j] = A2[5][j]
env.update({'K0': A2[0][0], 'Kb0': A2[1][0], 'g0': A2[2][0], 'gb0': A2[3][0]})
E = d['e03']
a1 = ev(E.coeff('hFFF', 1)); a0 = ev(E.coeff('hFFF', 0)); h2 = (-a0) * pow(a1, -1, P) % P
vals = []
for k in range(M + 1):
    vals.append(ev(E, h2)); E = E.D()
print('control (rho + 1): e03 derivatives 0..%d: %s; C3 at s=0: %s' % (
    M, ['0' if v == 0 else 'NONZERO' for v in vals], 'zero' if ev(d['C3']) == 0 else 'NONZERO'))
