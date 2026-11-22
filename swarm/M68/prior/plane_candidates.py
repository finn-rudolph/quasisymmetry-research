"""M68: which candidate planes (homogeneous linear forms in (h0, g0, s0)) lie in the escape cone D (vdim < 536)?
At 6 random points of each plane mod 65521 (a prime where a random point is in D with probability about 14/p):
the stage-9 vdim of CORE10's core.  Candidates: M31's four drop planes (controls), the lines found in the maps of
h0 = 1 mod 43 and 47 read as small rationals (5g = 12h, 5g = 12s, 40g = 9h, 7g + 9h = 0, g = 40h), M46's
boundary minors (theorem.md Prop. 4), M69's lines g = -4h and its quadric cone 48 g s = (g - 8h)(g + 14h).
usage: python swarm/M68/prior/plane_candidates.py WORKDIR
Last updated 2026-11-22 11:05 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
W = sys.argv[1]
p = 65521
rnd = random.Random(68)
inv = lambda x: pow(x % p, p - 2, p)
# plane a h + b g + c s = 0: solve for the last variable with a non-zero coefficient
cands = [('h - s (M31)', (1, 0, -1)), ('4h + 5g (M31)', (4, 5, 0)), ('g - 2h (M31)', (-2, 1, 0)), ('2h + s (M31)', (2, 0, 1)),
         ('5g - 12h', (-12, 5, 0)), ('5g - 12s', (0, 5, -12)), ('40g - 9h', (-9, 40, 0)), ('7g + 9h', (9, 7, 0)),
         ('g - 40h', (-40, 1, 0)), ('96h - 11g (M46 O*)', (96, -11, 0)), ('16h + g (M46)', (16, 1, 0)),
         ('4h - g (M46)', (4, -1, 0)), ('3h - 52s (M46)', (3, 0, -52)), ('16h + g - 48s (M46)', (16, 1, -48)),
         ('2h - g - 2s (M46)', (2, -1, -2)), ('18h - 9g - 16s (M46)', (18, -9, -16)), ('g + 4h (M69)', (4, 1, 0)),
         ('8h + g', (8, 1, 0)), ('random plane', (rnd.randrange(1, p), rnd.randrange(1, p), rnd.randrange(1, p)))]
for name, (a, b, c) in cands:
    vds = []
    for k in range(6):
        if c:
            h, g = rnd.randrange(1, p), rnd.randrange(1, p)
            s = (-(a * h + b * g)) * inv(c) % p
        else:
            h, s = rnd.randrange(1, p), rnd.randrange(1, p)
            g = (-(a * h)) * inv(b) % p
        vds.append(L.vdim(L.spec((h, g, s), p), p, W, 'pc'))
    print('%-24s vdim at 6 random points: %s' % (name, vds), flush=True)
# M69's quadric cone 48 g s = (g - 8h)(g + 14h)
vds = []
for k in range(6):
    h, g = rnd.randrange(1, p), rnd.randrange(1, p)
    s = (g - 8 * h) * (g + 14 * h) * inv(48 * g) % p
    vds.append(L.vdim(L.spec((h, g, s), p), p, W, 'pc'))
print('%-24s vdim at 6 random points: %s' % ('quadric cone (M69)', vds))
