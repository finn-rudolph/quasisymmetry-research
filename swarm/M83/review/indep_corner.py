# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
"""Referee: second engine for an empty corner: the chart rows (own transform from the exact rows) at
{all boundary variables = 0}, plus extra equations, plus zg g(t) - 1, t a ring variable, Singular std over F_p: unit?
usage: indep_corner.py EXACT.json P CHART [extra1;extra2]"""
import sys, subprocess, time
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from indep import *
rows, guard = load(sys.argv[1]); P = int(sys.argv[2]); V, bd, A = parse_chart(sys.argv[3])
ex = [h for h in (sys.argv[4] if len(sys.argv) > 4 else '').split(';') if h]
bi = [V.index(b) for b in bd]; aff = [v for v in V if v not in bd]
T = transform(rows, V, bd, A)
gens = [sing_poly(r, V, P, drop=lambda u: any(u[j] for j in bi)) for r in T]
gens = [g for g in gens if g != '0'] + ex + ['zg*(%s)-1' % guard_poly(guard, P)]
code = 'ring r = %d, (%s,zg,t), dp;\noption(redSB);\nideal J = %s;\nideal G = std(J);\nprint("SIZE " + string(size(G)));\nprint("UNIT " + string(G[1] == 1));\nif (G[1] != 1) { print(G); }\nquit;\n' % (P, ','.join(aff), ',\n'.join(gens))
t0 = time.time()
r = subprocess.run(['Singular', '-q'], input=code, capture_output=True, text=True)
print('indep_corner p=%d chart %s extra %s: %s (%.1f s)' % (P, sys.argv[3].split(';')[0], ex, r.stdout.strip().replace('\n', ' | ')[:600], time.time() - t0))
