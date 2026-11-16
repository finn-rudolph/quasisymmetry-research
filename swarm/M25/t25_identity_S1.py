"""Structural identity on the zero-strain branch:  S1|_{s=0} = 2 k^2 (8kh + g) U_im + beta U_re  (exact over Q).
U := -i a'' + 2 i lam a' + (lam^2 - lam')(1 - i a),  lam = k + i h, with a', a'' from (E0) at s = 0:
     2 k a' = -2k'a - 4kh + 4(k^2+h^2)a + (1+a^2)g."""
import pickle
from flint import fmpq_mpoly_ctx, Ordering, fmpq
names = ['k0', 'k1', 'k2', 'h0', 'h1', 'g0', 'g1', 'a0']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
k0, k1, k2, h0, h1, g0, g1, a0 = ctx.gens()
N = -2*k1*a0 - 4*k0*h0 + 4*(k0**2 + h0**2)*a0 + (1 + a0**2)*g0          # a' = N/(2 k0)
# D N with a0' = N/(2k0):  DN = dN/dk0 k1 + dN/dk1 k2 + dN/dh0 h1 + dN/dg0 g1 + dN/da0 N/(2k0)
DN2k = 2*k0*(N.derivative(0)*k1 + N.derivative(1)*k2 + N.derivative(3)*h1 + N.derivative(5)*g1) + N.derivative(7)*N   # = 2 k0 DN
# a'' = (DN k0 - N k1)/(2 k0^2) = (DN2k - 2 N k1)/(4 k0^2)
A2 = DN2k - 2*N*k1            # a'' = A2/(4 k0^2)
# U_re = -2 h a' + (k^2 - h^2 - k') + (2kh - h') a ;  U_im = -a'' + 2 k a' + (2kh - h') - (k^2 - h^2 - k') a
Ure_num = -2*h0*N + 2*k0*((k0**2 - h0**2 - k1) + (2*k0*h0 - h1)*a0)                      # = 2 k0 U_re
Uim_num = -A2 + 4*k0**2*N + 4*k0**2*((2*k0*h0 - h1) - (k0**2 - h0**2 - k1)*a0)            # = 4 k0^2 U_im
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
src = e['names']
S1 = ctx.from_dict({})
for m, c in e['S1'].items():
    mm = dict(zip(src, m))
    if mm['s0']:
        continue
    key = tuple(mm[n] for n in names)
    assert all(mm[n] == 0 for n in src if n not in names and n != 's0')
    S1 = S1 + ctx.from_dict({key: c})
print('S1|s=0 terms', len(S1), ' 2k U_re terms', len(Ure_num), ' 4k^2 U_im terms', len(Uim_num))
# S1 = 2k^2(8kh+g) U_im + beta U_re  <=>  2 S1 = (8kh+g) (4k^2 U_im) + beta' (2k U_re)... solve: R := 2 S1 - (8 k0 h0 + g0) Uim_num
Rm = 2*S1 - (8*k0*h0 + g0)*Uim_num
print('remainder terms', len(Rm), 'involves k2, g1:', Rm.degrees()[2], Rm.degrees()[6])
q, r = divmod(Rm, Ure_num)
print('remainder divisible by (2k U_re):', r.is_zero())
print('quotient beta'' =', q.factor())
print('IDENTITY:  2 S1|s=0 = (8kh+g) * (4k^2 U_im) + [quotient] * (2k U_re):', (8*k0*h0 + g0)*Uim_num + q*Ure_num == 2*S1)
print('2k U_re =', Ure_num)
print('4k^2 U_im =', Uim_num)
