"""Staircase for order M at a random rational parameter point (h0, a_i numeric), j symbolic: checks the last factor
-2 g_M^2 (j+2)(j+M)(j+2M+1) for larger M quickly (evidence at one parameter point, exact in j).  Usage: f9c_num.py pickle"""
import sys, random
import sympy as sp
from f0lib import load, Stair
random.seed(7)
sd, rows, extra = load(sys.argv[1])
M = extra['M']; j = sd['j']
vals = {v: sp.Rational(random.randint(1, 9), random.randint(1, 5)) for n, v in sd.items() if n != 'j'}
rows = {key: {u: sp.expand(c.subs(vals)) for u, c in lf.items()} for key, lf in rows.items()}
rows = {key: {u: c for u, c in lf.items() if c != 0} for key, lf in rows.items()}
gM = extra['g'][M].subs(vals)
St = Stair(sd, rows)
last = 2 * M - 1
for off in range(-1, last + 1):
    lf = St.row('R1_im', off)
    cand = [u for u in lf if u.startswith('sig')]
    if cand:
        St.solve(lf, max(cand, key=lambda n: int(n[3:])))
    if off < M - 2 or off == last:
        continue
    lf = St.row('T11_re', off)
    cand = [u for u in lf if u.startswith('nr')]
    if cand:
        St.solve(lf, max(cand, key=lambda n: int(n[2:])))
lf = St.row('T11_im', last)
ok = set(lf) == {'ni0'} and sp.cancel(lf['ni0'] + 2 * gM**2 * (j + 2) * (j + M) * (j + 2 * M + 1)) == 0
bad = [str(sp.factor(p)) for _, p in St.pivots if any(r > 1 for r in sp.roots(sp.numer(sp.together(p)), j))]
print('M = %d at %s: T11_im[X^(j+%d)] = %s * ni0;  equals -2 g_M^2 (j+2)(j+M)(j+2M+1): %s;  pivots with a root j > 1: %s' % (
    M, {str(k): str(v) for k, v in list(vals.items())[:2]}, last, sp.factor(lf.get('ni0', 0)), 'OK' if ok else 'FAILED', bad or 'none'))
