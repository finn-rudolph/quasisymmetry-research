"""Route 2: pages from hand-written Lean lines (QS/Data and numeric lines left out).

Every module goes to the first row of estimate.ROWS (paper order) whose proof
imports it without passing through another statement's proof. Lines per page
come from statements whose written proof is complete step by step (CAL)."""
import sys, collections, re
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lean_lines as L, estimate as E
out, _ = E.run()
order = []
for r, raw, net, stat, lo, c, hi, ns in out: order += [(n, r[2], r[0], r[1]) for n in ns]
# rows without a companion of their own
seen = set(); lines = collections.Counter(); nmod = collections.Counter()
for n, num, st, g in order:
    if n in seen: continue
    for x in L.closure('QS.Proofs.' + n, stop=lambda y: y in L.pm):
        if x in seen or (x in L.pm and x != 'QS.Proofs.' + n) or x.split('.')[1] not in ('Proofs', 'Lib'): continue
        seen.add(x); gen, code, num_, com = L.info[x]
        if not gen: lines[num] += code; nmod[num] += 1
    seen.add(n)
rows = collections.OrderedDict()
for r, raw, net, stat, lo, c, hi, ns in out: rows[r[2]] = (r, lo, c, hi) if r[2] != '-' else rows.get(r[2], (r, lo, c, hi))
# move 23K out of 29' : its modules carry the name QuarticRigidity
k = sum(L.info[x][1] for x in L.info if re.search(r'QuarticRigidity', x) and not L.info[x][0] and x.split('.')[1] in ('Proofs', 'Lib'))
lines['23K'] = k; lines['29′'] = max(0, lines['29′'] - k)
# calibration: pages of texts that write out every step (trimmed of Lean remarks)
ALG = {'19π': 7.0, '23K': 3.1}                                        # polynomial and pole arguments
GEO = {'B4.1': 4.5, 'B4.4': 1.7, 'B4.5 J': 9.0, 'B4.5': 27.0, '05': 2.1}   # geometry and estimates
ALGROWS = {'10', '13', '14', '15', '20', '21', '22', '23K', '24', '25E, 25C', '25F', '26C', '26′', '27', '28', '19π', '23F, 23H', '29′'}
rate = lambda c: sum(lines[x] for x in c) / sum(c.values())
if __name__ == '__main__':
    for c in (ALG, GEO):
        for x, p in c.items(): print('calibration %-7s %6d lines %5.1f pages %5.0f lines/page' % (x, lines[x], p, lines[x] / p))
        print('   rate %.0f' % rate(c))
    ra, rg = rate(ALG), rate(GEO)
    t = collections.defaultdict(lambda: [0, 0, 0, 0]); g = collections.OrderedDict()
    for x, (r, lo, c, hi) in rows.items():
        if x == '-': continue
        p2 = lines[x] / (ra if x in ALGROWS else rg)
        print('%d %-8s %-45s %6d lines  route 2 %5.0f  route 1 %5.0f' % (r[0], x, r[3][:45], lines[x], p2, c))
        for k in (t[r[0]], g.setdefault((r[0], r[1]), [0, 0, 0, 0])): k[0] += lines[x]; k[1] += p2; k[2] += c; k[3] += lines[x] / rate({**ALG, **GEO})
    for k, v in list(g.items()) + [('STEP %d' % s, v) for s, v in t.items()]: print(k, '%d lines, route 2 %.0f pages (one common rate %.0f), route 1 %.0f' % (v[0], v[1], v[3], v[2]))
