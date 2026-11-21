"""M61: coverage check for split charts on a line (knowledge K59): is the split factor L' printed by a chart built on a
line equal (up to a non-zero constant) to the plane chart's L' restricted to that line? Reads the CHART JSON lines
that chart61.py prints (one for the plane chart, one or more for line charts; E0 must be c4 in each) and compares,
mod p, the polynomials parsed from their "L" fields after substituting the line into the plane's L'.
Line charts: --spec h0=1 (g0 free, named g0), --spec g0=6 (h0 free, named h0), --line a,b,c,d ((h0, g0) = (a + b t,
c + d t), t named h0).
Last updated 2026-11-21 10:05 by M61 (Claude Opus 5.5)
usage: python swarm/M61/lcheck.py FILE_WITH_CHART_LINES ...   (prints one verdict line per line chart)"""
import json, sys
import sympy as sp

h0, g0, s1v, nr2 = sp.symbols('h0 g0 s1v nr2')
charts = []
for path in sys.argv[1:]:
    for line in open(path):
        if line.startswith('CHART '):
            charts.append(json.loads(line[6:]))
planes = [c for c in charts if c['spec'] == 'plane' and not c.get('line')]
assert planes, 'no plane chart line'
ok_all = True
for c in charts:
    if c in planes:
        continue
    p = c['p']
    pl = [q for q in planes if q['p'] == p]
    assert pl, 'no plane chart at p = %d' % p
    Lp = sp.Poly(sp.sympify(pl[0]['L'].replace('^', '**')), h0, g0, s1v, nr2, modulus=p)
    if c.get('line'):
        a, b, cc, d = [int(x) % p for x in c['line'].split(',')]
        sub = {h0: a + b * h0, g0: cc + d * h0}      # t is stored in the slot of h0
        gens = (h0, s1v, nr2)
    else:
        k, v = c['spec'].split('=')
        sub = {sp.Symbol(k): int(v)}
        gens = (g0, s1v, nr2) if k == 'h0' else (h0, s1v, nr2)
    R = sp.Poly(sp.expand(Lp.as_expr().subs(sub, simultaneous=True)), *gens, modulus=p)
    Ll = sp.Poly(sp.sympify(c['L'].replace('^', '**')), *gens, modulus=p)
    # proportional?  compare after making both monic in the same order
    same = (R.monic() - Ll.monic()).is_zero if not R.is_zero else False
    ok = same and c['E0'] == 'c4' and pl[0]['E0'] == 'c4'
    ok_all &= ok
    print('LCHECK p=%d spec=%s line=%s chart=%s E0=%s (plane E0=%s): L\'(line chart) %s plane L\' restricted -> %s'
          % (p, c['spec'], c.get('line') or '-', c['chart'], c['E0'], pl[0]['E0'], '==' if same else '!=',
             'SAME SPLIT' if ok else 'DIFFERENT SPLIT'))
print('LCHECK ALL', 'OK' if ok_all else 'FAIL')
