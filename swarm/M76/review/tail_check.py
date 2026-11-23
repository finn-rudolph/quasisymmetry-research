# Last updated 2026-11-23 09:57 by the referee of M76 (Claude Opus 5.5)
"""Referee check of the h0 = 0 tail (theorem.md Sec. 0): in qexp's raw J (swarm/X41/prior/runs/J_L11.json.gz) at
h0 = 0, every row satisfies -8 * col(s7v) + col(ni8) = 0 as a polynomial in (g0, a2..a8); control: with -7 the
identity fails. Also prints which rows contain ni8 at h0 = 0 (they must be pivot rows of X41's h0 = 0 reduction)."""
import gzip, json
from fractions import Fraction
J = json.loads(gzip.open('swarm/X41/prior/runs/J_L11.json.gz').read())
names = J['names']; ih = names.index('h0')
def col_at_h0(orig, c):
    out = {}
    for pw, co in orig.get(c, {}).items():
        ee = tuple(map(int, pw.split(',')))
        if ee[ih]: continue
        out[ee] = out.get(ee, 0) + Fraction(co)
    return out
for lam in (-8, -7):
    bad = 0
    for st, lab, orig in J['rows']:
        a = col_at_h0(orig, 's7v'); b = col_at_h0(orig, 'ni8')
        if any(lam * a.get(m, 0) + b.get(m, 0) for m in set(a) | set(b)): bad += 1
    print('lambda = %d: rows of J (of %d) where lambda*col(s7v) + col(ni8) != 0 at h0 = 0: %d' % (lam, len(J['rows']), bad))
d = json.loads(gzip.open('swarm/X41/runs/guard11_hzero.json.gz').read())
rows_ni8 = [lab for st, lab, orig in J['rows'] if col_at_h0(orig, 'ni8')]
piv_labs = [p[1]['lab'] for p in d['pivots']]
print('rows of J with ni8 at h0 = 0: %s (each also contains s7v, with col(ni8) = 8 col(s7v))' % rows_ni8)
pv = [(p[0], p[1]['lab'], 'ni8' in p[1]['r']) for p in d['pivots']]
print('X41 hzero pivot rows containing ni8 (pivot normal, label): %s' % [(n, l) for n, l, h in pv if h])
print('ni8 in some residual row of X41 hzero: %s' % any('ni8' in r['r'] for r in d['residual']))
