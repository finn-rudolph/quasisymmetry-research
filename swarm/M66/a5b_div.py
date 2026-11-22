# Last updated 2026-11-22 03:05 by M66 (Claude Fable 5.2)
"""M66 a5b: the r^2-part B(c) = Re(beta' c) of R(c) (stage 10): is beta' divisible by -i sigma eta, and what is the
quotient in terms of sigma, eta and their conjugates?  Also: gcd structure of alpha (the 3-jet-dependent part)."""
import pickle
from fractions import Fraction as Fr
from m66lib import *

st = pickle.load(open('swarm/M66/runs/a3_xres_L10.pkl', 'rb'))
R = {nm: ctx.from_dict({e: fmpq(Fr(c).numerator, Fr(c).denominator) for e, c in st[nm].items()}) for nm in ('1', 'i')}
P, h, u11, u12, u21 = [GEN[v] for v in J2]
half = cst(Fr(1, 2))
s2 = half * (u12 + u21)
sig = (u11, s2)
eta = (-P, h)
B = {}
for nm in ('1', 'i'):
    c = bysp(R[nm])
    B[nm] = half * (c.get((2, 0, 0), ZERO) + c.get((0, 2, 0), ZERO))
bp = (B['1'], -B['i'])                       # beta' = B(1) - i B(i)
se = cmul(sig, eta)
mis = cmul((ZERO, -ONE), se)                 # -i sigma eta
conj = lambda a: (a[0], -a[1])
num = cmul(bp, conj(mis))                    # beta' * conj(-i sigma eta)
den = mis[0] * mis[0] + mis[1] * mis[1]      # |sigma eta|^2
for part, p in zip(('Re', 'Im'), num):
    q, r = divmod(p, den)
    print('%s(beta\' conj(-i sigma eta)) divisible by |sigma eta|^2: %s; quotient: %s' % (part, r.is_zero(), q))
# try division by |eta|^2 and |sigma|^2 separately
ne = eta[0] * eta[0] + eta[1] * eta[1]
ns = sig[0] * sig[0] + sig[1] * sig[1]
for lab, d_ in (('|eta|^2', ne), ('|sigma|^2', ns)):
    for part, p in zip(('Re', 'Im'), num):
        q, r = divmod(p, d_)
        print('   %s part divisible by %s: %s' % (part, lab, r.is_zero()))
# monomial fit: beta' as a combination of sigma^a conj(sigma)^b eta^c conj(eta)^d with a+b+c+d = 4
import itertools
from flint import fmpq_mat
basis = []
for a, b, c, d in itertools.product(range(5), repeat=4):
    if a + b + c + d != 4:
        continue
    v = (ONE, ZERO)
    for k, w in ((a, sig), (b, conj(sig)), (c, eta), (d, conj(eta))):
        for _ in range(k):
            v = cmul(v, w)
    basis.append(((a, b, c, d), v))
# unknown complex coefficients x_j = xr + i xi: sum_j x_j m_j = beta'  -> real linear system over monomials in P,h,u11,s2
mons_ = {}
rows = []
def coeffs(p):
    return {e: c for e, c in p.to_dict().items()}
cols = []
for (lab, v) in basis:
    cols.append((lab, 'r', (v[0], v[1])))
    cols.append((lab, 'i', (-v[1], v[0])))
keys = {}
for lab, t_, (re_, im_) in cols:
    for part, p in (('R', re_), ('I', im_)):
        for e in p.to_dict():
            keys.setdefault((part, e), len(keys))
for part, p in (('R', bp[0]), ('I', bp[1])):
    for e in p.to_dict():
        keys.setdefault((part, e), len(keys))
M = fmpq_mat(len(keys), len(cols) + 1)
for j, (lab, t_, (re_, im_)) in enumerate(cols):
    for part, p in (('R', re_), ('I', im_)):
        for e, c in p.to_dict().items():
            M[keys[(part, e)], j] = c
for part, p in (('R', bp[0]), ('I', bp[1])):
    for e, c in p.to_dict().items():
        M[keys[(part, e)], len(cols)] = c
Rr, rk = M.rref()
print('monomial fit: %d unknowns, rank of [A|b] %d, rank of A %d' % (len(cols), rk, fmpq_mat(len(keys), len(cols), [M[i, j] for i in range(len(keys)) for j in range(len(cols))]).rank()))
sol = {}
for i in range(rk):
    j = next(j for j in range(len(cols) + 1) if Rr[i, j] != 0)
    if j == len(cols):
        print('INCONSISTENT'); break
    if Rr[i, len(cols)] != 0:
        sol[cols[j][:2]] = Rr[i, len(cols)]
print('beta\' = sum of (a,b,c,d) [sigma^a conj(sigma)^b eta^c conj(eta)^d] with coefficients (pivot solution):')
for k, v in sol.items():
    print('   ', k, v)
