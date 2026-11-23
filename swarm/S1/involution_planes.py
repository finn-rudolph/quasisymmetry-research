"""S1: is the first-order involution iota_1 a hidden symmetry of the stage-9 escape locus D of (AX)(i)?

iota_1 (result.md Sec. 2; M23 Lemma 1 (iii), K <-> M): projectively (h : g : s) -> (-h : g - 4h + 4s : -s). It maps the
plane a h + b g + c s = 0 to (-a - 4b) h + b g + (4b - c) s = 0; its projective fixed locus is the plane
g = 2h - 2s (one of M46's boundary minors, 2h - g - 2s) and the line h = s = 0.
D (M68, `swarm/M68/PRIOR_ART.md`): vdim of CORE10's stage-9 fibre < 536; its known planes h = s, 2h + s (iota_1-
invariant), 4h + 5g, g = 2h, 5g = 12h, 5g = 12s (not invariant). Test: stage-9 vdim at 6 random points mod 65521 of
each iota_1-image of the non-invariant planes (and of M46's boundary minors for comparison). If D were iota_1-invariant,
the images would show vdim < 536. Tool: M68's `m68lib` (CORE10 core[0..4], msolve via qslib), read-only import.
CLAIM-level evidence (6 points per plane, one prime), exactly as M68's own plane test.
usage: python swarm/S1/involution_planes.py WORKDIR
"""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M68', 'prior'))
import m68lib as L

W = sys.argv[1]
os.makedirs(W, exist_ok=True)
p = 65521
rnd = random.Random(1)
inv = lambda x: pow(x % p, p - 2, p)

def image(abc):
    a, b, c = abc
    return (-a - 4 * b, b, 4 * b - c)

base = [('4h + 5g (D)', (4, 5, 0)), ('g - 2h (D)', (-2, 1, 0)), ('5g - 12h (D)', (-12, 5, 0)), ('5g - 12s (D)', (0, 5, -12)),
        ('h - s (D, invariant)', (1, 0, -1)), ('16h + g (M46, not D)', (16, 1, 0)), ('8h + g (not D)', (8, 1, 0))]
cands = []
for name, abc in base:
    cands.append(('iota_1 image of ' + name, image(abc)))
cands.append(('fixed plane g = 2h - 2s', (2, -1, -2)))
for name, (a, b, c) in cands:
    vds = []
    for k in range(6):
        if c:
            h, g = rnd.randrange(1, p), rnd.randrange(1, p)
            s = (-(a * h + b * g)) * inv(c) % p
        else:
            h, s = rnd.randrange(1, p), rnd.randrange(1, p)
            g = (-(a * h)) * inv(b) % p
        vds.append(L.vdim(L.spec((h, g, s), p), p, W, 'iv'))
    print('%-40s plane (%d, %d, %d): vdim at 6 random points: %s' % (name, a, b, c, vds), flush=True)
