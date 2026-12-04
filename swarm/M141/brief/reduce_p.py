"""M141 brief, first test, step 1: the level-<=4 pressure system (X28 orders 2, 3; M23's variables) as a flow on
M23's 7-dim state y = (k0, k1, P0, P1, P2, T0, T1) and one constraint Xi-hat, with all constants symbolic.

Procedure as M23 Thm 3 (vacuum, `swarm/M23/engine3.py`, `xi.py`), on the output of M23's EngineP (pressure):
  Q2 = (8/3)(P0 P2 + T0 T2) + lower      ->  T2expr (coefficient (8/3) T0), Ti = 1/T0;
  C3[T_k -> D^(k-2) T2expr]             ->  C3hat, linear in P3 (the P4 terms must cancel);
  Xi = Q3[T_k -> ...] - 2 sigma D(C3hat) ->  P-order 3 (P5, P4 must cancel);
  Xi-hat = prem(Xi, C3hat; P3).
Then: parity under the stellarator reflection, the constants each object contains, affinity in the constants.
Writes runs/reduced_p.txt (polynomials as strings). Exact over Q.
"""
import sys
import time

sys.path.insert(0, 'swarm/M23')
from flint import fmpq_mpoly_ctx, Ordering, fmpq  # noqa: E402
from engine_p import EngineP  # noqa: E402

t0 = time.time()
PM = 7
E = EngineP(pmax=PM)
E.setB()
E.first_order()
assert E.terminal(2).is_zero()
c2, Q2 = E.level(2)
c3, Q3 = E.level(3)
C3 = c3[2]
print('EngineP: Q2 %d, C3 %d, Q3 %d terms; %.1fs' % (len(Q2), len(C3), len(Q3), time.time() - t0), flush=True)
print('lower conditions at order 3 (c0, c1 are used by the recurrence; c2 = C3):',
      [len(x) for x in c3], flush=True)

CON = ['b20', 'b11', 'b02', 'c30', 'c21', 'c12', 'c03', 'j2', 'I2', 'pp', 'I4']
names = ['L', 'nui', 'Ti', 'k0', 'k1'] + ['P%d' % i for i in range(PM + 1)] + ['T%d' % i for i in range(PM + 1)] \
    + ['nu'] + CON
ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
g = dict(zip(names, ctx.gens()))
idx = {n: i for i, n in enumerate(names)}
one = ctx.from_dict({tuple([0] * len(names)): fmpq(1)})
zero = one - one
relL, relnu, relT = g['L'] * g['k0'] - 1, g['nui'] * g['nu'] - 1, g['Ti'] * g['T0'] - 1


def red(p):
    p = divmod(p, relL)[1]
    p = divmod(p, relnu)[1]
    return divmod(p, relT)[1]


def tr(p):
    """EngineP ring -> this ring (no u, v, e.., j4, pp2 may occur)."""
    out = {}
    for m, c in p.to_dict().items():
        mm = [0] * len(names)
        for i, e in enumerate(m):
            if e:
                mm[idx[E.names[i]]] = e
        out[tuple(mm)] = out.get(tuple(mm), fmpq(0)) + c
    return ctx.from_dict(out)


Q2t, C3t, Q3t = tr(Q2), tr(C3), tr(Q3)
L, k0, k1, nu, nui = g['L'], g['k0'], g['k1'], g['nu'], g['nui']
P0, P1, T0, T1, Ti = g['P0'], g['P1'], g['T0'], g['T1'], g['Ti']

# T2expr from Q2
iT2 = idx['T2']
assert Q2t.degrees()[iT2] == 1
lead = Q2t.derivative(iT2)
assert lead == fmpq(8, 3) * T0, lead
rest = Q2t - lead * g['T2']
T2expr = red(-fmpq(3, 8) * rest * Ti)
print('T2expr: %d terms; constants %s' % (len(T2expr), [c for c in CON if T2expr.degrees()[idx[c]] > 0]), flush=True)

KPP = red(2 * P0 * k1 - (P0 * P0 - P1 + nu * nu) * k0 + nu * nu * L ** 3 - 2 * nu * T0 * L)
dtab = {'k0': k1, 'k1': KPP, 'L': red(-L * L * k1), 'T0': T1, 'T1': T2expr, 'Ti': red(-Ti * Ti * T1)}
for i in range(PM):
    dtab['P%d' % i] = g['P%d' % (i + 1)]


def D(p):
    out = zero
    dg = p.degrees()
    for nm, dv in dtab.items():
        i = idx[nm]
        if dg[i] > 0:
            out = out + p.derivative(i) * dv
    assert dg[idx['P%d' % PM]] == 0
    return red(out)


Tsub = {2: T2expr}
for k in range(3, 6):
    Tsub[k] = D(Tsub[k - 1])
print('T3..T5 expressions: %s terms; %.1fs' % ([len(Tsub[k]) for k in (3, 4, 5)], time.time() - t0), flush=True)


