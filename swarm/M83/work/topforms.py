# Last updated 2026-11-23 18:45 by M83 (Claude Fable 5.2)
"""M83: w-top forms of the chart-N rows on a line, with t symbolic.
For weights w on (a2v, a3v, s1v, nr2, nr3, zt): each row f = sum_k f_k (weighted pieces, D = max weight); prints for
every row the weighted degree D, the number of terms of the top form, of the next pieces, and the t-content.
usage: topforms.py SYS.json P w_a2v,..,w_zt [nsub]"""
import sys, json
from collections import defaultdict
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]
nsub = int(sys.argv[4]) if len(sys.argv) > 4 else 3
names = S['vars']
def pieces(terms):
    d = defaultdict(dict)
    for k, e, c in terms:
        wd = sum(a * b for a, b in zip(w, e))
        key = (int(k), tuple(e))
        d[wd][key] = (d[wd].get(key, 0) + int(c)) % P
    return {wd: {k: v for k, v in dd.items() if v} for wd, dd in d.items()}
for p_ in S['polys']:
    pc = pieces(p_['terms']); ds = sorted([x for x in pc if pc[x]], reverse=True)
    D = ds[0]
    out = []
    for x in ds[:nsub]:
        mons = set(e for _, e in pc[x]); tdeg = [k for k, _ in pc[x]]
        out.append('deg %d: %d monomials, t-deg %d..%d' % (x, len(mons), min(tdeg), max(tdeg)))
    print(p_['label'], '| D =', D, '|', ' ; '.join(out))
    if len(set(e for _, e in pc[D])) <= 6:
        for e in sorted(set(e for _, e in pc[D])):
            print('      top monomial', ''.join('%s^%d ' % (n, a) for n, a in zip(names, e) if a))
