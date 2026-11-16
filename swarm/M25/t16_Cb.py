"""C_b with g3 eliminated; is it proportional to C_a?"""
import sys, time, pickle
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from phase import *
t0 = time.time()
d = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
P = Phase(4, 4, 3)
assert P.names == d['names']
Q = {k: P.ctx.from_dict(v[0]) for k, v in d['polys'].items()}     # numerators (denominators are monomials)
ig3, ik4 = P.ix['g3'], P.ix['k4']
def short(f, n=400):
    if f.is_zero(): return '0'
    c, fs = f.factor()
    s = str(c) + ' * ' + ' * '.join(('(%s)^%d' % (str(g), e) if e > 1 else '(%s)' % str(g)) if len(g) < 30 else '[%d terms]^%d' % (len(g), e) for g, e in fs)
    return s
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    print(nm, 'd/dg3 =', short(Q[nm].derivative(ig3)), ' d/dk4 =', short(Q[nm].derivative(ik4)))
Ca, Cb = Q['Ca'], Q['Cb']
assert Ca.derivative(ig3).is_zero() and Cb.derivative(ik4).is_zero()
cT = Q['T11_re'].derivative(ig3); cB = Cb.derivative(ig3)
Cb2 = cT*Cb - cB*Q['T11_re']
assert Cb2.derivative(ig3).is_zero()
print('Cb2 terms', len(Cb2), time.time() - t0, flush=True)
c, fs = Cb2.factor()
print('Cb2 factors:', [(str(q) if len(q) < 30 else '%d terms' % len(q), e) for q, e in fs], time.time() - t0, flush=True)
c, fa = Ca.factor()
print('Ca factors:', [(str(q) if len(q) < 30 else '%d terms' % len(q), e) for q, e in fa])
CA = [q for q, e in fa if len(q) > 30][0]
big = [q for q, e in fs if len(q) > 30]
for q in big:
    print('big factor of Cb2: %d terms; equals Ca core: %s' % (len(q), (q == CA) or (q == -CA)))
    dg = dict(zip(P.names, q.degrees())); print('   degrees', {n: dg[n] for n in P.names if dg[n]})
pickle.dump({'names': P.names, 'CA': CA.to_dict(), 'CB': [q.to_dict() for q in big]}, open('swarm/M25/runs/stage5_conditions.pkl', 'wb'))
dg = dict(zip(P.names, CA.degrees())); print('CA degrees', {n: dg[n] for n in P.names if dg[n]})
for t in ('k3', 'h3', 'g2'):
    print('CA: d/d%s = %s' % (t, short(CA.derivative(P.ix[t]))))
