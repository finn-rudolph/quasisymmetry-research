"""M46: look at the reduced equations at O* (chart nr2 = 1, free variables sigma, a = y2 = S2, b = y4 = I2 - 32/g0;
pivot rows 0, 2, pivot variables y1, y3), mod P: degree-by-degree echelon form of the span of the psi_k (to read off
the structure of the ideal).  usage: ostar_look.py [h,g,s] [T=6]"""
import sys
from fractions import Fraction
from flint import nmod_mat
from reduce3 import reduced, P_DEF
from dualmult import monos

p = tuple(Fraction(v) for v in (sys.argv[1] if len(sys.argv) > 1 else '1,-2,3/2').split(','))
T = int(sys.argv[2]) if len(sys.argv) > 2 else 6
P = P_DEF
z = [-32 / p[1], Fraction(0), Fraction(0), 32 / p[1]]
psi, names, subs = reduced('nr2', z, p, list(range(19)), [0, 2], [1, 3], T, P)
psi = [f for f in psi if f]
print('p', [str(v) for v in p], 'free', names, 'n psi', len(psi))


def rr(v):
    """small rational reconstruction of a residue mod P (for display)"""
    for den in range(1, 2000):
        num = v * den % P
        if num > P // 2:
            num -= P
        if abs(num) < 200000:
            return '%d/%d' % (num, den) if den > 1 else '%d' % num
    return '?%d' % v


def show(f, maxdeg):
    ts = []
    for k in sorted(f, key=lambda k: (sum(k), k)):
        if sum(k) <= maxdeg:
            mono = '*'.join('%s^%d' % (n, e) if e > 1 else n for n, e in zip(('sg', 'a', 'b'), k) if e)
            ts.append('%s*%s' % (rr(f[k]), mono))
    return ' + '.join(ts)


# echelon form of the psi_k w.r.t. a local (degree) ordering of monomials: columns sorted by (degree, monomial)
cols = sorted(monos(3, T), key=lambda k: (sum(k), tuple(-x for x in k)))
cidx = {m: i for i, m in enumerate(cols)}
M = nmod_mat(len(psi), len(cols), P)
for i, f in enumerate(psi):
    for k, v in f.items():
        M[i, cidx[k]] = v
R, rk = M.rref()
print('rank of the span of the psi_k (truncated at degree %d): %d' % (T, rk))
for i in range(rk):
    f = {cols[j]: int(R[i, j]) for j in range(len(cols)) if int(R[i, j])}
    lead = min(f, key=lambda k: (sum(k), tuple(-x for x in k)))
    print('lead', lead, ':', show(f, sum(lead) + 1)[:400])
