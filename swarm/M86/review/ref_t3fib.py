# Last updated 2026-11-26 00:05 by the referee of M86 (Claude Opus 5.5)
"""Referee of M86: the lane's structural reading (result.md Sec. 6): do the two-dimensional components of the fibre
of J_1 = I + theta over Q at t = 3 (a3vwt, utT; M85 REVIEW verdict 8) lie on a3v = -(2/9) a2v^2?
In a3vwt: a3v/a2v^2 = 1/y2^2 (so the relation is y2^2 = -9/2); in utT: a3v/a2v^2 = V (V = -2/9).
Singular over Q, own chart transform; minimal primes of the fibre with their dimension.
usage: ref_t3fib.py UNIT     (UNIT = a3vwt or utT)"""
import sys, time
from fractions import Fraction
sys.path.insert(0, 'swarm/M86/review')
from reflib import chart_rows_Q_at, SPEC
from qslib.singular import run, emit
unit = sys.argv[1]
th = 'tau' if unit.endswith('wt') else 'T'
V, bd, rows, h = chart_rows_Q_at(SPEC[unit], Fraction(3), drop_div=(th, 1))
code = 'LIB "primdec.lib";\nring r = 0, (%s), dp;\nideal J = %s,\n%s;\nideal G = std(J);\n' % (','.join(V), ',\n'.join(rows), th)
code += emit('G', 'string(dim(G)) + " " + string(mult(G))')
code += ('list L = minAssGTZ(G); int i; string s = ""; ideal pq;\n'
         'for (i = 1; i <= size(L); i++) { pq = std(L[i]); s = s + "[" + string(dim(pq)) + "," + string(mult(pq)) + "] " + string(pq) + " ;; "; }\n'
         + emit('comp', 's'))
t1 = time.time()
r = run(code, timeout=900, max_rss_gb=2.0, cores='0-3')
print('== ref_t3fib.py %s; exact rows sha256 %s; over Q at t = 3; %s' % (unit, h, time.strftime('%Y-%m-%d %H:%M')))
if not r.ok:
    print('   Singular: no answer (%s): unfinished' % r.reason); sys.exit(3)
v = r.values
print('   J_1(3) = I(3) + %s over Q: dim, mult = %s' % (th, v['G']))
for c in v['comp'].split(' ;; '):
    if c.strip():
        print('   minimal prime [dim, mult]: %s' % c.strip()[:400])
print('   [%.0f s]' % (time.time() - t1))
