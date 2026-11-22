"""M68: the seventh line of the escape cone in the maps of h0 = 1 (g0 = 40 mod 43, g0 = 39 mod 47, no s0): test every
plane b g = a h with gcd(a, b) = 1, |a| + b <= 160, a/b = 40 mod 43 and = 39 mod 47, at 3 random points mod 65521.
usage: python swarm/M68/prior/plane_search.py WORKDIR
Last updated 2026-11-22 11:08 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, random
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
W = sys.argv[1]
p = 65521
rnd = random.Random(7)
cands = sorted(((abs(a) + b, a, b) for a in range(-160, 161) for b in range(1, 161)
                if gcd(a, b) == 1 and abs(a) + b <= 160 and b % 43 and b % 47
                and a * pow(b, -1, 43) % 43 == 40 and a * pow(b, -1, 47) % 47 == 39))
for _, a, b in cands:
    vds = []
    for k in range(3):
        h, s = rnd.randrange(1, p), rnd.randrange(1, p)
        g = a * h * pow(b, p - 2, p) % p
        vds.append(L.vdim(L.spec((h, g, s), p), p, W, 'ps'))
    print('%d g = %d h: vdim %s%s' % (b, a, vds, '   <== in D' if max(vds) < 536 else ''), flush=True)
