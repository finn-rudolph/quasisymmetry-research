"""Vacuum limit of the level-1 condition against M25's R1 (swarm/M25/runs/stage6_real.pkl), exact over Q.
P_k = l_k = 0; q is expressed through M25's g by (1 + a^2) g = -4 h^2 a + 2 k' a - 8 k q (the vacuum limit of g)."""
import pickle
from pline import *
from flint import fmpq_mpoly_ctx, Ordering
B = make_base()
L = LineSystem(B, verbose=False)
for n in range(1, 5):
    L.solve(n)
E4 = L.cond['E4_re21']
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names'] + ['KI']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
V = dict(zip(names, ctx.gens()))
R1 = ctx.from_dict({m + (0,): c for m, c in d['polys']['R1_im'].items()})
print('M25 R1_re terms', len(R1), ' R1_im terms', len(d['polys']['R1_im']))
nxt = {}
for b in 'khag':
    for j in range(4):
        nxt[names.index('%s%d' % (b, j))] = V['%s%d' % (b, j + 1)]
iKI = names.index('KI')
def Dv(f):
    out = ctx.from_dict({})
    for i, dg in enumerate(f.degrees()):
        if dg > 0:
            if i == iKI:
                out = out + f.derivative(i) * (-V['k1'] * V['KI'] ** 2)
            else:
                out = out + f.derivative(i) * nxt[i]
    return out
# q = (2 k' a - 4 h^2 a - (1 + a^2) g) / (8 k)
q0 = (2 * V['k1'] * V['a0'] - 4 * V['h0'] ** 2 * V['a0'] - (1 + V['a0'] ** 2) * V['g0']) * V['KI'] * fmpq(1, 8)
qj = [q0]
for j in range(3):
    qj.append(Dv(qj[-1]))
img = []
for n in B.names:
    if n == 'K0':
        img.append(V['k0'])
    elif n[0] in 'kha' and n[1:].isdigit():
        img.append(V[n] if n in V else ctx.from_dict({}))
    elif n[0] == 'q' and n[1:].isdigit():
        j = int(n[1:]); img.append(qj[j] if j < len(qj) else ctx.from_dict({}))
    elif n == 'Q':
        img.append(None)
    else:
        img.append(ctx.from_dict({}))
# clear Q first: multiply by (1 + a^2)^deg and reduce
dq = E4.degrees()[B.iQ]
E4c = B.red(E4 * (1 + B.a0 ** 2) ** dq)
assert E4c.degrees()[B.iQ] == 0
img[B.iQ] = ctx.from_dict({})
for i, n in enumerate(B.names):
    if E4c.degrees()[i] > 0 and n[0] in 'kha' and n not in V:
        raise SystemExit('jet beyond M25 ring: ' + n)
Ev = E4c.compose(*img, ctx=ctx)
# clear KI
dk = Ev.degrees()[iKI]
Ev = Ev * V['k0'] ** dk
rel = V['k0'] * V['KI'] - 1
Ev = divmod(Ev, rel)[1]
assert Ev.degrees()[iKI] == 0
print('vacuum E4 * (1+a^2)^%d * k^%d: terms' % (dq, dk), len(Ev))
c1, f1 = Ev.factor()
c2, f2 = R1.factor()
print('factors of ours :', c1, [(str(f) if len(f) < 4 else '%d terms' % len(f), e) for f, e in f1])
print('factors of M25 R1:', c2, [(str(f) if len(f) < 4 else '%d terms' % len(f), e) for f, e in f2])
big1 = [f for f, e in f1 if len(f) >= 4]
big2 = [f for f, e in f2 if len(f) >= 4]
assert len(big1) == 1 and len(big2) == 1
r = big1[0] - big2[0]
r2 = big1[0] + big2[0]
print('VACUUM LEVEL 1 = M25 R1 (up to a unit):', r.is_zero() or r2.is_zero())
