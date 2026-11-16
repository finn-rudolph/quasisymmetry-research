"""Exact over Q, with parameters: the sub-branch 'zero strain and umbilic' (s = 0 and h = 0 identically on l, W != 0).
Equations (levels 1 and 3 only): Z1 := S1|_(h=0,s=0) and its x-derivatives up to order 3; T11, D11 at h = 0, s = 0 (four
polynomials linear in (k''', g'')) and their first x-derivatives.  Targets: U_re = k^2 - k', U_im.
Writes a Singular input (Rabinowitsch + saturation by a g (1+a^2)); expected: reduced standard basis 1 for both targets."""
import pickle, sys, subprocess, time, os
from flint import fmpq_mpoly_ctx, Ordering, fmpq
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
src = e['names']
names = ['k%d' % j for j in range(6)] + ['g%d' % j for j in range(5)] + ['a0']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
v = dict(zip(names, ctx.gens()))
ix = {n: i for i, n in enumerate(names)}
def restrict(dct):
    """h_j = 0, s0 = 0"""
    out = {}
    for m, c in dct.items():
        mm = dict(zip(src, m))
        if any(mm[n] for n in src if n[0] == 'h' or n == 's0'):
            continue
        out[tuple(mm.get(n, 0) for n in names)] = c
    return ctx.from_dict(out)
k0, k1, a0, g0 = v['k0'], v['k1'], v['a0'], v['g0']
N = -2*k1*a0 + 4*k0**2*a0 + (1 + a0**2)*g0             # 2 k0 a' = N   (h = 0, s = 0)
nxt = {}
for j in range(5): nxt[ix['k%d' % j]] = ix['k%d' % (j + 1)]
for j in range(4): nxt[ix['g%d' % j]] = ix['g%d' % (j + 1)]
def Dt(f):
    """2 k0 * d/dx"""
    out = ctx.from_dict({})
    for i, dg in enumerate(f.degrees()):
        if dg == 0: continue
        if i == ix['a0']:
            out = out + f.derivative(i)*N
        else:
            out = out + f.derivative(i)*ctx.gens()[nxt[i]]*2*k0
    return out
Z1 = restrict(e['S1'])
polys = {'Z1': Z1}
f = Z1
for j in range(1, 4):
    f = Dt(f); polys['Z1_d%d' % j] = f
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = restrict(e['polys'][nm][0])
    polys[nm] = f
    polys[nm + '_d1'] = Dt(f)
for nm, f in polys.items():
    dg = dict(zip(names, f.degrees()))
    print('%-10s %5d terms; jets %s' % (nm, len(f), {n: dg[n] for n in names if dg[n] and n not in ('k0', 'g0', 'a0')}))
# targets (k0 = 1 later): U_re = k0^2 - k1;  4 k0^2 U_im = -(Dt N - 2 N k1) + 4 k0^2 N - 4 k0^2 (k0^2 - k1) a0   [h = 0]
Ure = k0**2 - k1
Uim4 = -(Dt(N) - 2*N*k1) + 4*k0**2*N - 4*k0**2*(k0**2 - k1)*a0
# set k0 = 1 and write Singular
def at_k1(f):
    out = {}
    for m, c in f.to_dict().items():
        mm = list(m); mm[ix['k0']] = 0
        key = tuple(mm)
        out[key] = out.get(key, 0) + c
    return ctx.from_dict({kk: c for kk, c in out.items() if c != 0})
def sing(f):
    s = str(at_k1(f)).replace(' ', '')
    return s
vars_ = ['k5', 'g4', 'k4', 'g3', 'k3', 'g2', 'k2', 'g1', 'k1', 'tt', 'ww', 'a0', 'g0']
out = 'swarm/M25/runs/q_s0h0.sing'
with open(out, 'w') as fh:
    fh.write('ring r = 0,(%s),dp;\noption(redSB);\n' % ','.join(vars_))
    fh.write('ideal I = ' + ',\n'.join(sing(f) for f in polys.values()) + ';\n')
    fh.write('poly gd = ww*a0*g0*(a0^2+1)-1;\n')
    fh.write('poly ure = %s;\npoly uim = %s;\n' % (sing(Ure), sing(Uim4)))
    fh.write('int t0 = timer;\nideal J1 = std(I + ideal(gd, tt*ure-1));\nprint("U_re: std ="); print(J1); \n')
    fh.write('ideal J2 = std(I + ideal(gd, tt*uim-1));\nprint("U_im: std ="); print(J2);\n')
    fh.write('ideal J0 = std(I + ideal(gd));\nprint("dimension of the solution set (with parameters a0, g0):"); print(dim(J0)); print("size of std:"); print(size(J0));\n')
    fh.write('print("elimination of all jets (ideal in a0, g0, ww):"); ideal El = eliminate(J0, k5*g4*k4*g3*k3*g2*k2*g1*k1*tt); print(El);\nquit;\n')
print('written', out)
