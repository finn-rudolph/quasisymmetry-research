"""M64 prior-art check: 2x2 minors of the (a_(w-3), ni_(w-3)) columns on the raw stage-w rows of M31's (AX)(i) export,
and the same columns at s0 = 0 (where the a column vanishes). usage: swarm/sw run M64 swarm/M64/prior/minors.py
Written 2026-11-21 by the brief writer of M64 (Claude Opus 5.5)."""
import sys, os, itertools
sys.path.insert(0, os.path.join('swarm', 'M31'))
import qexp
E = qexp.QEng(10, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
ix = E.ix
def fac(c):
    co, fs = c.factor()
    return ' * '.join([str(co)] + ['(%s)^%d' % (b, e) if e > 1 else '(%s)' % b for b, e in fs])
for w in range(7, 11):
    n = w - 3
    a, ni = 'a%dv' % n, 'ni%d' % n
    rows = []
    for st, lab, f in E.conditions:
        if st != w:
            continue
        da, dn = f.degrees()[ix[a]], f.degrees()[ix[ni]]
        if da or dn:
            rows.append((lab, f.derivative(ix[a]) if da else E.zero, f.derivative(ix[ni]) if dn else E.zero))
    print('stage %d: rows with %s or %s: %s' % (w, a, ni, [r[0] for r in rows]))
    for (l1, a1, n1), (l2, a2, n2) in itertools.combinations(rows, 2):
        m = a1 * n2 - a2 * n1
        print('   minor %s,%s: %s' % (l1, l2, fac(m) if not m.is_zero() else '0'))
    # s0 = 0: substitute
    g = E.gen
    for lab, ca, cn in rows:
        cn0 = cn.compose(*[g[nm] if nm != 's0' else E.zero for nm in E.names])
        ca0 = ca.compose(*[g[nm] if nm != 's0' else E.zero for nm in E.names])
        print('   s0=0 %s: a-coef %s, ni-coef %s' % (lab, fac(ca0) if not ca0.is_zero() else '0', fac(cn0) if not cn0.is_zero() else '0'))
