# Last updated 2026-11-19 18:25 by M59
"""K64 eliminant by msolve (faster than Singular's std here): the line system (cert_line format, parameter t, unknowns
x and T2) mod P with t LAST; msolve eliminates every other variable (block order, --elim n-1) and returns the
elimination ideal in k[t] = (E(t)).  Saves P and E's coefficients (low -> high) in the format of elim_line.py.
usage: elim9_msolve.py SYS.json P OUT.npz [--timeout 3600]"""
import sys, os, json
from fractions import Fraction
import numpy as np
from qslib import msolve

sysf, P, outf = sys.argv[1], int(sys.argv[2]), sys.argv[3]
tmo = int(sys.argv[sys.argv.index('--timeout') + 1]) if '--timeout' in sys.argv else 3600
S = json.load(open(sysf))
names = S['vars']                       # unknowns ..., T2
order = ['T2'] + [n for n in names if n != 'T2'] + ['t']
polys = []
for p in S['polys']:
    d = {}
    for k, e, c in p['terms']:
        ex = [0] * len(order)
        for n, a in zip(names, e):
            ex[order.index(n)] = int(a)
        ex[-1] = int(k)
        q = Fraction(c)
        v = q.numerator % P * pow(q.denominator % P, -1, P) % P
        d[tuple(ex)] = (d.get(tuple(ex), 0) + v) % P
    polys.append({k: v for k, v in d.items() if v})
ms = outf + '.ms'
info = msolve.write_input(ms, polys, P, variables=order)
assert info.variables[-1] == 't', info.variables
run = msolve.run_msolve(ms, timeout=tmo, mode='g2', threads=1, elim=len(info.variables) - 1)
ans = run.answer
print('msolve: %.1f s, max RSS %.2f GB, ok %s, reason %s' % (run.seconds, (run.max_rss_kb or 0) / 1048576, ans.ok,
                                                             getattr(ans, 'reason', '')))
assert ans.ok, 'NO ANSWER'
B = ans.basis
print('elimination basis: %d element(s)' % len(B))
B = [g for g in B if all(v not in g for v in order[:-1])]
assert len(B) == 1, "expected a principal elimination ideal (one element in t alone)"
f = B[0]
# parse the basis element (a polynomial in t in the strict grammar) into coefficients
co = {}
for term in f.replace(' ', '').replace('-', '+-').split('+'):
    if not term:
        continue
    parts = term.split('*')
    c = 1
    k = 0
    for x in parts:
        if x.lstrip('-').isdigit():
            c *= int(x)
        elif x.startswith('-t') or x.startswith('t'):
            if x.startswith('-'):
                c = -c
                x = x[1:]
            k = int(x.split('^')[1]) if '^' in x else 1
        else:
            raise ValueError(term)
    co[k] = (co.get(k, 0) + c) % P
d = max(co)
E = [co.get(i, 0) for i in range(d + 1)]
print('eliminant degree', d)
np.savez_compressed(outf, P=P, E=np.array(E, dtype=np.int64))
