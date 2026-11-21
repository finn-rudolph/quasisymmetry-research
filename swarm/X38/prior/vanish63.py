# Last updated 2026-11-21 08:51 by the brief writer of X38 (Claude Opus 5.5)
"""Which CORE10 polynomials vanish identically on g0 = 2h0 and on 4h0 + g0 = 0 (the two non-guard factors shared by the
certificate denominators of two column orders on the in-plane line), and the parameter content of each polynomial."""
import sys
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import fmpz_mpoly_ctx
core = m46lib.load_core('stage10')
ctx = fmpz_mpoly_ctx.get(['s1v','s2v','nr2','nr3','ni2','h0','g0','s0'], 'degrevlex')
G = ctx.gens()
h0, g0, s0 = G[5], G[6], G[7]
def topoly(q):
    d = {}
    for e, cp in q.items():
        for a, c in cp.items():
            d[tuple(e) + tuple(a)] = c
    return ctx.from_dict(d)
F = [topoly(q) for q in core]
for name, sub in (('g0=2h0', 2*h0), ('g0=-4h0', -4*h0)):
    z = [k for k, f in enumerate(F) if f.compose(*G[:6], sub, G[7]).is_zero()]
    print(name, 'polys vanishing identically:', z)
# content in the parameters of each poly w.r.t. x: gcd of its x-coefficients
for k, q in enumerate(core):
    cs = [ctx.from_dict({(0,0,0,0,0) + tuple(a): c for a, c in cp.items()}) for cp in q.values()]
    g = cs[0]
    for c in cs[1:]:
        g = g.gcd(c)
        if g.total_degree() == 0: break
    if g.total_degree() > 0:
        print('core[%d] parameter content: %s' % (k, g))
