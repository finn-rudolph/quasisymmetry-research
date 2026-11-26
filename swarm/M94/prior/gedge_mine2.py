"""M94 prior-art check, first test (a2): split the g -> 0 stretches of M81/ARCS by whether the E_T point stays
bounded, and decompose the cross-sectional g^2/|h| fit of U28 (numerical, float64 data of the cluster file).

usage: gedge_mine2.py ARCS.jsonl > out.txt
"""
import sys, json, math
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from gedge_mine import pts_of, stretches, describe, FLOOR


def main():
    fn = sys.argv[1]
    G = []
    pts = []          # (log|g|, log|s|, log|h|, log|p|, log maxabs, log N, log rho_i...)
    with open(fn) as f:
        for line in f:
            try:
                r = json.loads(line)
            except Exception:
                continue
            for dn in ('plus', 'minus'):
                a = r.get(dn)
                if not a or 'keep' not in a:
                    continue
                P = pts_of(a)
                for p in P:
                    rho = p.get('rho')
                    if not rho or any(not x for x in rho) or not p.get('N'):   # rho_i is signed
                        continue
                    if min(abs(p['g']), abs(p['s']), abs(p['h'])) <= 0:
                        continue
                    pn = max(abs(p['h']), abs(p['g']), abs(p['s']))
                    pts.append([math.log10(abs(p['g'])), math.log10(abs(p['s'])), math.log10(abs(p['h'])),
                                math.log10(pn), math.log10(max(p['maxabs'], 1e-300)), math.log10(p['N'])]
                               + [math.log10(abs(x)) for x in rho])
                for seg in stretches(P, 'g', ('s', 'h')):
                    d = describe(seg, 'g')
                    d['arc'] = '%d %s' % (r['index'], dn)
                    # rescaled rows rho_i / |g| over the last points above the floor: spread in log10
                    resc = [[] for _ in range(5)]
                    for p in seg:
                        rho = p.get('rho')
                        if rho:
                            for i in range(5):
                                if rho[i] and math.log10(abs(rho[i])) > FLOOR:
                                    resc[i].append(math.log10(abs(rho[i])) - math.log10(abs(p['g'])))
                    d['resc_spread_last4'] = [float(np.ptp(x[-4:])) if len(x) >= 4 else None for x in resc]
                    G.append(d)
    A = np.array(pts)
    print('# file', fn, '; kept points with all five rows non-zero:', len(A))
    # 1. the g -> 0 stretches split by boundedness of the E_T point
    bnd = [d for d in G if d['end_X'] < 1e3 and d.get('sl_X') and d['sl_X'][0] > -0.5]
    esc = [d for d in G if d not in bnd]
    for name, L in (('bounded E_T point (|X| < 1e3 at the end, d log|X|/d log|g| > -0.5)', bnd),
                    ('E_T point growing or large', esc)):
        print('\n## g -> 0 stretches, %s: %d' % (name, len(L)))
        for c in ['s', 'h', 'v', 'X', 'row0', 'row1', 'row2', 'row3', 'row4', 'N']:
            vals = [d['sl_' + c][0] for d in L if d.get('sl_' + c)]
            if vals:
                q = np.percentile(vals, [10, 25, 50, 75, 90])
                print('  slope %-5s median %5.2f  [10..90%%: %5.2f %5.2f | %5.2f %5.2f]  (%d stretches)'
                      % (c, q[2], q[0], q[1], q[3], q[4], len(vals)))
        sp = [d['resc_spread_last4'] for d in L]
        for i in range(5):
            v = [x[i] for x in sp if x[i] is not None]
            if v:
                print('  row%d: spread of log10(rho/|g|) over the last 4 resolved points: median %.2f (%d)'
                      % (i, float(np.median(v)), len(v)))
    # 2. cross-section: reproduce U28's fit, then per row, then in dilation form
    lg, ls, lh, lp, lX, lN = A[:, 0], A[:, 1], A[:, 2], A[:, 3], A[:, 4], A[:, 5]
    ok = lN > FLOOR

    def fit(cols, y, mask, names):
        M = np.vstack([c[mask] for c in cols] + [np.ones(mask.sum())]).T
        c, *_ = np.linalg.lstsq(M, y[mask], rcond=None)
        res = y[mask] - M @ c
        return '  '.join('%s %+.2f' % (n, v) for n, v in zip(names + ['const'], c)) + '  (sd %.2f, n %d)' % (
            res.std(), mask.sum())
    print('\n## cross-sectional fits of log10 N (points with N above 1e%.1f)' % FLOOR)
    print('  all:            ', fit([lg, ls, lh], lN, ok, ['lg', 'ls', 'lh']))
    print('  dilation form:  ', fit([lp, lg - lp, ls - lp, lh - lp], lN, ok, ['l|p|', 'l(g/p)', 'l(s/p)', 'l(h/p)']))
    print('  with log|X|:    ', fit([lg, ls, lh, lX], lN, ok, ['lg', 'ls', 'lh', 'lX']))
    for i in range(5):
        y = A[:, 6 + i]
        m = y > FLOOR
        print('  row%d:          ' % i, fit([lg, ls, lh], y, m, ['lg', 'ls', 'lh']))
    # 3. median log N on a grid of log|g| and log|p|
    print('\n## median log10 N by decade of |g| (rows) and of |p| = max(|h|,|g|,|s|) (columns); count in ()')
    gb = np.arange(-4, 3)
    pb = np.arange(-1, 3)
    print('  |g| \\ |p|   ' + ''.join('   1e%+d..     ' % b for b in pb))
    for b in gb:
        row = '  1e%+d..   ' % b
        for c in pb:
            m = ok & (lg >= b) & (lg < b + 1) & (lp >= c) & (lp < c + 1)
            row += ('  %6.2f (%5d)' % (np.median(lN[m]), m.sum())) if m.sum() >= 20 else '       -       '
        print(row)
    print('\n## median log10 N by decade of |g| (rows) and of |X| (E_T point size; columns)')
    xb = np.arange(-1, 9, 2)
    print('  |g| \\ |X|   ' + ''.join('   1e%+d..     ' % b for b in xb))
    for b in gb:
        row = '  1e%+d..   ' % b
        for c in xb:
            m = ok & (lg >= b) & (lg < b + 1) & (lX >= c) & (lX < c + 2)
            row += ('  %6.2f (%5d)' % (np.median(lN[m]), m.sum())) if m.sum() >= 20 else '       -       '
        print(row)


if __name__ == '__main__':
    main()
