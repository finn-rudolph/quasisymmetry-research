"""M293. Elimination of the symbolic-g system (out/sym_real_6.json) down to polynomials in (g, P).
 W from L1 (linear), R from M3 (linear), then y = nu^4 and A = X_2 by resultants.  Every step is a resultant, so a
 common solution of the equations makes every eliminant vanish (no genericity assumption).
"""
import json, sys, time
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq, Ordering

d = json.load(open(sys.argv[1]))
st = json.load(open(sys.argv[1].replace('.json', '_struct.json')))
vs = d['variables']
loc = dict(zip(vs, sp.symbols(vs)))
names = ['R', 'W', 'y', 'A', 'P', 'g']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
R, W, y, A, P, g = ctx.gens()
smap = {'vR': 0, 'vW': 1, 'vnu': 2, 'vA': 3, 'vP': 4, 'vg': 5}

def conv(expr):
    p = sp.Poly(sp.expand(expr), *[loc[v] for v in vs])
    out = {}
    for mon, c in p.terms():
        e = [0]*6
        for v, m in zip(vs, mon):
            if not m:
                continue
            assert v in smap, v
            if v == 'vnu':
                assert m % 4 == 0
                e[2] = m//4
            else:
                e[smap[v]] = m
        c = sp.Rational(c)
        out[tuple(e)] = fmpq(int(c.p), int(c.q))
    return ctx.from_dict(out)

def prim(f, drop=()):
    """strip numeric content and the given (guard) factors."""
    if not f:
        return f
    c, facs = f.factor()
    out = ctx.constant(1)
    removed = []
    for q, m in facs:
        if any(q == h or q == -h for h in drop) or all(dg == 0 for dg in q.degrees()[:5]):
            removed.append((str(q), int(m)))
            continue
        out *= q**int(m)
    return out, removed, [(len(q), tuple(int(x) for x in q.degrees()), int(m)) for q, m in facs]

t0 = time.time()
E = {}
for k in ('M3', 'M4', 'M5', 'M6', 'B6'):
    E[k] = conv(sp.sympify(d['eqs'][k].replace('^', '**'), locals=loc))
    print(k, len(E[k]), 'degrees', dict(zip(names, map(int, E[k].degrees()))), '%.0f s' % (time.time() - t0), flush=True)
D5 = sp.sympify(st['D5'], locals=loc)
L1 = conv([f for f, m in sp.factor_list(D5)[1] if len(f.free_symbols) > 1][0])
H = conv(sp.sympify(d['H'].replace('^', '**'), locals=loc)*4)
print('L1 =', L1)
print('H*4 =', H, flush=True)
# 1. eliminate W
F = {k: f.resultant(L1, 'W') for k, f in E.items()}
for k, f in F.items():
    print('after W:', k, len(f), dict(zip(names, map(int, f.degrees()))), '%.0f s' % (time.time() - t0), flush=True)
# 2. eliminate R with M3
M3 = F.pop('M3')
G = {}
for k, f in F.items():
    r = f.resultant(M3, 'R')
    G[k], removed, shape = prim(r)
    print('after R:', k, len(G[k]), dict(zip(names, map(int, G[k].degrees()))), 'factors', shape, 'removed', removed, '%.0f s' % (time.time() - t0), flush=True)
import pickle
json.dump({k: str(f) for k, f in G.items()} | {'M3': str(M3), 'L1': str(L1), 'H4': str(H)}, open(sys.argv[1].replace('.json', '_biv1.json'), 'w'))
