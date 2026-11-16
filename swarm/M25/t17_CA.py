"""Structure of the first hidden condition CA (stage 5)."""
import sys, time, pickle
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from phase import *
d = pickle.load(open('swarm/M25/runs/stage5_conditions.pkl', 'rb'))
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
P = Phase(4, 4, 3)
CA = P.ctx.from_dict(d['CA']); S1 = P.ctx.from_dict(e['S1'])
ix = P.ix
cg = CA.derivative(ix['g2'])
c, fs = cg.factor()
big = [q for q, ee in fs if len(q) > 30][0]
print('coefficient of g2 in CA: const', c, [(str(q), ee) for q, ee in fs if len(q) < 30], '; 48-term factor == S1:', big == S1, ' == -S1:', big == -S1)
print('difference terms', len(big - S1), len(big + S1))
print('big =', big)
# s0-structure
is0 = ix['s0']
parts = {}
for m, cf in CA.to_dict().items():
    parts.setdefault(m[is0], {})[m] = cf
for e_ in sorted(parts):
    f = P.ctx.from_dict(parts[e_])
    dg = dict(zip(P.names, f.degrees()))
    print('s0^%d part: %d terms, involves' % (e_, len(f)), {n: dg[n] for n in ('k3', 'h3', 'g2', 'k2', 'h2', 'g1') if dg[n]})
N1 = P.N1
print('N1 =', N1)
