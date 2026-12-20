"""M293. Third stage: eliminate y (with E4, linear in y) and A (with Phi, quadratic in A): polynomials in (P, g)."""
import json, sys, time
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mpoly, Ordering
names = ['R', 'W', 'y', 'A', 'P', 'g']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
R, W, y, A, P, g = ctx.gens()
base = sys.argv[1]
d = json.load(open(base))
E = {k: fmpq_mpoly(v, ctx) for k, v in d.items()}
d2 = json.load(open(base.replace('biv1', 'biv2')))
D = fmpq_mpoly(d2['D'], ctx)
t0 = time.time()
def deg(f): return dict(zip(names, map(int, f.degrees())))
def split(f, tag):
    """factor; return the product of the factors that involve more than g, and print the shape."""
    c, facs = f.factor()
    main = ctx.constant(1)
    shape = []
    for q, m in facs:
        dg = q.degrees()
        only_g = all(int(x) == 0 for x in dg[:5])
        shape.append((str(q) if len(q) <= 14 else '<%d terms %s>' % (len(q), {k: v for k, v in deg(q).items() if v}), int(m)))
        if not only_g:
            main *= q**int(m)
    print(tag, 'factors:', shape, '%.0f s' % (time.time() - t0), flush=True)
    return main, facs
Dm, facs = split(D, 'D = ab*E4 - a4*EB')
Phi = max((q for q, m in facs), key=len)
print('Phi:', len(Phi), deg(Phi), flush=True)
E4, E5, E6 = E['M4'], E['M5'], E['M6']
out = {'Phi': str(Phi)}
S = {}
for k, f in (('5', E5), ('6', E6)):
    F = f.resultant(E4, 'y')
    print('Res_y(E%s, E4):' % k, len(F), deg(F), '%.0f s' % (time.time() - t0), flush=True)
    Sk = F.resultant(Phi, 'A')
    print('Res_A(., Phi):', len(Sk), deg(Sk), '%.0f s' % (time.time() - t0), flush=True)
    S[k] = Sk
    out['S' + k] = str(Sk)
    json.dump(out, open(base.replace('biv1', 'biv3'), 'w'))
Gc = S['5'].gcd(S['6'])
print('gcd(S5, S6):', len(Gc), deg(Gc), '%.0f s' % (time.time() - t0), flush=True)
split(Gc, 'gcd')
out['gcd'] = str(Gc)
json.dump(out, open(base.replace('biv1', 'biv3'), 'w'))
print('H4 =', E['H4'])
