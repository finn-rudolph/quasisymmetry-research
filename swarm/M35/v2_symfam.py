"""Fact 1_p (exact over Q): on the line data of the fields with a Killing V(B)-witness v = c(psi) u,
     m_v := c u_c affine in x (m_v'' = 0),  s_v = 0,  a(x) ARBITRARY,  profiles P, l ARBITRARY,
the conditions of normal levels 1 and 3 (E4, E6_*) vanish identically.
     lambda = -a l0 - i a'/(1 - i a) - pi_v,   pi_v := m_v'/m_v,  pi_v' = -pi_v^2;
     s_v/c = h + a'/2 + 2 q - K a + (1 - a^2)(P0 + l0)/2 = 0  gives q."""
import sys, time
from plib import *
from flint import fmpq_mpoly_ctx, Ordering
t0 = time.time()
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
B, cond, extra = run_engine(nmax)
NA, NP = 8, 7
names = ['a%d' % j for j in range(NA + 1)] + ['pr', 'pi'] + ['P%d' % j for j in range(NP + 1)] + ['l%d' % j for j in range(NP + 1)] + ['Q']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
V = dict(zip(names, ctx.gens()))
zero = ctx.from_dict({})
a0, a1, Q, pr, pi = V['a0'], V['a1'], V['Q'], V['pr'], V['pi']
rel = a0 ** 2 * Q + Q - 1
def red(f):
    return divmod(f, rel)[1] if not f.is_zero() else f
k0 = red(-a0 * V['l0'] + a0 * a1 * Q - pr)
h0 = red(-a1 * Q - pi)
Dtab = {}
for j in range(NA):
    Dtab[names.index('a%d' % j)] = V['a%d' % (j + 1)]
Dtab[names.index('pr')] = -(pr * pr - pi * pi)
Dtab[names.index('pi')] = -2 * pr * pi
for j in range(NP):
    Dtab[names.index('P%d' % j)] = -a0 * V['P%d' % (j + 1)] - 2 * k0 * V['P%d' % j]
    Dtab[names.index('l%d' % j)] = -a0 * V['l%d' % (j + 1)]
Dtab[names.index('Q')] = -2 * a0 * a1 * Q * Q
def D(f):
    out = zero
    for i, dg in enumerate(f.degrees()):
        if dg > 0:
            out = out + f.derivative(i) * Dtab[i]
    return red(out)
K0 = red(k0 - a0 * V['P0'])
q0 = red(-(h0 + a1 * fmpq(1, 2) - K0 * a0 + (1 - a0 ** 2) * (V['P0'] + V['l0']) * fmpq(1, 2)) * fmpq(1, 2))
jets = {'k': [k0], 'h': [h0], 'q': [q0]}
for nm in 'khq':
    for j in range(6):
        jets[nm].append(D(jets[nm][-1]))
img = []
for n in B.names:
    if n == 'K0':
        img.append(K0)
    elif n[0] in 'khq' and n[1:].isdigit():
        img.append(jets[n[0]][int(n[1:])])
    elif n in V:
        img.append(V[n])
    else:
        img.append(zero)       # psi0, temps, KI (cleared before)
ok = True
for nm, f in cond.items():
    f2, e = clearKI(B, f)
    r = red(f2.compose(*img, ctx=ctx))
    print(nm, ': terms', len(f), '-> after clearing K^%d:' % e, len(f2), '; on the symmetric family:', 'ZERO' if r.is_zero() else '%d terms' % len(r),
          ' (%.0f s)' % (time.time() - t0), flush=True)
    ok = ok and r.is_zero()
# sanity: the test is not vacuous (a perturbed q does not solve it)
img2 = list(img)
for j in range(6):
    img2[B.idx['q%d' % j]] = jets['q'][j] + (1 if j == 0 else 0)
f2, e = clearKI(B, cond['E4_re21'])
r = red(f2.compose(*img2, ctx=ctx))
print('control (q -> q + 1): E4 has', len(r), 'terms (must be non-zero)')
print('FACT 1_p:', 'ALL OK' if ok and not r.is_zero() else 'FAILED')
