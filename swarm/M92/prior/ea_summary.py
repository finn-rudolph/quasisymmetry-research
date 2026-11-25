"""M92 prior-art check: summary of ea_limits.py runs (classification of where E_T's witness points go at s = 0).
Rule (on the last stage reached, float64): G0 if |g| < 1e-2 and s < 1e-2; EA-like if s < 2e-2, |q| > 1e-3 and
q/s > 10 (q stays away from 0 while s -> 0); Q0 if s < 1e-3 and q/s < 1e3 (q -> 0 with s); INF if |X| > 1e6;
otherwise OTHER (including tracker failures before s < 2e-2). Writes the EA-like indices for ea_newton0.py.
usage: ea_summary.py FILE.jsonl [...]
"""
import sys, json, collections
cnt = collections.Counter(); ea = []
for fn in sys.argv[1:]:
    for line in open(fn):
        r = json.loads(line)
        st = r['stages']
        a = st[-1] if st else r.get('last')
        if not a:
            cnt['FAIL'] += 1; continue
        g = abs(complex(*a['g']))
        if a['maxabs'] > 1e6:
            c = 'INF'
        elif g < 1e-2 and a['s'] < 1e-2:
            c = 'G0'
        elif a['s'] < 2e-2 and a['q'] > 1e-3 and a['qs'] > 10:
            c = 'EA-like'
        elif a['s'] < 1e-3 and a['qs'] < 1e3:
            c = 'Q0'
        else:
            c = 'OTHER'
        cnt[c] += 1
        if c == 'EA-like':
            ea.append((fn, r['index']))
print(dict(cnt), 'total', sum(cnt.values()))
for fn, i in ea:
    print('EA-like', fn, i)
