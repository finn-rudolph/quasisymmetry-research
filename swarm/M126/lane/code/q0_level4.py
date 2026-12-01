"""Level-4 residuals on the quadrupole-free locus Q = 0 (with the level-3 constants omF=4, omG=0, hFF=5hF forced
for non-helical K).  Prints the reduced polynomials."""
import dalg, level4
from level4 import compute, P, cj, K, Kb, g, gb, hF
from fractions import Fraction as Fr
d = compute(3, verbose=False)
sub = {f'Q{j}': P() for j in range(6)}
sub.update({f'Qb{j}': P() for j in range(6)})
sub.update({'omF': P.const(4), 'omG': P.const(0), 'hFF': 5 * hF})
for nm in ('w11', 'e03', 'e12'):
    p = d[nm].subs(sub)
    print(nm, '(%d terms):' % p.nterms(), p, '\n')
print('O at Q=0:', d['O'].subs(sub))
print('c at Q=0:', d['c'].subs(sub))
