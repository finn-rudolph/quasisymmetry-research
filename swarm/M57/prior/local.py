import numpy as np, itertools
from flint import nmod_poly
def load_stripped(fn):
    Z = np.load(fn); P = int(Z['P']); D = Z['D']
    nz = np.argwhere(D != 0); vh, vg = nz[:, 0].min(), nz[:, 1].min()
    D = D[vh:, vg:]; nz = np.argwhere(D != 0)
    return P, D[:nz[:, 0].max() + 1, :nz[:, 1].max() + 1]
Ds = {o: load_stripped('D_%s.npz' % o) for o in ['degasc', 'nat', 'degasc_rev']}
info = {}
for o, (P, D) in Ds.items():
    nz = np.argwhere(D != 0); m = int((nz[:, 0] + nz[:, 1]).min())
    cone = [int(D[a, m - a]) if 0 <= m - a < D.shape[1] and a < D.shape[0] else 0 for a in range(m + 1)]  # binary form in (h, g): coeff of h^a g^(m-a)
    gline = nmod_poly([int(x) for x in D[:, 0]], P)       # D'(h, 0)
    hline = nmod_poly([int(x) for x in D[0, :]], P)       # D'(0, g)
    info[o] = (P, m, nmod_poly(cone, P), gline, hline)
    print(o, 'order at origin', m, '| D\'(h,0): degree', gline.degree(), 'ord_h', next(i for i, c in enumerate(gline.coeffs()) if int(c)),
          '| D\'(0,g): degree', hline.degree(), 'ord_g', next(i for i, c in enumerate(hline.coeffs()) if int(c)))
for a, b in itertools.combinations(info, 2):
    P = info[a][0]
    print(a, b, 'tangent cones: resultant != 0:', int(info[a][2].resultant(info[b][2])) != 0,
          '| common roots on g=0 (gcd of D\'(h,0)) factor degrees:', [(f.degree(), e) for f, e in info[a][3].gcd(info[b][3]).factor()[1]],
          '| on h=0:', [(f.degree(), e) for f, e in info[a][4].gcd(info[b][4]).factor()[1]])
