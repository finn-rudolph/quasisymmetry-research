"""M94 prior-art check, first test (a): what the existing E_T(R) arcs (M81/ARCS, float64) say about the edge g -> 0.

For every half-arc of the cluster file (or M81's local file) find the stretches on which |g| falls by at least
1.5 decades to below G_END while |s| and |h| stay above 0.05 (a pure g -> 0 approach), and record along the stretch
the slopes d log10 Q / d log10 |g| of Q = |s|, |h|, |v|, |X| (maxabs, the kernel-form point), |q + 4hs| and of each
normalised row |rho_i| (only where rho_i is above the float64 floor 1e-13.5), by least squares over the kept points.
Also the same for stretches with s -> 0 and h -> 0 (for comparison). Numerical (float64 data).

usage: gedge_mine.py ARCS.jsonl > out.txt
"""
import sys, json, math
import numpy as np

FLOOR = -13.5
G_END = 0.02
names = ['core[8]', 'core[5]', 'core[9]', 'core[6]', 'core[17]']


def pts_of(a):
    P = [k for k in a.get('keep', []) if 'h' in k and 'g' in k and 's' in k and 'v' in k]
    L = a.get('last')
    if L and all(c in L for c in ('h', 'g', 's', 'v', 'step')) and (not P or L['step'] > P[-1].get('step', -1)):
        P.append(L)
    for p in P:
        p.setdefault('step', -1)
        p.setdefault('maxabs', float('nan'))
    return P


def slope(x, y):
    x = np.asarray(x); y = np.asarray(y)
    if len(x) < 3 or np.ptp(x) < 0.5:
        return None
    A = np.vstack([x, np.ones_like(x)]).T
    c, res, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - A @ c
    return float(c[0]), float(np.sqrt(np.mean(r ** 2)))


def stretches(P, key, other):
    """maximal runs, ending at the run's minimum of |key|, over which |key| decreases (allowing 10% noise) from
    >= 30x its end value; with |other| > 0.05 for the given other keys"""
    out = []
    if len(P) < 4:
        return out
    v = np.array([abs(p[key]) for p in P])
    i_min = int(np.argmin(v))
    for end in {i_min, len(P) - 1}:
        if v[end] > G_END:
            continue
        j = end
        while j > 0 and v[j - 1] >= 0.9 * v[j]:
            j -= 1
        seg = P[j:end + 1]
        if v[j] / max(v[end], 1e-300) < 30:
            continue
        if any(min(abs(p[o]) for p in seg) < 0.05 for o in other):
            continue
        out.append(seg)
    return out


def describe(seg, key):
    lk = [math.log10(abs(p[key])) for p in seg]
    rec = dict(n=len(seg), key_from=seg[0][key], key_to=seg[-1][key], h_end=seg[-1]['h'], g_end=seg[-1]['g'],
               s_end=seg[-1]['s'], step_end=seg[-1]['step'])
    for nm, f in [('s', lambda p: abs(p['s'])), ('h', lambda p: abs(p['h'])), ('g', lambda p: abs(p['g'])),
                  ('v', lambda p: math.hypot(*p['v'])), ('X', lambda p: p['maxabs']),
                  ('v1', lambda p: abs(p['v'][0])), ('v2', lambda p: abs(p['v'][1]))]:
        if nm == key:
            continue
        ys = [math.log10(max(f(p), 1e-300)) for p in seg]
        rec['sl_' + nm] = slope(lk, ys)
        rec['end_' + nm] = f(seg[-1])
    for i in range(5):
        xs, ys = [], []
        for p, l in zip(seg, lk):
            r = p.get('rho')
            if r and r[i] and math.log10(abs(r[i])) > FLOOR:      # rho_i is signed
                xs.append(l); ys.append(math.log10(abs(r[i])))
        rec['sl_row%d' % i] = slope(xs, ys)
        rec['nrow%d' % i] = len(xs)
    xs, ys = [], []
    for p, l in zip(seg, lk):
        if p.get('N') and math.log10(p['N']) > FLOOR:
            xs.append(l); ys.append(math.log10(p['N']))
    rec['sl_N'] = slope(xs, ys)
    return rec


def main():
    fn = sys.argv[1]
    res = {'g': [], 's': [], 'h': []}
    ends = {}
    nl = 0
    with open(fn) as f:
        for line in f:
            try:
                r = json.loads(line)
            except Exception:
                continue
            nl += 1
            for dn in ('plus', 'minus'):
                a = r.get(dn)
                if not a or 'keep' not in a:
                    continue
                ends[a['end']] = ends.get(a['end'], 0) + 1
                P = pts_of(a)
                for key, other in (('g', ('s', 'h')), ('s', ('g', 'h')), ('h', ('g', 's'))):
                    for seg in stretches(P, key, other):
                        d = describe(seg, key)
                        d['arc'] = '%d %s' % (r['index'], dn)
                        d['end'] = a['end']
                        res[key].append(d)
    print('# file', fn, 'lines', nl, 'ends', ends)
    for key in ('g', 's', 'h'):
        L = res[key]
        print('\n## stretches with |%s| -> < %.2g (falling >= 30x), the other two of g, s, h above 0.05: %d'
              % (key, G_END, len(L)))
        if not L:
            continue
        cols = [c for c in ('s', 'h', 'g', 'v', 'v1', 'v2', 'X') if c != key] + ['row%d' % i for i in range(5)] + ['N']
        print('# median [25%%, 75%%] of slopes d log Q / d log |%s| (count)' % key)
        for c in cols:
            vals = [d['sl_' + c][0] for d in L if d.get('sl_' + c)]
            if vals:
                q = np.percentile(vals, [25, 50, 75])
                print('  %-6s %6.2f [%6.2f, %6.2f]  (%d)' % (c, q[1], q[0], q[2], len(vals)))
        print('# per stretch: arc, end, n, |%s| from -> to, (h, g, s) at the end, |v|, |X| at end; slopes s h v X rows N'
              % key)
        L.sort(key=lambda d: abs(d['key_to']))
        for d in L[:60]:
            sl = lambda c: ('%5.2f' % d['sl_' + c][0]) if d.get('sl_' + c) else '  -  '
            print('  %-14s %-9s n=%3d %8.1e->%8.1e (%7.3f %9.2e %8.3f) |v| %8.1e |X| %8.1e | %s %s %s %s | %s %s %s %s %s | N %s'
                  % (d['arc'], d['end'], d['n'], d['key_from'], d['key_to'], d['h_end'], d['g_end'], d['s_end'],
                     d['end_v'] if 'end_v' in d else float('nan'), d['end_X'],
                     sl('s') if key != 's' else sl('g'), sl('h') if key != 'h' else sl('g'), sl('v'), sl('X'),
                     sl('row0'), sl('row1'), sl('row2'), sl('row3'), sl('row4'), sl('N')))


if __name__ == '__main__':
    main()
