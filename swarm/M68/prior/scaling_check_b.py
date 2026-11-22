"""M68: is the branch locus B (non-reduced fibres with vdim 536) a cone?  For the first 4 non-reduced points of the map
of h0 = 1 mod 47 (plane_map_p47.jsonl), vdim and eliminant degree / squarefreeness along lam P, lam = 1, 2, 3, 5, 46.
usage: python swarm/M68/prior/scaling_check_b.py WORKDIR
Last updated 2026-11-22 11:12 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
W = sys.argv[1]
p = 47
pts = [tuple(r['pt']) for r in map(json.loads, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
       'plane_map_p47.jsonl'))) if r['kind'] == 'nonred'][:4]
for pt in pts:
    out = []
    for lam in (1, 2, 3, 5, 46):
        q = tuple(lam * v % p for v in pt)
        F = L.spec(q, p)
        vd = L.vdim(F, p, W, 'sb')
        el = L.parse_elim(L.eliminant(F, p, W, 'sb', [3, 5, 7, 11, 13])[0], p)
        st = (el[0], L.pattern(el[1], p)[1]) if el and el[0] != 'form' else None
        out.append((lam, vd, st))
    print('P = %s (lam, vdim, (eliminant degree, squarefree)): %s' % (pt, out), flush=True)
