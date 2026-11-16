"""Zero-strain slice: factor the first conditions; relation to U_re."""
import sys, time, random
from pjet import *
from slice import dedupe
p = 65521
h0, a0, g0 = 6, 20, 29
core = ['k1', 'h1', 'g1', 'k2', 'h2', 'g2', 'k3', 'h3']
L = int(sys.argv[1]) if len(sys.argv) > 1 else 8
E = Eng(p, L, {'k0': 1, 'h0': h0, 'a0': a0, 'g0': g0}, core, verbose=False)
E.strain_zero = True
kx = E.taylor('k%d', 1); hx = E.taylor('h%d', 1); gx = E.taylor('g%d', 0)
ax = E.a_series_zero_strain(kx, hx, gx, 1)
Ure = ax[1] * h0 * (-2) + (E.c(1 - h0 * h0) - E.val['k1']) + (E.c(2 * h0) - E.val['h1']) * a0
print('U_re =', Ure)
for w in range(5, L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    print('stage', w, 'eliminated', el, 'core', E.core, 'pending', E.pending)
    for st, f in E.conditions:
        if st == w:
            c, fs = f.factor()
            dg = dict(zip(E.names, f.degrees()))
            print('   cond %d terms, deg %s: factors %s' % (len(f), {n: dg[n] for n in E.names if dg[n]}, [(str(q) if len(q) <= 4 else '%d terms' % len(q), e) for q, e in fs]))
            q, r = divmod(f, Ure)
            print('      divisible by U_re:', r.is_zero())