def subT(p):
    """substitute T_k -> Tsub[k] (k >= 2), by expansion in the T-variables."""
    tv = [idx['T%d' % k] for k in range(2, PM + 1)]
    groups = {}
    for m, c in p.to_dict().items():
        key = tuple(m[i] for i in tv)
        mm = list(m)
        for i in tv:
            mm[i] = 0
        groups.setdefault(key, {})[tuple(mm)] = c
    out = zero
    for key, d in groups.items():
        term = ctx.from_dict(d)
        for k, e in zip(range(2, PM + 1), key):
            for _ in range(e):
                term = red(term * Tsub[k])
        out = out + term
    return red(out)


def porder(p):
    dg = p.degrees()
    return max([i for i in range(PM + 1) if dg[idx['P%d' % i]] > 0], default=-1)


C3h = subT(C3t)
print('C3hat: %d terms, P-order %d; %.1fs' % (len(C3h), porder(C3h), time.time() - t0), flush=True)
iP3 = idx['P3']
assert porder(C3h) == 3 and C3h.degrees()[iP3] == 1
S = C3h.derivative(iP3)
Cb = C3h - S * g['P3']
print('C3hat = S P3 + Cb; S =', S, '; Cb %d terms' % len(Cb), flush=True)
Q3h = subT(Q3t)
sig = red((L * k1 - P0) * nui)
Xi = red(Q3h - 2 * sig * D(C3h))
print('Q3hat P-order %d; Xi = Q3hat - 2 sigma D(C3hat): %d terms, P-order %d, degree in P3 %d; %.1fs'
      % (porder(Q3h), len(Xi), porder(Xi), Xi.degrees()[iP3], time.time() - t0), flush=True)
assert porder(Xi) <= 3


def coeffs_in(p, i):
    out = {}
    for m, c in p.to_dict().items():
        mm = list(m)
        e = mm[i]
        mm[i] = 0
        out.setdefault(e, {})[tuple(mm)] = c
    return {e: ctx.from_dict(d) for e, d in out.items()}


cX = coeffs_in(Xi, iP3)
deg = max(cX)
Xh = zero
for e, ce in cX.items():
    term = ce
    for _ in range(e):
        term = red(term * (-Cb))
    for _ in range(deg - e):
        term = red(term * S)
    Xh = Xh + term
Xh = red(Xh)
print('Xi-hat: %d terms, P-order %d; %.1fs' % (len(Xh), porder(Xh), time.time() - t0), flush=True)


def cdeg(p):
    dg = p.degrees()
    return {c: dg[idx[c]] for c in CON if dg[idx[c]] > 0}


for nm, p in (('T2expr', T2expr), ('S', S), ('Cb', Cb), ('Xi-hat', Xh)):
    print('  %s: degrees in the constants %s' % (nm, cdeg(p)), flush=True)

# dependence on c21, c03 only through c21 - c03 (gauge c21 + c03)?
ga = g['c21'] + g['c03']
for nm, p in (('Cb', Cb), ('Xi-hat', Xh)):
    # substitute c21 -> c21 + t, c03 -> c03 + t, compare: derivative wrt c21 plus derivative wrt c03 must vanish
    dd = p.derivative(idx['c21']) + p.derivative(idx['c03'])
    print('  %s depends on c21, c03 only through c21 - c03: %s' % (nm, dd.is_zero()), flush=True)

# parity under the stellarator reflection s -> -s:
# k0, L, Ti, nu, nui even; k1 odd; P_i (P odd) sign (-1)^(i+1); T_i sign (-1)^i; b11, c21, c03 odd constants.
sgn = {'k1': -1, 'b11': -1, 'c21': -1, 'c03': -1}
for i in range(PM + 1):
    sgn['P%d' % i] = (-1) ** (i + 1)
    sgn['T%d' % i] = (-1) ** i


def refl(p):
    out = {}
    for m, c in p.to_dict().items():
        s = 1
        for i, e in enumerate(m):
            if e % 2 and sgn.get(names[i], 1) == -1:
                s = -s
        out[m] = c * s
    return ctx.from_dict(out)


for nm, p in (('T2expr', T2expr), ('KPP', KPP), ('S', S), ('Cb', Cb), ('C3hat', C3h), ('Xi', Xi), ('Xi-hat', Xh)):
    r = refl(p)
    par = 'even' if (r - p).is_zero() else ('odd' if (r + p).is_zero() else 'NEITHER')
    print('  parity of %s under the reflection: %s' % (nm, par), flush=True)

with open('swarm/M141/brief/runs/reduced_p.txt', 'w') as fh:
    fh.write('# generators: ' + ' '.join(names) + '\n# relations: L*k0=1, nui*nu=1, Ti*T0=1\n')
    fh.write('# state y = (k0, k1, P0, P1, P2, T0, T1); k1\' = KPP, T1\' = T2expr, P2\' = P3 = -Cb/S\n')
    for nm, p in (('KPP', KPP), ('T2expr', T2expr), ('S', S), ('Cb', Cb), ('Xihat', Xh)):
        fh.write('%s = %s\n' % (nm, p))
print('saved; done %.1fs' % (time.time() - t0))
