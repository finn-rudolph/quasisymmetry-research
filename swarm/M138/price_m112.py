"""M138: Macaulay sizes of (i) in M112's presentation (M120's raw_i_m6.json: 29 stage-15 equations, 20 unknowns,
parameters a, b, g kept, kappa-homogenised by maccert.line_generators('univ')): columns and rows per parity (half of
both) at D, for the universal problem (a, b, g, kappa) and for a generic plane (one parameter fewer).  Counting
only (generating functions), no matrix.  usage: price_m112.py [Dmin Dmax]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'M120' / 'lane'))
import maccert
maccert.RAW = Path(__file__).resolve().parents[1] / 'M120' / 'lane' / 'raw_i_m6.json'
D1, D2 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (18, 24)
names, w, odd, gens = maccert.line_generators('univ')
tops = [sum(a * b for a, b in zip(w, next(iter(g)))) for g in gens]
print('%d variables %s, %d generators, weighted degrees %s' % (len(names), names, len(gens), sorted(tops)))
for label, ww in (('universal', w), ('plane', [x for n, x in zip(names, w) if n != 'a'])):
    cnt = [1] + [0] * D2
    for wi in ww:
        for x in range(wi, D2 + 1):
            cnt[x] += cnt[x - wi]
    for D in range(D1, D2 + 1):
        rows = sum(cnt[D - t] for t in tops if t <= D)
        print('%-9s D %d: per parity ~ columns %8d rows %8d; rows x cols x 4 B %7.0f GB; rows^2 x 4 B %7.0f GB'
              % (label, D, cnt[D] // 2, rows // 2, rows / 2 * cnt[D] / 2 * 4 / 2**30, (rows / 2) ** 2 * 4 / 2**30))
