"""M68: is the escape locus (vdim < 536) a cone, and is the non-reduced locus one?  vdim and eliminant degree along
the ray lam * P for the escape points and the non-reduced point found mod 1009 in frob_p1009.jsonl.
Last updated 2026-11-22 10:58 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m68lib as L
W = sys.argv[1]
p = 1009
for pt in [(1000, 227, 48), (270, 289, 5), (188, 436, 917), (632, 45, 269)]:
    out = []
    for lam in [1, 2, 3, 5, 7, 11, 500, 1008]:
        q = tuple(lam * v % p for v in pt)
        F = L.spec(q, p)
        vd = L.vdim(F, p, W, 'sc')
        el = L.parse_elim(L.eliminant(F, p, W, 'sc', [3, 5, 7, 11, 13])[0], p)
        out.append((lam, vd, el[0] if el and el[0] != 'form' else None))
    print('P =', pt, ' (lam, vdim, eliminant degree):', out, flush=True)
