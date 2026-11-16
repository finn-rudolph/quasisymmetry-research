"""Stage-5 compatibility conditions C_a, C_b from the stage-6 hidden conditions, in the variables (k, h, g; a, s)."""
import sys, time, pickle
from flint import fmpq_mpoly_ctx, Ordering, fmpq
from phase import *
t0 = time.time()
d = pickle.load(open('swarm/M25/runs/stage6_real.pkl', 'rb'))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
Q = {k: ctx.from_dict(v) for k, v in d['polys'].items()}
P = Phase(4, 4, 3)
v = P.v
# a1, then R1 -> S1, a2, a3
a1 = P.Fr(P.N1, 1, 0) * fmpq(1, 2)
# R1 in (k,h,a0,a1,a2,g): linear in a2; substitute a1 and a2 = D(a1) with unknown s1: do it by hand:
# D(a1) = [terms without s1] + (d a1/d s0) s1 ;  a1 = N1/(2k0): d a1/d s0 = 2
# R1 = c2 * a2 + c0  with c2 = dR1/da2
R1 = Q['R1_im']
i2 = names.index('a2')
c2 = R1.derivative(i2); c0 = R1 - c2*ctx.gens()[i2]
c2f = subst_a(P, names, c2, {'a1': a1}); c0f = subst_a(P, names, c0, {'a1': a1})
# a2 = 2 s1 + rest, where rest = D(a1) computed with S1 = 0
P.S1 = P.zero
rest = P.D(a1)
# 0 = c2 (2 s1 + rest) + c0  ->  s1 = -(c0 + c2 rest)/(2 c2)
numS = -(c0f + c2f*rest)
print('c2 =', c2f, c2f.num.factor()); print('numS', numS)
# s1 = numS/(2 c2): c2 should be a monomial in k0, g0
c, fs = c2f.num.factor()
print('c2 factor', c, fs)
# c2 = c * k0^i g0^j  => s1 = numS/(2c) * k0^-i g0^-j
ek = sum(e for q, e in fs if str(q) == 'k0'); eg = sum(e for q, e in fs if str(q) == 'g0')
assert all(str(q) in ('k0', 'g0') for q, e in fs)
s1 = Fr(P, numS.num, numS.ek + ek - c2f.ek, numS.eg + eg - c2f.eg) * (fmpq(1, 2) / c)
print('s1 =', s1)
# S1 := 2 k0^2 g0 s1 must be polynomial
S1 = s1 * (2 * v['k0']**2 * v['g0'])
print('S1 =', S1); assert S1.ek == 0 and S1.eg == 0
P.S1 = S1.num
print('S1 terms', len(P.S1)); print('S1 =', P.S1)
a2 = P.D(a1); a3 = P.D(a2)
print('a2', a2, 'a3', a3, time.time() - t0, flush=True)
out = {}
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    out[nm] = subst_a(P, names, Q[nm], {'a1': a1, 'a2': a2, 'a3': a3})
    dg = dict(zip(P.names, out[nm].num.degrees()))
    print(nm, out[nm], {n: dg[n] for n in ('k4', 'k3', 'h4', 'h3', 'g3', 'g2', 's0', 'a0')}, time.time() - t0, flush=True)
a0 = v['a0']
Ca = out['T11_re']*a0 + out['T11_im']
Cb = out['D11_re']*(a0**2 - 1) + out['D11_im']*(2*a0)
for nm, C in (('Ca', Ca), ('Cb', Cb)):
    dg = dict(zip(P.names, C.num.degrees()))
    print(nm, C, 'degrees', {n: dg[n] for n in P.names if dg[n]}, flush=True)
    c, fs = C.num.factor()
    print('   const', c, ' factors:', [(str(q) if len(q) < 8 else '%d terms' % len(q), e) for q, e in fs], time.time() - t0, flush=True)
    out[nm] = C
pickle.dump({'names': P.names, 'S1': P.S1.to_dict(), 'polys': {k: (f.num.to_dict(), f.ek, f.eg) for k, f in out.items()}},
            open('swarm/M25/runs/stage6_phase.pkl', 'wb'))
