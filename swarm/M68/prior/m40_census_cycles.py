"""M68: second engine for the cycle types.  M40's census of the plane h = 1 mod 53 (`swarm/M40/runs/
census_planeI_h1_p53.jsonl`, M40's own model and engine, not CORE10) records at every point the Galois orbits of the
invariant stage-9 jets (degree, multiplicity).  At the points with 536 jets, all simple, the orbit degrees are the
Frobenius cycle type.  Same tests as frob_analyse.py (transitivity by subset sums, a prime cycle q with
268 < q <= 533, both signs); plus the rank-drop (det M = 0) points of M40's census, listed for the H-test.
usage: python swarm/M68/prior/m40_census_cycles.py
Last updated 2026-11-22 11:05 by the M68 prior-art checker (Claude Opus 5.5)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frob_analyse_lib import analyse
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
recs = [json.loads(l) for l in open(os.path.join(ROOT, 'swarm/M40/runs/census_planeI_h1_p53.jsonl'))]
use = []
for r in recs:
    c = r['charts']['i']
    if c['status'] == 'ok' and c['npts'] == 536 and all(o['mult'] == 1 for o in c['orbits']):
        pat = sorted((o['deg'] for o in c['orbits'] for _ in range(o['mult'])), reverse=True)
        if sum(pat) == 536:
            use.append({'pt': (r['h'], r['g'], r['s']), 'pattern': pat})
print('M40 census mod 53, plane h = 1: %d points, %d with 536 simple jets' % (len(recs), len(use)))
analyse(use, 536)
