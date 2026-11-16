"""R1 with the strain s as a variable:  4 k s = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - (1 + a^2) g."""
import sys, time
from flint import fmpq_mpoly_ctx, fmpq, Ordering
from tower import *
from realvars import *
R, S, gens = generators(5)
G = {g['name']: g['f'] for g in gens}
E1 = G['D^0_1'] + (R.L0 + R.M0) * G['T^0_1']
RR = RealRing(R, 3)
img = RR.images()
re, im = RR.reim(RR.convert(E1, img))
c, fs = im.factor()
R1 = [q for q, e in fs if len(q) > 1][0]
print('R1 terms', len(R1))
# new ring: k0..k3, h0..h2, a0, g0..g1, s0, s1
names = ['k0', 'k1', 'k2', 'k3', 'h0', 'h1', 'h2', 'a0', 'g0', 'g1', 's0', 's1']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
v = dict(zip(names, ctx.gens()))
nxt = {'k0': 'k1', 'k1': 'k2', 'k2': 'k3', 'h0': 'h1', 'h1': 'h2', 'g0': 'g1', 's0': 's1'}
# a1 = N1/(2 k0), N1 = 4 k s - 2 k1 a - 4 k h + 4 (k^2+h^2) a + (1+a^2) g
k0, k1, h0, a0, g0, s0 = v['k0'], v['k1'], v['h0'], v['a0'], v['g0'], v['s0']
N1 = 4*k0*s0 - 2*k1*a0 - 4*k0*h0 + 4*(k0**2 + h0**2)*a0 + (1 + a0**2)*g0
# a2 = D(N1/(2k0)) = (D(N1) k0 - N1 k1)/(2 k0^2), with D(a0) = N1/(2k0): work with numerators over powers of k0
def Dnum(f):
    """D of a polynomial f(k,h,a0,g,s): returns numerator over (2 k0): D f = [2 k0 * (sum over non-a vars) + df/da0 * N1]/(2k0)"""
    out = 0
    for n, nn in nxt.items():
        i = names.index(n)
        out = out + f.derivative(i)*v[nn]
    return out*2*k0 + f.derivative(names.index('a0'))*N1
DN1 = Dnum(N1)                       # D(N1) = DN1/(2k0)
# a2 = (DN1/(2k0) * k0 - N1 k1)/(2 k0^2) = (DN1 - 2 N1 k1)/(4 k0^2)
A2num = DN1 - 2*N1*k1               # a2 = A2num/(4 k0^2)
# substitute into R1 (variables k0..k2,h0,h1,a0,a1,a2,g0,g1): R1 has degree <= ? in a1, a2
src = RR.names
dg = dict(zip(src, R1.degrees()))
print('degrees in R1:', {n: d for n, d in dg.items() if d})
# R1 = sum_{i,j} c_ij a1^i a2^j ; multiply by (4 k0^2)^(deg) appropriately: a1 = N1/(2k0) = 2 k0 N1/(4k0^2)
da1, da2 = dg['a1'], dg['a2']
tot = da1 + da2
# collect coefficients
ia1, ia2 = src.index('a1'), src.index('a2')
out = 0
for m, cf in R1.to_dict().items():
    e1, e2 = m[ia1], m[ia2]
    term = ctx.from_dict({tuple([0]*len(names)): cf})
    for i, n in enumerate(src):
        if m[i] and n not in ('a1', 'a2'):
            term = term * v[n]**m[i]
    term = term * (2*k0*N1)**e1 * A2num**e2 * (4*k0**2)**(tot - e1 - e2)
    out = out + term
c, fs = out.factor()
print('R1 * (4k^2)^%d in (k,h,a,g,s): const %s' % (tot, c))
for q, e in fs:
    s_ = str(q)
    print('  factor^%d (%d terms): %s' % (e, len(q), s_ if len(s_) < 2500 else s_[:2500] + '...'))
