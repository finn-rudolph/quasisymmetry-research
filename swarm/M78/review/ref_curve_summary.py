# Last updated 2026-11-23 08:59 by the referee of checks without a lane (Claude Opus 5.5)
# referee: summary of a complete `swarm/M78/prior/dominance_sym.py 11` log (curves, counts, special loci); the cubic
# and H are entered in a guessed chart (r = g0/h0, z = 1/h0) and are only indicative.
# usage: .venv/bin/python swarm/M78/review/ref_curve_summary.py LOG
import sys, collections
import sympy as sp
h, g = sp.symbols('h0 g0')
cur = {}
for line in open(sys.argv[1]):
    if line.startswith('   ') and line.strip():
        s, c = line.rsplit(None, 1)
        cur[s.strip()] = int(c)
print('factor lines', len(cur), '; besides g0:', len([s for s in cur if s != 'g0']), '; incidences besides g0:',
      sum(c for s, c in cur.items() if s != 'g0'), '; g0 count:', cur.get('g0'))
print('histogram', sorted(collections.Counter(c for s, c in cur.items() if s != 'g0').items()))
P = {s: sp.Poly(sp.sympify(s.replace('^', '**')), h, g) for s in cur}
lin = sorted([(c, s) for s, c in cur.items() if P[s].total_degree() == 1 and s != 'g0'], reverse=True)
print('linear curves', len(lin), lin[:12])
special = {'r=4 (g0=4h0)': 4*h - g, 'U24 conic': 18*g**2 - 30*g*h + 16*h**2 - 1, 'h0=0': h, 'g0=8h0': 8*h - g,
           'g0=-8h0': 8*h + g, 'g0=-16h0': 16*h + g, 'g0=2h0': 2*h - g, 'g0=-6h0': 6*h + g, 'g0=6h0': 6*h - g,
           'g0=3h0': 3*h - g, 'M75 cubic': 57*(g/h)**3 - 78*(g/h)*(1/h) + 18*(g/h)**2 + 80*(1/h) + 4*(g/h) - 96,
           'H: 7r+z=24': 7*(g/h) + 1/h - 24}
for k, f in special.items():
    num = sp.Poly(sp.numer(sp.together(f)), h, g)
    hit = [c for s, c in cur.items() if sp.Poly(P[s].as_expr(), h, g).monic() == num.monic() or
           sp.Poly(-P[s].as_expr(), h, g).monic() == num.monic()]
    print('  %-14s %s' % (k, hit or None))
