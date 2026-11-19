"""M42: exact (symbolic in h0,g0,s0) components of the B-face system of the stage-9 core:
restrict the 5 symbolic B-faces to {s1 = -ni2, nr3 = 0} and to {nr2 = 0, nr3 = 0}, take gcds over Q[h0,g0,s0,...]."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from flint import fmpq_mpoly_ctx, Ordering, fmpq
names = PARS + X
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
G = dict(zip(names, ctx.gens()))
B = (2, 4, 1, 3, 2)
def bface_flint(q):
    fq, m = face(q, B)
    d = {}
    for e, cp in fq.items():
        for a, c in cp.items():
            d[tuple(list(a) + list(e))] = fmpq(c.numerator, c.denominator)
    return ctx.from_dict(d), m
faces = [bface_flint(q) for q in load_sym()]
print('B-degrees', [m for f, m in faces], 'terms', [len(f) for f, m in faces])
def restrict(subs):
    imgs = list(ctx.gens())
    for v, ex in subs.items():
        imgs[names.index(v)] = ex
    return [f.compose(*imgs) for f, m in faces]
for label, subs in [('nr2=0,nr3=0,s1=-ni2', {'nr2': ctx.from_dict({}), 'nr3': ctx.from_dict({}), 's1v': -G['ni2']}),
                    ('nr3=0,s1=-ni2', {'nr3': ctx.from_dict({}), 's1v': -G['ni2']}),
                    ('nr3=0', {'nr3': ctx.from_dict({})})]:
    rs = restrict(subs)
    zero = [r.is_zero() for r in rs]
    print(label, ': identically zero:', zero)
    nz = [r for r in rs if not r.is_zero()]
    if nz:
        g = nz[0]
        for r in nz[1:]:
            g = g.gcd(r)
        print('   gcd:', g if len(g) < 400 else ('%d terms' % len(g)))
        if not g.is_constant():
            for fac, ex in g.factor()[1]:
                print('   factor^%d:' % ex, fac if len(fac) < 300 else ('%d terms' % len(fac)))
