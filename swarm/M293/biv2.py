"""M293. Second stage: from out/sym_real_6_biv1.json (equations in y, A, P, g) to polynomials in (P, g)."""
import json, sys, time
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mpoly, Ordering
names = ['R', 'W', 'y', 'A', 'P', 'g']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
R, W, y, A, P, g = ctx.gens()
d = json.load(open(sys.argv[1]))
E = {k: fmpq_mpoly(v, ctx) for k, v in d.items()}
H = E['H4']
t0 = time.time()
def deg(f): return dict(zip(names, map(int, f.degrees())))
def fshape(f):
    c, facs = f.factor()
    return [(str(q) if len(q) <= 12 else '<%d terms, deg %s>' % (len(q), deg(q)), int(m)) for q, m in facs]
def lc(f, v):
    i = names.index(v)
    e = int(f.degrees()[i])
    return ctx.from_dict({tuple(0 if j == i else x for j, x in enumerate(m)): c for m, c in f.to_dict().items() if m[i] == e})
E4, EB, E5, E6 = E['M4'], E['B6'], E['M5'], E['M6']
# is EB a multiple of E4 up to something simple?
a4, ab = lc(E4, 'y'), lc(EB, 'y')
D = ab*E4 - a4*EB
print('lc_y(E4):', fshape(a4)); print('lc_y(EB):', fshape(ab))
print('ab*E4 - a4*EB:', len(D), deg(D), fshape(D) if D else 0, '%.0f s' % (time.time() - t0), flush=True)
json.dump({'D': str(D), 'a4': str(a4), 'ab': str(ab)}, open(sys.argv[1].replace('biv1', 'biv2'), 'w'))
