"""M51: structure of CORE10 (19 polys in s1v,s2v,nr2,nr3,ni2 over Z[h0,g0,s0]).
Prints per polynomial: terms, total degree, degree in each variable; near-duplicate pairs (same x-support or same
leading data) and the size of their constant-multiple differences."""
import sys, time
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import fmpz_mpoly_ctx

t0 = time.time()
core = m46lib.load_core('stage10')
names = m46lib.X + m46lib.PARS
ctx = fmpz_mpoly_ctx.get(names, 'degrevlex')
F = [ctx.from_dict({tuple(e) + tuple(a): c for e, v in f.items() for a, c in v.items()}) for f in core]
print('loaded', len(F), round(time.time() - t0, 1), 's')
print('vars', names)
for i, f in enumerate(F):
    print('%2d terms %6d tdeg %2d degs %s' % (i, len(f), f.total_degree(), list(f.degrees())))
# degree in parameters only / in unknowns only
for i, f in enumerate(F):
    md = f.monoms()
    dx = max(sum(m[:5]) for m in md)
    dp = max(sum(m[5:]) for m in md)
    print('%2d x-deg %2d p-deg %2d' % (i, dx, dp))
# pairwise: same monomial support?
sup = [set(f.monoms()) for f in F]
for i in range(19):
    for j in range(i + 1, 19):
        inter = len(sup[i] & sup[j])
        if inter > 0.5 * min(len(sup[i]), len(sup[j])):
            a, b = F[i], F[j]
            d = a * b.leading_coefficient() - b * a.leading_coefficient()
            print('pair %2d %2d common %6d of %6d %6d; diff(lc) terms %6d tdeg %s' % (
                i, j, inter, len(a), len(b), len(d), d.total_degree() if len(d) else '-'))
