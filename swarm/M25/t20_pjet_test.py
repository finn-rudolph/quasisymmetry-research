"""Test of the pointwise engine: generic slice (k0, h0, a0, g0, s0 numeric), nominal stages 5-7;
compare with the symbolic S1 (a2) and CA."""
import sys, time, random, pickle
from pjet import *
p = 2147483629
random.seed(3)
num = {'k0': 1, 'h0': random.randrange(2, 50), 'a0': random.randrange(2, 50), 'g0': random.randrange(2, 50)}
s0v = random.randrange(2, 50)
core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
E = Eng(p, 7, num, core, verbose=True)
k0, h0, a0, g0 = [num[n] for n in ('k0', 'h0', 'a0', 'g0')]
k1 = E.gen['k1']
# a1 = [4ks - 2k1 a - 4kh + 4(k^2+h^2)a + (1+a^2)g]/(2k)
E.val['a1'] = (E.c(4*k0*s0v - 4*k0*h0 + 4*(k0*k0 + h0*h0)*a0 + (1 + a0*a0)*g0) - k1*(2*a0)) * pow(2*k0, -1, p)
for w in (5, 6, 7):
    E.solve_stage(w)
print('conditions:', [(st, len(f)) for st, f in E.conditions])
d = pickle.load(open('swarm/M25/runs/stage5_conditions.pkl', 'rb'))
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
names = d['names']
def spec(dct, extra):
    out = E.zero
    for m, c in dct.items():
        t = E.c(int(c.p) * pow(int(c.q), -1, p) % p)
        for n, ex in zip(names, m):
            if ex:
                t = t * (extra[n] if n in extra else E.val[n])**ex
        out = out + t
    return out
CA = spec(d['CA'], {'s0': E.c(s0v)})
for st, f in E.conditions:
    lead = f.leading_coefficient(); leadc = CA.leading_coefficient()
    print('condition (stage %d, %d terms) proportional to CA (%d terms):' % (st, len(f), len(CA)), f * int(leadc) == CA * int(lead))
