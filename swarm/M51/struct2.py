"""M51: factor the s2v-coefficients of the core polynomials linear in s2v; degree statistics in the sign-symmetry
charts (divide by h0, g0 or s0)."""
import sys
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import fmpz_mpoly_ctx

core = m46lib.load_core('stage10')
names = m46lib.X + m46lib.PARS
ctx = fmpz_mpoly_ctx.get(names, 'degrevlex')
F = [ctx.from_dict({tuple(e) + tuple(a): c for e, v in f.items() for a, c in v.items()}) for f in core]
for i, f in enumerate(F):
    if f.degrees()[1] != 1:
        continue
    cf = f.derivative(1)
    c, fac = cf.factor()
    print(i, 'terms', len(f), 's2v-coef terms', len(cf), 'content', c,
          'factors', [(str(q) if len(q) < 4 else '%d terms deg %s' % (len(q), list(q.degrees())), e) for q, e in fac])
# sign parity: odd = s1v, s2v, ni2, h0, g0, s0
odd = [1, 1, 0, 0, 1, 1, 1, 1]
for i, f in enumerate(F):
    par = {sum(m[j] * odd[j] for j in range(8)) % 2 for m in f.monoms()}
    print(i, 'parity', par)
# chart "divide by v" (v = h0, g0 or s0): monomial -> v^(odd degree) * rest; u = v^2; new total degree
for vi, vname in ((5, 'h0'), (6, 'g0'), (7, 's0')):
    out = []
    for f in F:
        ks = []
        for m in f.monoms():
            k = sum(m[j] * odd[j] for j in range(8))   # power of v after substitution
            ks.append(k)
        kmin = min(ks)
        tds = []
        for m, k in zip(f.monoms(), ks):
            rest = sum(m[j] for j in range(8) if j != vi)   # degree in the other (scaled) variables
            tds.append(rest + (k - kmin) // 2)
        out.append(max(tds))
    print('chart', vname, 'new total degrees', out)
print('original total degrees', [int(f.total_degree()) for f in F])
