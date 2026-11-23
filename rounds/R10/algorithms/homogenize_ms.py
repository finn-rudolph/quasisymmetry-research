"""Homogenise an msolve input in the strict format (qslib.msolve.write_input; characteristic p) with a new last
variable zh, so that msolve's signature-based F4 (-q 1, which refuses inhomogeneous input) can run on it.
1 lies in the original ideal iff some power zh^k lies in the homogenised ideal (dehomogenisation), so a basis of
the homogenised ideal that contains zh^k decides the same [1].
Usage: python3 rounds/R10/algorithms/homogenize_ms.py IN.ms OUT.ms
Last updated 2026-11-23 17:54 by the algorithms assessor of round 10 (Claude Opus 5.5)
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
lines = open(src).read().split('\n')
vars_ = lines[0].strip().split(',')
char = lines[1].strip()
polys = [l.strip().rstrip(',') for l in lines[2:] if l.strip()]
assert 'zh' not in vars_
out = []
for p in polys:
    terms = []
    for t in p.split('+'):
        f = t.split('*')
        c = f[0]
        assert c.isdigit(), t
        deg = 0
        for v in f[1:]:
            if '^' in v:
                deg += int(v.split('^')[1])
            else:
                deg += 1
        terms.append((c, f[1:], deg))
    D = max(d for _, _, d in terms)
    s = []
    for c, mon, d in terms:
        m = list(mon)
        if D - d:
            m.append('zh^%d' % (D - d) if D - d > 1 else 'zh')
        s.append('*'.join([c] + m))
    out.append('+'.join(s))
with open(dst, 'w') as fh:
    fh.write(','.join(vars_ + ['zh']) + '\n' + char + '\n' + ',\n'.join(out) + '\n')
print('homogenised', len(out), 'polynomials, degrees kept; variables', vars_ + ['zh'])
