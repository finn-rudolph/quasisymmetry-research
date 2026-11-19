"""M48: blow-up of a core along its g1 = 0 family (X37 / K43 type chart: scale by the guarded coordinate).

Last updated 2026-11-19 04:55 by M48 (Claude Fable 5.2)

Fact (exact mod p on slices, `solve.py --guard ""`): without the guard g1 != 0 the core has the solutions
    g1 = 0,  k3v3 = 0,  k4v4 = h^3 s,  k3v1 free,
and on a slice the ideal is (g1, k4v4 - h^3 s)^2 + two linear forms (so g1^2 is in it).  New unknowns w, v:
    k3v3 = g1 * w,      k4v4 = h^3 s + g1 * v          (a bijection where g1 != 0),
every equation is then divided by its content in the parameters h, s, g1 (monomials; units on the guarded set).
The new system is equivalent to the core on h s g1 != 0.  The variables keep their names: k3v3 now means w, k4v4
means v.  Writes cache/<tag>__bl.out (same format, 'blow' recorded) and prints the degrees.

usage: swarm/sw run M48 swarm/M48/blow.py <core tag> [s value if s is not a variable of the core]
"""
import json, pickle, sys
from fractions import Fraction
sys.path.insert(0, 'swarm/M48')
from flint import nmod_mpoly_ctx
import j48
tag = sys.argv[1]
D = pickle.load(open('swarm/M48/cache/%s.out' % tag, 'rb'))
p, order, pars = D['p'], list(D['order']), list(D['pars'])
C = nmod_mpoly_ctx.get(order, p, ordering='degrevlex')
F = [C.from_dict(d) for d in D['polys']]
g = dict(zip(order, C.gens()))
def val(name):
    if name in g:
        return g[name]
    x = Fraction(sys.argv[2 + ['s', 'h'].index(name)] if name == 's' else sys.argv[3])
    return C.constant(x.numerator * pow(x.denominator, -1, p) % p)
hh, ss = val('h') if 'h' in g else None, val('s')
if hh is None:
    hh = C.constant(Fraction(sys.argv[3]).numerator * pow(Fraction(sys.argv[3]).denominator, -1, p) % p)
sub = [g[n] for n in order]
sub[order.index('k3v3')] = g['g1'] * g['k3v3']
sub[order.index('k4v4')] = hh ** 3 * ss + g['g1'] * g['k4v4']
pset = {order.index(n) for n in pars}
out = []
cont = []
for f in F:
    f2 = f.compose(*sub)
    f3, pe = j48.strip_par_content(f2, C, pset)
    cont.append({order[j]: int(v) for j, v in enumerate(pe) if v} if pe else {})
    if f3:
        out.append(f3)
out = j48.dedupe(out)
pickle.dump(dict(order=order, pars=pars, polys=j48.to_dicts(out, order, order), p=p, blow='k3v3 = g1*w, k4v4 = h^3 s + g1*v',
                 source=tag), open('swarm/M48/cache/%s__bl.out' % tag, 'wb'))
print('BLOW', json.dumps(dict(tag=tag + '__bl', n=len(out), degrees=[int(f.total_degree()) for f in out],
                              terms=[len(f) for f in out], g1_content=[c.get('g1', 0) for c in cont],
                              consts=[str(f) for f in out if f.is_constant()])))
for f in sorted(out, key=len)[:6]:
    print('  ', len(f), 'terms, degs', dict(zip(order, [int(x) for x in f.degrees()])), ':', str(f)[:260])
