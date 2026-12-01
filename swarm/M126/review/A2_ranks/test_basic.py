"""Basic checks: parsing, formal reality, sigma-invariance (Lemma 7.1(i)), values at p0, timing of one column."""
import time
import sys
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M126/review/A2_ranks')
from jetlib import *

t0 = time.time()
S = System()
for n in S.names:
    print(n, 'terms', len(S.polys[n]), 'max Q index', max_Q_index(S.polys[n]))
print('C3 formally real:', same_poly(S.polys['C3'], conj_poly(S.polys['C3'])))
print('w11 formally real:', same_poly(S.polys['w11'], conj_poly(S.polys['w11'])))
print('C3 o sigma = C3:', same_poly(sigma_poly(S.polys['C3']), S.polys['C3']))
print('w11 o sigma = w11:', same_poly(sigma_poly(S.polys['w11']), S.polys['w11']))
print('e03 o sigma = conj e03:', same_poly(sigma_poly(S.polys['e03']), S.polys['e03c']))
print('e12 o sigma = conj e12:', same_poly(sigma_poly(S.polys['e12']), S.polys['e12c']))
print('parse time', time.time() - t0)

consts0 = {'hFF': gq(-616, 125), 'omF': gq(3, 10), 'omG': gq(-1, 5), 'hFFF': gq(1424911, 21875),
           'lFF': gq(-11241, 700), 'lFG': gq(2, 5), 'lGG': gq(1, 2)}
m = 13
p0 = killing_point(G1, 1, gq(1, 10, 2, 10), consts0, m)
assert p0['g'] == gq(1, 5, 7, 5) and p0['hF'] == gq(-4, 5)
for j in range(4):
    print('Q', j, gstr(p0[f'Q{j}']))
t0 = time.time()
c0, c1 = S.column(p0, {'K': G1}, m, 1)
print('one column (T=1, m=13):', time.time() - t0, 's')
print('values F_13(p0) all zero:', all(giszero(x) for x in c0), ' #rows', len(c0))
t0 = time.time()
R, res = S.evaluate(p0, {'K': G1}, m, 2)
print('one T=2 evaluation (m=13):', time.time() - t0, 's')
# D^j phi(p0) for all j up to 13
print('all s-coefficients (t^0) of the six polynomials along the Killing curve vanish (s^0..s^13):',
      all(giszero(R.coef(res[n], j, 0)) for n in S.names for j in range(m + 1)))
