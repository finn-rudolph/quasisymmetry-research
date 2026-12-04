"""M141: positive control for EngineHel's level-5 rows (helical_level5.py): at Killing points (killing_pts.py, mod q)
the helix is the single point x = 0 with C = 0, so the conditions are the x^0 coefficients. Levels <= 4 must vanish
and the level-5 rows, affine in (e40, e22, e04, j4, pp2, e31, e13), must be consistent.
Usage: helical_killctl.py q points.json"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
q, f = int(sys.argv[1]), sys.argv[2]
sys.argv = ['x', '--no-msolve', '--free-e31-e13']
exec(open(HERE / 'helical_level5.py').read().split('# control at the helical_points.py points')[0])
pts = json.load(open(f))['survivors']
zn = ['e40', 'e22', 'e04', 'j4', 'pp2', 'e31', 'e13']
for pt in pts:
    val = {'k0': pt['k0'], 'L': pow(pt['k0'], -1, q), 'nu': pt['nu'], 'nui': pow(pt['nu'], -1, q), 'T0': pt['T0'],
           'x': 0}
    for k in ('b20', 'b02', 'c30', 'c12', 'j2', 'I2', 'pp', 'I4'):
        val[k] = pt[k]
    Cv = (val['nu'] ** 2 - val['nu'] ** 2 * pow(val['L'], 4, q) + 2 * val['T0'] * val['nu'] * val['L'] ** 2) % q

    def row(e):
        r = [0] * (len(zn) + 1)
        for m, c in e.to_dict().items():
            if m[ix]:
                continue
            t = int(c.p) * pow(int(c.q), -1, q) % q
            zi = len(zn)
            for i, ex in enumerate(m):
                if ex:
                    nm = E.names[i]
                    if nm in zn:
                        zi = zn.index(nm)
                    else:
                        t = t * pow(val[nm], ex, q) % q
            r[zi] = (r[zi] + t) % q
        return r
    l4 = [row(conds[k])[-1] for k in ('Q2', 'C3', 'Q3')]
    rows = [row(conds[k]) for k in ('C42', 'C43', 'Q4')]
    rA, rM = rank_mod([r[:-1] for r in rows], q), rank_mod(rows, q)
    print('Killing point mod %d (C = %d): levels <= 4 at x = 0: %s; level 5: rank %d, augmented %d -> %s'
          % (q, Cv, l4, rA, rM, 'PASS' if rA == rM else 'FAIL'), flush=True)
