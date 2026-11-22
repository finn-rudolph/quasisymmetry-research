"""M68: is M40's non-rigid surface H (rank M = 27, odd sector) inside the ramification locus of the stage-9 cover
(even sector, non-reduced fibres)?  At the 18 points of the plane h = 1 mod 53 where M40's census found a jet with
rank M = 27 (`swarm/M40/runs/census_planeI_h1_p53.jsonl`), compute with CORE10 the vdim of the stage-9 fibre and the
degree and squarefreeness of the eliminant of a random linear form.  If H were inside the ramification locus, every
such fibre would be non-reduced (vdim > eliminant degree, or a repeated factor).
usage: python swarm/M68/prior/h_points.py WORKDIR
Last updated 2026-11-22 11:10 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
ROOT = L.ROOT
W = sys.argv[1]
p = 53
rnd = random.Random(53)
pts = []
for l in open(os.path.join(ROOT, 'swarm/M40/runs/census_planeI_h1_p53.jsonl')):
    r = json.loads(l)
    c = r['charts']['i']
    if c['status'] == 'ok' and any(o['rM'] < 28 for o in c['orbits']):
        vin = any(o['rM'] < 28 and o['vin'] for o in c['orbits'])
        pts.append(((int(r['h']), int(r['g']), int(r['s'])), c['npts'], vin))
nred = 0
for pt, npts, vin in pts:
    F = L.spec(pt, p)
    vd = L.vdim(F, p, W, 'H')
    rows = []
    for k in range(3):
        lin = [rnd.randrange(1, p) for _ in range(5)]
        el = L.parse_elim(L.eliminant(F, p, W, 'H', lin)[0], p)
        if el and el[0] != 'form':
            rows.append((el[0], L.pattern(el[1], p)[1]))
    red = any(d == vd and sq for d, sq in rows)
    nred += red
    print('H-point %s (M40: %d jets, v in Pi: %s): CORE10 vdim %s; eliminants (degree, squarefree) for 3 random forms: '
          '%s -> fibre %s' % (pt, npts, vin, vd, rows, 'reduced' if red else 'NOT shown reduced'))
print('%d of %d H-points have a reduced stage-9 fibre' % (nred, len(pts)))
