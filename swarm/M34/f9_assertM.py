"""Staircase for a zero of g of order M at the axis-type point (h0 != 0), from the exact table of f0_fuchs.py --M M:
   sig_r from R1[X^(j-1+r)], nr_r from T11_re[X^(j+M-2+r)], then the row T11_im[X^(j+2M-1)].
Asserts: (1) every pivot is (rational) * h0^a * E^b * product of (j + c) with integers c >= -1;
         (2) the reduced last row is exactly  -2 g_M^2 (j+2)(j+M)(j+2M+1) ni0.
Usage: f9_assertM.py pickle"""
import sys
import sympy as sp
from f0lib import load, Stair
sd, rows, extra = load(sys.argv[1])
M = extra['M']
j, h0 = sd['j'], sd['h0']
gM = sp.factor(extra['g'][M])
St = Stair(sd, rows)
ok = True
def good_pivot(p):
    """factors: h0, the factor of g_M, (j + c) with c >= -1"""
    num = sp.factor(p)
    c, fs = sp.factor_list(num)
    gfac = [f for f, _ in sp.factor_list(gM)[1]]
    for f, e in fs:
        if f == h0 or f in gfac:
            continue
        pj = sp.Poly(f, j)
        if pj.degree() == 1 and not (f.free_symbols - {j}):
            root = sp.solve(f, j)[0]
            if root <= 1:
                continue
        return False
    return True
last = 2 * M - 1
for off in range(-1, last + 1):
    lf = St.row('R1_im', off)
    cand = [u for u in lf if u.startswith('sig')]
    if cand:
        u = max(cand, key=lambda n: int(n[3:]))
        piv = lf[u]
        g = good_pivot(piv); ok &= g
        St.solve(lf, u, 'R1[j%+d]' % off)
        print('R1    [j%+d] -> %-5s pivot %-60s %s' % (off, u, str(sp.factor(piv))[:60], 'ok' if g else 'BAD PIVOT'))
    elif lf:
        print('R1    [j%+d] leaves' % off, St.show(lf)[:200]); ok = False
    if off < M - 2 or off == last:
        continue
    lf = St.row('T11_re', off)
    cand = [u for u in lf if u.startswith('nr')]
    if cand:
        u = max(cand, key=lambda n: int(n[2:]))
        piv = lf[u]
        g = good_pivot(piv); ok &= g
        St.solve(lf, u, 'T11_re[j%+d]' % off)
        note = ''
        if u == 'nr0':
            z0 = (St.sub['nr0'] == {}); ok &= z0
            note = '  (row = pivot * nr0 alone: %s)' % ('yes' if z0 else 'NO')
        print('T11_re[j%+d] -> %-5s pivot %-60s %s%s' % (off, u, str(sp.factor(piv))[:60], 'ok' if g else 'BAD PIVOT', note))
    elif lf:
        print('T11_re[j%+d] leaves' % off, St.show(lf)[:200]); ok = False
for off in range(M - 1, last):
    lf = St.row('T11_im', off)
    if lf:
        print('T11_im[j%+d] is not zero after the relations:' % off, St.show(lf)[:200]); ok = False
lf = St.row('T11_im', last)
ni0 = lf.get('ni0', 0)
target = -2 * gM**2 * (j + 2) * (j + M) * (j + 2 * M + 1)
fin = (set(lf) == {'ni0'}) and sp.expand(ni0 - target) == 0
ok &= fin
print('T11_im[j%+d] = %s' % (last, St.show(lf)[:200]))
print('   = -2 g_M^2 (j+2)(j+M)(j+2M+1) ni0 with g_M = %s : %s' % (gM, 'OK' if fin else 'FAILED'))
print('relations: sig1 = %s ; nr1 = %s' % (St.show(St.sub.get('sig1', {}))[:80], St.show(St.sub.get('nr1', {}))[:80]))
print('M = %d: %s' % (M, 'ALL OK' if ok else 'FAILED'))
