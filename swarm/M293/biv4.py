"""M293. Fourth stage. Necessary conditions in (P, g) for a common solution of E4, Phi, E5, E6 (unknowns y, A):
   F5 = Res_y(E5, E4), F6 = Res_y(E6, E4);  prem_A(F5, Phi) = a5 A + b5, prem_A(F6, Phi) = a6 A + b6;
   T = a5 b6 - a6 b5,  U5 = Res_A(a5 A + b5, Phi),  U6 likewise   (all vanish at a common solution).
Then r1 = Res_P(T', U5'), r2 = Res_P(T', U6'), r3 = Res_P(U5', U6'); candidates g: roots of gcd(r1, r2, r3).
Primes denote removal of factors that are guards or pure in g; they are printed (exceptional loci)."""
import json, sys, time
from flint import fmpq_mpoly_ctx, fmpq, fmpq_mpoly, Ordering, fmpq_poly
names = ['R', 'W', 'y', 'A', 'P', 'g']
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
R, W, y, A, P, g = ctx.gens()
base = sys.argv[1]
d = json.load(open(base))
E = {k: fmpq_mpoly(v, ctx) for k, v in d.items()}
Phi = fmpq_mpoly(json.load(open(base.replace('biv1', 'biv3')))['Phi'], ctx)
t0 = time.time()
def deg(f): return {k: v for k, v in zip(names, map(int, f.degrees())) if v}
def coeffs(f, v):
    i = names.index(v)
    out = {}
    for m, c in f.to_dict().items():
        e = int(m[i]); mm = tuple(0 if j == i else x for j, x in enumerate(m))
        out.setdefault(e, {})[mm] = c
    n = max(out) if out else 0
    return [ctx.from_dict(out.get(e, {})) for e in range(n + 1)]
def prem(F, G, v):
    f, gq = coeffs(F, v), coeffs(G, v)
    dg = len(gq) - 1
    lc = gq[-1]
    f = list(f)
    while len(f) - 1 >= dg and any(f):
        if not f[-1]:
            f.pop(); continue
        top = f[-1]; k = len(f) - 1 - dg
        f = [c*lc for c in f]
        for j in range(dg + 1):
            f[k + j] -= top*gq[j]
        assert not f[-1]
        f.pop()
    while len(f) < dg:
        f.append(ctx.constant(0))
    return f
GUARD = {}
def strip(f, tag):
    c, facs = f.factor()
    main = ctx.constant(1)
    shape = []
    for q, m in facs:
        dq = deg(q)
        if set(dq) <= {'g'} or len(q) <= 20:
            GUARD.setdefault(str(q), []).append((tag, int(m)))
            shape.append((str(q), int(m)))
        else:
            main *= q**int(m)
            shape.append(('<%d terms %s>' % (len(q), dq), int(m)))
    print(tag, ':', shape, '%.0f s' % (time.time() - t0), flush=True)
    return main
E4, E5, E6 = E['M4'], E['M5'], E['M6']
F5 = E5.resultant(E4, 'y'); F6 = E6.resultant(E4, 'y')
b5, a5 = prem(F5, Phi, 'A'); b6, a6 = prem(F6, Phi, 'A')
print('prem degrees', deg(a5), deg(b5), deg(a6), deg(b6), flush=True)
T = strip(a5*b6 - a6*b5, 'T')
p0, p1, p2 = coeffs(Phi, 'A')
U5 = strip(p2*b5*b5 - p1*b5*a5 + p0*a5*a5, 'U5')
U6 = strip(p2*b6*b6 - p1*b6*a6 + p0*a6*a6, 'U6')
print('T', len(T), deg(T), '| U5', len(U5), deg(U5), '| U6', len(U6), deg(U6), flush=True)
json.dump({'T': str(T), 'U5': str(U5), 'U6': str(U6), 'guards': GUARD, 'lcPhi': str(p2)}, open(base.replace('biv1', 'biv4'), 'w'))
print('lc_A(Phi):', deg(p2), [(str(q) if len(q) < 30 else '<%d terms>' % len(q), int(m)) for q, m in p2.factor()[1]])
H = E['H4']
for nm, f in (('T', T), ('U5', U5), ('U6', U6)):
    q, r = divmod(f, H)
    print('H divides', nm, ':', not r)
