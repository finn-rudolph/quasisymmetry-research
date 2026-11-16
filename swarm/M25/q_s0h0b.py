"""Exact over Q with parameters: zero strain and umbilic (s = 0, h = 0 on l, W != 0), levels 1 and 3, nominal stage 8.
g', g'', g''' are eliminated with Z1, Z1', Z1'' (pivot -(1+a^2) g k; exact, by cross-multiplication), leaving 8 polynomials in
(k', k'', k''', k''''; a, g):  T11_re, T11_im, D11_re, D11_im and their first x-derivatives.  Singular: Rabinowitsch for
U_re = k^2 - k' and U_im, saturated by a g (1 + a^2).  Expected: std = 1 for both."""
import pickle, sys
from flint import fmpq_mpoly_ctx, Ordering, fmpq
e = pickle.load(open('swarm/M25/runs/stage6_phase.pkl', 'rb'))
src = e['names']
names = ['k%d' % j for j in range(6)] + ['g%d' % j for j in range(5)] + ['a0']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
v = dict(zip(names, ctx.gens())); ix = {n: i for i, n in enumerate(names)}
def restrict(dct):
    out = {}
    for m, c in dct.items():
        mm = dict(zip(src, m))
        if any(mm[n] for n in src if n[0] == 'h' or n == 's0'):
            continue
        out[tuple(mm.get(n, 0) for n in names)] = c
    return ctx.from_dict(out)
k0, k1, a0, g0 = v['k0'], v['k1'], v['a0'], v['g0']
N = -2*k1*a0 + 4*k0**2*a0 + (1 + a0**2)*g0
nxt = {}
for j in range(5): nxt[ix['k%d' % j]] = ix['k%d' % (j + 1)]
for j in range(4): nxt[ix['g%d' % j]] = ix['g%d' % (j + 1)]
def Dt(f):
    out = ctx.from_dict({})
    for i, dg in enumerate(f.degrees()):
        if dg == 0: continue
        out = out + (f.derivative(i)*N if i == ix['a0'] else f.derivative(i)*ctx.gens()[nxt[i]]*2*k0)
    return out
def set_k0(f):
    out = {}
    for m, c in f.to_dict().items():
        mm = list(m); mm[ix['k0']] = 0
        out[tuple(mm)] = out.get(tuple(mm), 0) + c
    return ctx.from_dict({kk: c for kk, c in out.items() if c != 0})
Z = [restrict(e['S1'])]
for j in range(2): Z.append(Dt(Z[-1]))
eqs = {}
for nm in ('T11_re', 'T11_im', 'D11_re', 'D11_im'):
    f = restrict(e['polys'][nm][0]); eqs[nm] = f; eqs[nm + "'"] = Dt(f)
Ure = k0**2 - k1
Uim4 = -(Dt(N) - 2*N*k1) + 4*k0**2*N - 4*k0**2*(k0**2 - k1)*a0
# now k0 = 1; eliminate g1, g2, g3 successively (each Z_j is linear in g_{j+1} with pivot piv = dZ_j/dg_{j+1})
Z = [set_k0(f) for f in Z]; eqs = {n: set_k0(f) for n, f in eqs.items()}; Ure = set_k0(Ure); Uim4 = set_k0(Uim4)
def elim(f, zj, var):
    """substitute var = -(zj - piv*var)/piv into f, cleared of the denominator piv^deg"""
    i = ix[var]
    piv = zj.derivative(i); rest = zj - piv*ctx.gens()[i]
    assert piv.derivative(i).is_zero()
    d = f.degrees()[i]
    if d == 0: return f
    groups = {}
    for m, c in f.to_dict().items():
        mm = list(m); ee = mm[i]; mm[i] = 0
        groups.setdefault(ee, {})[tuple(mm)] = c
    out = ctx.from_dict({})
    for ee, dd in groups.items():
        out = out + ctx.from_dict(dd)*(-rest)**ee*piv**(d - ee)
    return out
print('pivots:', [str(Z[j].derivative(ix['g%d' % (j + 1)]).factor()) for j in range(3)])
def strip(f):
    """divide out the unit factors g0, a0^2+1 (and a0) as far as possible"""
    for u in (g0, a0**2 + 1, a0):
        while True:
            q, r = divmod(f, u)
            if r.is_zero() and not f.is_zero(): f = q
            else: break
    return f
Z1s, Z2s, Z3s = Z
Z2s = elim(Z2s, Z1s, 'g1'); Z3s = elim(elim(Z3s, Z1s, 'g1'), Z2s, 'g2')
out = {}
for n, f in list(eqs.items()) + [('Ure', Ure), ('Uim', Uim4)]:
    f = elim(f, Z3s, 'g3'); f = elim(f, Z2s, 'g2'); f = elim(f, Z1s, 'g1')
    f = strip(f)
    dg = dict(zip(names, f.degrees()))
    assert all(dg['g%d' % j] == 0 for j in range(1, 5))
    out[n] = f
    print('%-8s %6d terms, degrees %s' % (n, len(f), {x: dg[x] for x in names if dg[x]}))
vars_ = ['k4', 'k3', 'k2', 'k1', 'tt', 'ww', 'a0', 'g0']
with open('swarm/M25/runs/q_s0h0b.sing', 'w') as fh:
    fh.write('ring r = 0,(%s),dp;\noption(redSB);\n' % ','.join(vars_))
    fh.write('ideal I = ' + ',\n'.join(str(out[n]).replace(' ', '') for n in out if n not in ('Ure', 'Uim')) + ';\n')
    fh.write('poly gd = ww*a0*g0*(a0^2+1)-1;\npoly ure = %s;\npoly uim = %s;\n' % (str(out['Ure']).replace(' ', ''), str(out['Uim']).replace(' ', '')))
    fh.write('ideal J1 = std(I + ideal(gd, tt*ure-1));\nprint("U_re: std ="); print(J1);\n')
    fh.write('ideal J2 = std(I + ideal(gd, tt*uim-1));\nprint("U_im: std ="); print(J2);\n')
    fh.write('ideal J0 = std(I + ideal(gd));\nprint("dim, size of std of the solution ideal:"); print(dim(J0)); print(size(J0));\n')
    fh.write('ideal El = eliminate(J0, k4*k3*k2*k1*tt*ww); print("elimination ideal in (a0, g0):"); print(El);\nquit;\n')
print('written swarm/M25/runs/q_s0h0b.sing')
