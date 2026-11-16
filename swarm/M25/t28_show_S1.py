"""Readable form of S1 (principal ODE: 2 k^2 g s' = S1) and of the top part of CA."""
import pickle, sympy as sp
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
names = e['names']
sym = {n: sp.Symbol(n) for n in names}
def tosym(dct):
    tot = 0
    for m, c in dct.items():
        t = sp.Rational(int(c.p), int(c.q))
        for n, ex in zip(names, m):
            if ex: t *= sym[n]**ex
        tot += t
    return tot
S1 = tosym(e['S1'])
k, k1, k2, h, h1, g, g1, a, s = [sym[n] for n in ('k0', 'k1', 'k2', 'h0', 'h1', 'g0', 'g1', 'a0', 's0')]
P = sp.Poly(S1, s, g1, k2, h1)
for mon, co in sorted(P.terms(), reverse=True):
    print(mon, ':', sp.factor(co))
