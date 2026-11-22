"""Referee of M69, test 6 with another engine: the stage-9 fibres (CORE10 core[0..4]) on the quadric cone
Fq = 48 g s - (g - 8h)(g + 14h) mod 65521 by msolve (M68's m68lib: vdim, eliminant of a random linear form,
squarefree), where M69 used Singular.  Positive control: points of the escape plane 5g0 = 12h0 (vdim 533 expected).
usage: python ref_fq_fibres.py WORKDIR   (from a copy of the repository root)"""
import sys, os, random
sys.path.insert(0, 'swarm/M68/prior')
import m68lib as L
W = sys.argv[1]; os.makedirs(W, exist_ok=True)
p = 65521; rnd = random.Random(69)
inv = lambda x: pow(x % p, p - 2, p)
pts = []
for k in range(10):
    h = (1, 5, 7)[k] if k < 3 else rnd.randrange(1, p)
    g = rnd.randrange(1, p)
    pts.append(('on Fq', (h, g, (g - 8 * h) * (g + 14 * h) * inv(48 * g) % p)))
for k in range(3):
    h, s = rnd.randrange(1, p), rnd.randrange(1, p)
    pts.append(('control 5g=12h', (h, 12 * h * inv(5) % p, s)))
for tag, P in pts:
    F = L.spec(P, p)
    vd = L.vdim(F, p, W, 'fq')
    txt, rc, dt = L.eliminant(F, p, W, 'fqe', [rnd.randrange(1, p) for _ in range(5)])
    el = L.parse_elim(txt, p)
    if el is None or el[0] == 'form':
        res = 'eliminant not read (%s)' % (el,)
    else:
        pat, sq, mult = L.pattern(el[1], p)
        res = 'eliminant degree %d, squarefree %s' % (el[0], sq)
    print('%-15s %s: vdim %s; %s' % (tag, P, vd, res), flush=True)
