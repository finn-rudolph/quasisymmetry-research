"""M42: second check of theorem.md 2.2 (a),(b) in Singular (char 0): the symbolic B-faces vanish identically on
C1 = {nr2 = nr3 = 0, s1 = -ni2} and, on {nr3 = 0, s1 = -ni2}, are divisible by Q = 4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2
(and by h0 * nr2).  Polynomials written as text by this script (exact rationals cleared to integers)."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
B = (2, 4, 1, 3, 2)
names = PARS + X
polys = []
for q in load_sym():
    fq, m = face(q, B)
    d = {}
    for e, cp in fq.items():
        for a, c in cp.items():
            d[tuple(list(a) + list(e))] = c
    polys.append(to_str(clear(d), names, None))
scr = 'ring r = 0, (%s), dp;\n' % ','.join(names)
scr += 'ideal F = %s;\n' % ',\n'.join(polys)
scr += '''map m1 = r, h0, g0, s0, -ni2, s2v, 0, 0, ni2;
ideal F1 = m1(F); print("C1: all B-faces identically zero: " + string(size(F1) == 0));
map m2 = r, h0, g0, s0, -ni2, s2v, nr2, 0, ni2;
ideal F2 = m2(F);
poly Q = 4*g0*s0*s2v + 96*nr2^2*ni2 - 3*g0*ni2^2;
int k; int ok = 1;
for (k = 1; k <= 5; k++) { if (reduce(F2[k], std(ideal(h0*nr2*Q))) != 0) { ok = 0; } }
print("C5: each restricted B-face divisible by h0*nr2*Q: " + string(ok));
print("restricted B-faces non-zero: " + string(size(F2)));
quit;
'''
r = subprocess.run(['timeout', '600', 'Singular', '-q'], input=scr, capture_output=True, text=True)
print(r.stdout[-800:], r.stderr[-400:])
