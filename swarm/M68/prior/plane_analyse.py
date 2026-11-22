"""M68: read plane_map.py output on h0 = 1 mod p and find the components of the escape locus D (a cone, so a plane
curve Gamma; on h0 = 1 its affine part in the (g0, s0)-plane) that are lines: for every line of F_p^2 the share of its
points (g s != 0) that are escape points ('esc'); a line component has share 1, a random line about the overall
share.  Also the share of non-reduced fibres ('nonred': branch locus B, not a cone).
usage: python swarm/M68/prior/plane_analyse.py p FILE.jsonl
Last updated 2026-11-22 11:15 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, json, collections
from fractions import Fraction
p = int(sys.argv[1])
R = [json.loads(l) for l in open(sys.argv[2])]
kind = {tuple(r['pt'][1:]): r['kind'] for r in R}
vd = {tuple(r['pt'][1:]): r['vdim'] for r in R}
cnt = collections.Counter(kind.values())
N = len(R)
print('p = %d, plane h0 = 1, %d points (g s != 0): %s' % (p, N, dict(cnt)))
print('  shares: esc %.3f (x p = %.1f), nonred %.3f (x p = %.1f)' % (cnt['esc'] / N, cnt['esc'] / N * p,
      cnt['nonred'] / N, cnt['nonred'] / N * p))
esc = {pt for pt, k in kind.items() if k == 'esc'}
# lines a g + b s + c = 0, normalised
lines = []
for a in range(p):
    for b in range(p):
        if (a, b) == (0, 0):
            continue
        # normalise (a, b): first non-zero = 1
        if a not in (0, 1) or (a == 0 and b != 1):
            continue
        for c in range(p):
            pts = [(g, s) for g in range(1, p) for s in range(1, p) if (a * g + b * s + c) % p == 0]
            if len(pts) < p - 3:
                continue
            k = sum(1 for q in pts if q in esc)
            lines.append((k / len(pts), a, b, c, len(pts), k))
lines.sort(reverse=True)
print('  lines with the highest escape share (share, a, b, c: a g + b s + c = 0, #points, #escape):')
for l in lines[:25]:
    print('   %.2f  %2d g + %2d s + %2d = 0   %d / %d' % (l[0], l[1], l[2], l[3], l[5], l[4]))
full = [l for l in lines if l[0] > 0.9]
cov = set()
for _, a, b, c, n, k in full:
    cov |= {(g, s) for g in range(1, p) for s in range(1, p) if (a * g + b * s + c) % p == 0}
rest = esc - cov
print('  %d lines with share > 0.9; they cover %d of the %d escape points; %d escape points off them (x p / (p-1)^2 '
      '-> %.1f components'' worth of points)' % (len(full), len(esc & cov), len(esc), len(rest),
                                                 len(rest) / (p - 1) ** 2 * p))
dropsz = collections.Counter(536 - vd[q] for q in esc)
print('  drop sizes (536 - vdim) at escape points: %s' % dict(sorted(dropsz.items())))
