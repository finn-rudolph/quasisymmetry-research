# Last updated 2026-11-23 20:45 by the checkpoint reviewer of M83 (Claude Opus 5.5)
"""Checkpoint 1 of M83: the reconstructed rows (scratch/rows_Q_w23111_K3.json, three top (2,3,1,1,1)-pieces over Q[t])
against the generator's rows at primes used neither for the reconstruction nor for its validation.
usage: rows_fresh.py JSON_q [JSON_q ...]   (JSONs written by swarm/M72/prior/chart72.py --chart N --ratio 1
       --stage 10 --p q --line 0,1,6,0 --json ...)"""
import json, sys
from fractions import Fraction
R = json.load(open('swarm/M83/scratch/rows_Q_w23111_K3.json')); w = R['w']; K = R['K']
for path in sys.argv[1:]:
    S = json.load(open(path)); q = S['source']['p']
    rows = [p for p in S['polys'] if p['label'] != 'inv']
    assert [p['label'] for p in rows] == [r['label'] for r in R['rows']]
    bad = nterms = Dbad = 0
    for p, r in zip(rows, R['rows']):
        d = {}
        for k, e, c in p['terms']:
            key = (int(k),) + tuple(e[:5]); d[key] = (d.get(key, 0) + int(c)) % q
        d = {kk: v for kk, v in d.items() if v}
        D = max(sum(a * b for a, b in zip(w, kk[1:])) for kk in d)
        Dbad += D != r['D']
        top = {kk: v for kk, v in d.items() if D - sum(a * b for a, b in zip(w, kk[1:])) < K}
        rq = {}
        for k, e, co in r['terms']:
            f = Fraction(co); rq[(k,) + tuple(e)] = f.numerator * pow(f.denominator, -1, q) % q
        rq = {kk: v for kk, v in rq.items() if v}
        nterms += len(top); bad += rq != top
    print('q = %d: rows %d, w-degree mismatches %d, rows whose three top pieces differ from the reconstruction mod q: %d (terms compared %d)' % (q, len(rows), Dbad, bad, nterms))
