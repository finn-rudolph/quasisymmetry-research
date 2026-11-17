"""Staircase at h0 = 0 for a zero of g of order M (table of f0_fuchs.py --M M --h0 0): nr_r from R1[X^(j+r)],
sig_r from T11_re[X^(j+M-2+r)], then T11_im[X^(j+2M-1)] = -2 g_M^2 (j+2)(j+M)(j+2M+1) ni0.  Usage: f9b_assert_h0.py pickle"""
import sys
import sympy as sp
from f0lib import load, Stair
sd, rows, extra = load(sys.argv[1])
M = extra['M']; j = sd['j']
gM = sp.factor(extra['g'][M])
gfac = [f for f, _ in sp.factor_list(gM)[1]]
St = Stair(sd, rows)
ok = True
def good(p):
    for f, e in sp.factor_list(sp.factor(p))[1]:
        if f in gfac:
            continue
        if sp.Poly(f, j).degree() == 1 and not (f.free_symbols - {j}) and sp.solve(f, j)[0] <= 1:
            continue
        return False
    return True
last = 2 * M - 1
for off in range(-1, last + 1):
    for eq, kind in (('R1_im', 'nr'), ('T11_re', 'sig')):
        if eq == 'T11_re' and off == last:
            continue
        lf = St.row(eq, off)
        cand = [u for u in lf if u.startswith(kind)]
        if cand:
            u = max(cand, key=lambda n: int(n[len(kind):]))
            g = good(lf[u]); ok &= g
            print('%-6s[j%+d] -> %-5s pivot %-50s %s' % (eq, off, u, str(sp.factor(lf[u]))[:50], 'ok' if g else 'BAD PIVOT'))
            St.solve(lf, u)
        elif lf:
            print('%-6s[j%+d] leaves %s' % (eq, off, St.show(lf)[:150])); ok = False
lf = St.row('T11_im', last)
fin = set(lf) == {'ni0'} and sp.expand(lf['ni0'] + 2 * gM**2 * (j + 2) * (j + M) * (j + 2 * M + 1)) == 0
ok &= fin
print('T11_im[j%+d] = %s   %s' % (last, St.show(lf)[:120], 'OK' if fin else 'FAILED'))
print('M = %d, h0 = 0: %s' % (M, 'ALL OK' if ok else 'FAILED'))
