import numpy as np, itertools
from flint import nmod_poly
exec(open('local.py').read().split('Ds = ')[0])
Ds = {o: load_stripped('D_%s.npz' % o) for o in ['degasc', 'nat', 'degasc_rev']}
tops = {}
for o, (P, D) in Ds.items():
    nz = np.argwhere(D != 0); d = int((nz[:, 0] + nz[:, 1]).max())
    # top form as a polynomial in u = h/g:  sum_a D[a, d-a] u^a  (points at infinity [u:1:0]; [1:0:0] iff deg < d)
    tf = nmod_poly([int(D[a, d - a]) if d - a < D.shape[1] else 0 for a in range(d + 1)], P)
    tops[o] = tf
    print(o, 'total degree', d, 'top form degree in u', tf.degree(), 'factor degrees', sorted([(f.degree(), e) for f, e in tf.factor()[1]])[:12])
for a, b in itertools.combinations(tops, 2):
    g = tops[a].gcd(tops[b])
    print('common points at infinity', a, b, 'gcd degree', g.degree(), [(f.degree(), e) for f, e in g.factor()[1]])
g3 = tops['degasc'].gcd(tops['nat']).gcd(tops['degasc_rev'])
print('common to all three top forms: degree', g3.degree())
