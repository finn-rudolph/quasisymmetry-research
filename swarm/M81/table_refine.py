"""M81: table of refine.py's records.  usage: table_refine.py scratch/refine.jsonl > refine.txt"""
import sys, json
print('# M81 item 3: refine.py records (%s). Per refined arc point: start, direction, h* (dyadic), g, s (float64 of the' % sys.argv[1])
print('# certified box midpoint), D_ell sign on the box, E_T Krawczyk, CORE10 X radius 2^-rho, match digits, certified')
print('# signs of core[8], core[5], core[9], core[6], core[17] on X x P, log10 |row| / f_abs; float64 arc value log10 N')
import math
for l in open(sys.argv[1]):
    o = json.loads(l)
    md = min(-math.log10(max(o.get('match_nr2', 1), 1e-300)), -math.log10(max(o.get('match_ni2', 1), 1e-300)))
    rows = ' '.join('%7.2f' % r['log10rel'] for r in o.get('rows', []))
    an = o.get('arc_rec', {}).get('N')
    print('%6d %-5s h*=%.16f g=%+.12f s=%+.12f %s ET %s rho %s match %4.0f  %s  %s  excluded %s%s' % (
        o['index'], o['direction'], o['h'], o['g'], o['s'], o.get('dell'), 'PASS' if o.get('et_pass') else 'FAIL',
        o.get('c10_rhoX'), md, o.get('signs'), rows, o.get('excluded'),
        '' if an is None else '  (arc float64 log10 N %.2f)' % math.log10(an)))
