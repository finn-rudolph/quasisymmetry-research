"""Referee of M81: do the five rows' signs at the certified real points follow simple factor signs?  For each row and
each product of the signs of g, s, g - 4 + 4s, q (= 2 nr2), r (= -2 ni2) (32 products, the empty one included): the
mean of sign(row) * sign(product) over the points (1 = always equal, -1 = always opposite, 0 = unrelated); and the
mean sign product of each pair of rows.  Also the g-fit of M81's N (log10 N against log10 |g|).  Points: the
certified ones of M81's points.jsonl (+ points_hp.jsonl); signs as certified there (equal to the referee's at all
points, ref81_all.txt).  usage: ref81_signs.py > ref81_signs.txt"""
import json, itertools
import numpy as np
R = {}
for f in ('swarm/M81/scratch/points.jsonl', 'swarm/M81/scratch/points_hp.jsonl'):
    for l in open(f):
        r = json.loads(l)
        R[r['index']] = r
rows = (8, 5, 9, 6, 17)
for D in '+-':
    P = [r for r in R.values() if r.get('excluded') and r['dell'] == D]
    S = np.array([[1 if c == '+' else -1 for c in r['signs']] for r in P])
    fac = {'g': np.sign([r['g'] for r in P]), 's': np.sign([r['s'] for r in P]),
           'g-4+4s': np.sign([r['g'] - 4 + 4 * r['s'] for r in P]), 'q': np.sign([r['nr2'] for r in P]),
           'r': -np.sign([r['ni2'] for r in P])}
    print('== D_ell sign %s: %d points' % (D, len(P)))
    for k, j in enumerate(rows):
        out = []
        for m in range(32):
            sg = np.ones(len(P)); names = []
            for i, (n, v) in enumerate(fac.items()):
                if m >> i & 1:
                    sg = sg * v; names.append(n)
            a = float(np.mean(S[:, k] * sg))
            out.append((abs(a), a, '*'.join(names) or '1'))
        out.sort(reverse=True)
        print('core[%d]: + at %d, - at %d; best agreement with a product of factor signs: %s' % (
            j, int((S[:, k] > 0).sum()), int((S[:, k] < 0).sum()), ', '.join('%s %.2f' % (n, a) for _, a, n in out[:3])))
    print('pairs of rows, mean sign product: ' + ', '.join('%d-%d %.2f' % (rows[i], rows[k], np.mean(S[:, i] * S[:, k]))
                                                           for i, k in itertools.combinations(range(5), 2)))
    print('sign patterns: %d distinct' % len({r['signs'] for r in P}))
    N = np.array([max(w['log10rel'] for w in r['rows']) for r in P])
    g = np.log10(np.abs([r['g'] for r in P]))
    c, *_ = np.linalg.lstsq(np.c_[np.ones_like(g), g], N, rcond=None)
    print('log10 N = %.2f + %.2f log10 |g| (residual std %.2f); per row slopes %s' % (
        c[0], c[1], float(np.std(N - c[0] - c[1] * g)),
        ' '.join('%.2f' % np.linalg.lstsq(np.c_[np.ones_like(g), g], np.array([r['rows'][k]['log10rel'] for r in P]), rcond=None)[0][1] for k in range(5))))
