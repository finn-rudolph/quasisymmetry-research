"""M60: specialise a symbolic core (parameters t,u,v = h0,g0,s0) to a line or plane: each of t,u,v is replaced by a
polynomial in new parameters a, b (e.g. "3", "a", "3+5*a").  Valid because every pivot of the symbolic core is a
parameter monomial (guards h0, g0, s0): the specialised core is the core of the specialised system wherever
h0 g0 s0 != 0 on the line or plane.  usage: spec60.py CORE.pkl OUT.pkl "texpr" "uexpr" "vexpr"
The output uses parameter names t (for a) and u (for b) so that ms60.py's guard logic applies (meta exprs = the
h0, g0, s0 expressions in a, b renamed to t, u)."""
import sys, pickle
import sympy
from flint import nmod_mpoly_ctx
D = pickle.load(open(sys.argv[1], 'rb')); out = sys.argv[2]; ex = sys.argv[3:6]
names, p = D['names'], D['p']
assert D['params'] == ['t', 'u', 'v']
unk = [n for n in names if n not in ('t', 'u', 'v')]
new = [q for q in ('a', 'b') if any(q in e for e in ex)]
ren = {'a': 't', 'b': 'u'}
N2 = unk + [ren[q] for q in new]
C1 = nmod_mpoly_ctx.get(names, p, 'degrevlex')
C2 = nmod_mpoly_ctx.get(N2, p, 'degrevlex')
g2 = dict(zip(N2, C2.gens()))
syms = {q: sympy.Symbol(q) for q in new}


def conv(e):
    P = sympy.Poly(sympy.sympify(e, locals=syms), *[syms[q] for q in new]) if new else None
    acc = C2.from_dict({})
    if P is None:
        c = sympy.Rational(sympy.sympify(e))
        return C2.constant(int(c.p) * pow(int(c.q), -1, p) % p)
    for mon, c in P.terms():
        c = sympy.Rational(c)
        term = C2.constant(int(c.p) * pow(int(c.q), -1, p) % p)
        for q, k in zip(new, mon):
            term = term * g2[ren[q]] ** k
        acc += term
    return acc


img = [conv(ex[('t', 'u', 'v').index(n)]) if n in ('t', 'u', 'v') else g2[n] for n in names]
polys = []
for d in D['polys']:
    f = C1.from_dict(d).compose(*img, ctx=C2)
    if not f.is_zero():
        polys.append({tuple(m): int(c) for m, c in zip(f.monoms(), f.coeffs())})
exprs = tuple(e.replace('a', 't').replace('b', 'u') for e in ex)
meta = dict(D['meta']); meta['exprs'] = exprs; meta['spec_of'] = sys.argv[1].split('/')[-1]
o = dict(D); o.update(names=N2, params=[ren[q] for q in new], polys=polys, guards=[], guard_str=[], meta=meta, stages=D.get('stages'))
pickle.dump(o, open(out, 'wb'))
print('specialised: %d polys in %s; tdeg %s' % (len(polys), N2, sorted({max(sum(m) for m in P) for P in polys})))
