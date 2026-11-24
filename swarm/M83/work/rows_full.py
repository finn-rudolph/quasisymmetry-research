# Last updated 2026-11-24 10:17 by M83 (Claude Fable 5.2)
"""M83 (extension): the exact rows over Q[t] of the line system (work/chart72Q.py --json) in the format that
trecon.py reads (one entry per row, all terms, five jet exponents; the inverse row is dropped). With it trecon.py
needs no reconstructed pieces: it truncates the full rows in the chart itself.
usage: rows_full.py EXACT.json OUT.json"""
import sys, json
S = json.load(open(sys.argv[1]))
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    assert all(e[5] == 0 for _, e, _ in p_['terms']), 'a row contains the inverse variable'
    rows.append({'label': p_['label'], 'terms': [[int(kk), list(e[:5]), str(c)] for kk, e, c in p_['terms']]})
json.dump({'w': None, 'K': None, 'source': S.get('source'), 'rows': rows}, open(sys.argv[2], 'w'))
print('rows_full.py: %d rows, %d terms -> %s' % (len(rows), sum(len(r['terms']) for r in rows), sys.argv[2]))
