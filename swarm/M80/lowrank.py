# Last updated 2026-11-23 11:23 by M80 (Claude Opus 5.5)
"""Summary of a floc.py log: the orbits with rank below rho, as (r, z) small rationals by rational reconstruction
(degree-1 orbits only; others printed raw), and the flags other than LOWRANK.  usage: lowrank.py log l"""
import sys, ast
from fractions import Fraction
from collections import Counter
s = [l for l in open(sys.argv[1]).read().split('\n') if 'point orbits of F' in l][-1]; L = int(sys.argv[2])
flags = ast.literal_eval(s[s.index('flags: ') + 7: s.rindex(';')])
def rr(a, m=L):
    r0, r1 = m, a % m; s0, s1 = 0, 1
    while r1 * r1 * 2 > m:
        q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1
    return Fraction(r1, s1)
def root(p):
    p = p.replace(' ', '')
    if p == 'x': return Fraction(0)
    if p.startswith('x+') and p[2:].isdigit(): return rr(-int(p[2:]))
    return None
pts = Counter(); other = []
for f in flags:
    if f[0] == 'LOWRANK':
        a, b = root(f[2]), root(f[3])
        pts[(str(a) if a is not None else f[2], str(b) if b is not None else f[3], f[1])] += 1
    else: other.append(f)
print(s[:s.index('flags: ')].strip())
for (a, b, rk), c in sorted(pts.items()): print('  low-rank orbit (r, z) = (%s, %s): rank %d (%d phi)' % (a, b, rk, c))
print('  other flags:', other)
