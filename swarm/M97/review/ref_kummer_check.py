"""Referee of M97: check that a weighted (Kummer x2) msolve input is exactly the unweighted one with the five unknowns
e3_1, e3_2, e3_3, e4_2, e4_4 replaced by their squares, guards included, by parsing both files with qslib.msolve's
parser (independent of gen_z0.py's flint compose).  Also prints the guard equations' shape and lints both files.
usage: swarm/sw run M97 swarm/M97/review/ref_kummer_check.py PLAIN.ms WEIGHTED.ms
Last updated 2026-11-26 14:13 by the referee of M97 (Claude Opus 5.5)
"""
import sys
from qslib import msolve

plain, wt = sys.argv[1], sys.argv[2]
SQ = ('e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4')
for f in (plain, wt):
    rep = msolve.lint_file(f)
    print('lint %s: %s' % (f.split('/')[-1], rep.summary()), flush=True)
A = msolve.parse_input(open(plain).read(), plain)
B = msolve.parse_input(open(wt).read(), wt)
print('variables plain %s, weighted %s; characteristic %s, %s; polynomials %d, %d'
      % (A.variables, B.variables, A.char, B.char, len(A.polys), len(B.polys)), flush=True)
assert A.variables == B.variables and A.char == B.char and len(A.polys) == len(B.polys)
idx = [A.variables.index(v) for v in SQ]


def square(poly):
    out = {}
    for mon, c in poly.items():
        m = list(mon)
        for i in idx:
            m[i] *= 2
        out[tuple(m)] = c
    return out


ok = True
for k, (pa, pb) in enumerate(zip(A.polys, B.polys)):
    same = square(pa) == pb
    ok &= same
    # a guard equation is guard * zg - 1: report it
    zg = [v for v in A.variables if v.startswith('zg')]
    gz = [v for v in zg if any(mon[A.variables.index(v)] for mon in pa)]
    print('poly %2d: %6d terms; weighted = plain with squares: %s%s'
          % (k, len(pa), same, ('; guard equation in %s' % gz) if gz else ''), flush=True)
print('ALL EQUAL' if ok else 'MISMATCH', flush=True)
sys.exit(0 if ok else 3)
