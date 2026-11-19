import sys, numpy as np
from math import isqrt
from flint import nmod_poly
exec(open('gcdr.py').read().split('Rs = {}')[0])
def load_stripped(fn):
    Z = np.load(fn); P = int(Z['P']); D = Z['D']
    nz = np.argwhere(D != 0); vh, vg = nz[:, 0].min(), nz[:, 1].min()
    return P, D[vh:, vg:]
Ds = {f: load_stripped('D_%s.npz' % f) for f in ['degasc', 'nat', 'rev', 'degasc_rev']}
Z = np.load('R12.npz'); P = int(Z['P'])
R12 = nmod_poly([int(c) for c in Z['R']], P); Z = np.load('R13.npz'); R13 = nmod_poly([int(c) for c in Z['R']], P)
g = R12.gcd(R13)
for f, e in g.factor()[1]:
    if f.degree() == 1:
        c = [int(x) for x in f.coeffs()]; alpha = (-c[0] * pow(c[1], -1, P)) % P
        if alpha == 0: continue
        print('h =', alpha, rr(alpha, P), 'mult', e)
        gg = None
        for k, (P_, D) in Ds.items():
            u = nmod_poly([int(sum(int(D[i, j]) * pow(alpha, i, P) for i in range(D.shape[0])) % P) for j in range(D.shape[1])], P)
            gg = u if gg is None else gg.gcd(u)
        for q, m in gg.factor()[1]:
            cc = [int(x) for x in q.coeffs()]
            if q.degree() == 1:
                beta = (-cc[0] * pow(cc[1], -1, P)) % P
                print('    common g =', beta, rr(beta, P), 'mult', m, ' g/h =', rr(beta * pow(alpha, -1, P), P), ' g/h^2 =', rr(beta * pow(alpha, -2, P), P))
            else:
                print('    common factor in g of degree', q.degree(), 'mult', m)
