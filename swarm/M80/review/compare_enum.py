# Last updated 2026-11-23 13:41 by the referee of M80 (Claude Opus 5.5)
"""Compares M80's floc.py log with the referee's ref_enum.py log (same target, same prime): the multisets of
(phi incidence) orbits ([E:F_l], rank, rational coordinates of degree-1 orbits).  usage: compare_enum.py floc_log ref_log l"""
import sys, re
from fractions import Fraction
from collections import Counter
L = int(sys.argv[3])
def rat(a):
    r0, r1 = L, a % L; s0, s1 = 0, 1
    while r1 * r1 * 2 > L:
        q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1
    return Fraction(r1, s1)
A = Counter()
for m in re.finditer(r'orbit (r = (\d+), z = (\d+)|r: deg-\d+ root, z: deg-\d+ over F_q|r: deg-\d+ root, z: [^(]*|r = \d+, z: deg-\d+ over F_q) \(\[E:F_l\] = (\d+).*?rank A_2 = (\d+)', open(sys.argv[1]).read()):
    ke, rk = int(m.group(4)), int(m.group(5))
    xy = (str(rat(int(m.group(2)))), str(rat(int(m.group(3))))) if m.group(2) else None
    A[(ke, rk, xy)] += 1
B = Counter()
for m in re.finditer(r"'\[E:F_l\] = (\d+)(?:, \(r, z\) = \(([^,]+), ([^)]+)\))? rank (\d+)'", '\n'.join(l for l in open(sys.argv[2]) if l.startswith('  phi'))):
    ke, rk = int(m.group(1)), int(m.group(4))
    xy = (m.group(2), m.group(3)) if m.group(2) else None
    B[(ke, rk, xy)] += 1
print('floc incidences %d, referee incidences %d' % (sum(A.values()), sum(B.values())))
print('identical multisets ([E:F_l], rank, rational point of degree-1 orbits): %s' % (A == B))
if A != B: print('  only floc: %s\n  only referee: %s' % (A - B, B - A))
print('low-rank (rank < 96) incidences: floc %s; referee %s' % (sorted((k, v) for k, v in A.items() if k[1] < 96), sorted((k, v) for k, v in B.items() if k[1] < 96)))
