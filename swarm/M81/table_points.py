"""M81: per-point table of points.py's output (later files replace records of the same index).
usage: table_points.py POINTS.jsonl [REDO.jsonl ...] > table.txt"""
import sys, json
Rd = {}
src = {}
for k, f in enumerate(sys.argv[1:]):
    for l in open(f):
        r = json.loads(l)
        Rd[r['index']] = r
        src[r['index']] = k
print('# M81 item 1: stage 10 at the certified real points of E_T over h = 1 (points.py; %s)' % ' '.join(sys.argv[1:]))
print('# columns: union index, D_ell sign of g (g - 4 + 4 s), g, s (the certified box midpoint, about 20 digits), PREC of the run,')
print('#   CORE10 X radius 2^-rho, match digits min(-log10 |nr2 - q/2|/|q/2|, -log10 |ni2 + r/2|/|r/2|),')
print('#   certified signs of core[8], core[5], core[9], core[6], core[17] on X x P, and log10 |row| / f_abs of each')
for i in sorted(Rd):
    r = Rd[i]
    if not r.get('et_pass'):
        print('%6d  E_T certificate failed (not one of the 1127)' % i)
        continue
    import math
    md = min(-math.log10(max(r['match_nr2'], 1e-300)), -math.log10(max(r['match_ni2'], 1e-300)))
    print('%6d %s %24s %24s %4d %3d %4.0f  %s  %s' % (i, r['dell'], r['g40'][:23], r['s40'][:23],
          1000 if src[i] > 0 else 400, r['c10_rhoX'], md, r['signs'], ' '.join('%7.2f' % x['log10rel'] for x in r['rows'])))
