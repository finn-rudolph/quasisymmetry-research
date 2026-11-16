"""Structure of the stage-7 conditions on the zero-strain slice in the variables (k1, u1 = 2kU_re, k2, h2, k3)."""
import sys, time
from pjet2 import *
p = 65521
h0, a0, g0 = 6, 20, 29
core = ['k1', 'u1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
E = Eng2(p, 7, {'k0': 1, 'h0': h0, 'a0': a0, 'g0': g0}, [], core, [], extra_vars=['u1', 'u2', 'tt'], verbose=False)
E.strain_zero = True
k1, u1 = E.gen['k1'], E.gen['u1']
cst = (-4 * h0 * a0 - 8 * h0 ** 3 * a0 - 2 * h0 * g0 * a0 * a0 + 2 + 6 * h0 * h0 - 2 * h0 * g0) % p
E.val['h1'] = (E.c(cst) + k1 * ((4 * h0 * a0 - 2) % p) - u1) * pow(2 * a0, -1, p)
for w in range(5, 8):
    E.solve_stage(w); E.solve_core_linear()
conds = E.clean_conditions()
def show(f, maxlen=300):
    if f.is_zero(): return '0'
    c, fs = f.factor()
    return str(c) + ' * ' + ' * '.join('(%s)^%d' % (str(q) if len(str(q)) < maxlen else '%d terms in %s' % (len(q), [n for n, dd in zip(E.names, q.degrees()) if dd]), e) for q, e in fs)
for st, f in conds:
    print('--- condition, %d terms' % len(f))
    for v in ('k3', 'h2'):
        print('   d/d%s = %s' % (v, show(f.derivative(E.ix[v]))))
    dg = dict(zip(E.names, f.degrees()))
    print('   degrees', {n: dg[n] for n in E.names if dg[n]})
    # value at u1 = 0, and at u1 = 0 with D U_re = 0 ?
    f0 = f.subs({'u1': 0})
    print('   at u1 = 0:', show(f0))
