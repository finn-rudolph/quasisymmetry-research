# Last updated 2026-11-23 03:13 by M75 (Claude Fable 5.2)
"""DISPLAY ONLY, NOT EVIDENCE: this script removes polynomial contents of the rows WITHOUT recording them, so its
rows are consequences of the system only off the removed factors. Use macelim.py (which records them) for any
statement. Kept because it shows the shape of the echelon form (pivots, supports).

M75 route 1: fraction-free row echelon form of the linearised matrix N(r, z, A2) of mac.py (rows of stage <= Lmax;
columns = monomials in A3.. times U_m), eliminating the HIGHEST monomials first. Every resulting row is a
Q[r, z, A2]-combination of the reduced rows, i.e. an element of the ideal of the v_s0 = 0 kernel system (bilinear form
in the monomial unknowns). Prints, for each echelon row, its pivot (factored), its support and the sizes; usage: macred.py Lmax"""
import sys, json, time
sys.path.insert(0, 'swarm/M75')
import mac, m75lib
S = m75lib.SNAMES
Lmax = int(sys.argv[1])
c3, order, N = mac.build(Lmax)
name = lambda k: '%s*U%d' % ('*'.join('%s^%d' % (S[3 + i], e) for i, e in enumerate(k[0]) if e) or '1', k[1] + 1)
rows = [dict(row) for st, lab, row in N]
def clean(row):
    row = {k: f for k, f in row.items() if not f.is_zero()}
    if not row: return row
    vals = list(row.values()); g = vals[0]
    for f in vals[1:]:
        g = g.gcd(f)
        if g.is_constant(): break
    if not g.is_constant(): row = {k: f / g for k, f in row.items()}
    return row
rows = [clean(r) for r in rows]
t0 = time.time(); ech = []
for col in reversed(order):
    cand = [(len(r[col]), r[col].total_degree(), i) for i, r in enumerate(rows) if col in r]
    if not cand: continue
    _, _, i = min(cand)
    prow = rows.pop(i); piv = prow[col]
    ech.append((col, prow))
    new = []
    for r in rows:
        if col in r:
            c = r[col]; g = piv.gcd(c); a, b = piv / g, c / g
            r = clean({k: a * r.get(k, 0 * piv) - b * prow.get(k, 0 * piv) for k in set(r) | set(prow) if k != col})
        if r: new.append(r)
    rows = new
print('Lmax=%d: %d columns, %d echelon rows, %d rows left over (must be 0); %.1fs' % (Lmax, len(order), len(ech), len(rows), time.time() - t0))
out = []
for col, prow in ech:
    cf, fac = prow[col].factor()
    sup = sorted(prow, key=order.index)
    print('pivot %-12s = %s | support %s | terms %s' % (name(col), ' * '.join('(%s)^%d' % (str(f)[:70], m) for f, m in fac) or str(cf),
          [name(k) for k in sup], [len(prow[k]) for k in sup]))
    out.append({name(k): str(f) for k, f in prow.items()})
