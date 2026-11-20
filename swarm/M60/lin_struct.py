"""M60: structure of the polynomials in which a chosen unknown v occurs linearly: f = c*v + r.
Prints the factorisation shape of each c, the gcd of all c, and which pairs (f_a, f_b) are proportional or have
proportional c (then c_b f_a - c_a f_b is v-free of lower degree).  usage: lin_struct.py CORE.pkl v"""
import sys, pickle
from flint import nmod_mpoly_ctx
D = pickle.load(open(sys.argv[1], 'rb')); v = sys.argv[2]
names, p = D['names'], D['p']
C = nmod_mpoly_ctx.get(names, p, 'degrevlex')
F = [C.from_dict(d) for d in D['polys']]
iv = names.index(v)
lin = [k for k, f in enumerate(F) if f.degrees()[iv] == 1]
cs = {}
for k in lin:
    c = F[k].derivative(iv)
    cs[k] = c
    fac = c.factor()
    print('poly %d: c has %d terms tdeg %d; factors %s' % (k, len(c), c.total_degree(),
          [(len(q), q.total_degree(), e) for q, e in fac[1]]))
g = None
for k in lin:
    g = cs[k] if g is None else g.gcd(cs[k])
print('gcd of all c: %d terms, tdeg %d: %s' % (len(g), g.total_degree(), str(g)[:200]))
# proportional polynomials (same up to a factor in the parameters?)
for a in range(len(F)):
    for b in range(a + 1, len(F)):
        if len(F[a]) == len(F[b]) and F[a].degrees() == F[b].degrees():
            q, r = divmod(F[a] * int(F[b].coeffs()[0]), F[b])
            print('same shape %d,%d: F%d*lc - q*F%d remainder %s; q = %s' % (a, b, a, b, 'zero' if r.is_zero() else '%d terms' % len(r), str(q)[:60]))
