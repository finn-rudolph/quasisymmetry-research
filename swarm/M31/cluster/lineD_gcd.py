"""python3 swarm/M31/cluster/lineD_gcd.py   gcd of the two certificate targets D_A, D_B (after lineD_verify.py A and B)"""
import sys, os, re
sys.set_int_max_str_digits(0)
from flint import fmpq_poly, fmpq
HERE = os.path.dirname(os.path.abspath(__file__))
def read(tag):
    s = open(os.path.join(HERE, 'lineD_%s.target.txt' % tag)).read().strip().replace(' ', '')
    cs = {}
    for t in re.findall(r'[+-]?[^+-]+', s):
        sg = -1 if t[0] == '-' else 1; t = t.lstrip('+-')
        co = fmpq(sg); e = 0
        for fac in t.split('*'):
            if fac[0].isdigit():
                a = fac.split('/'); co = co * fmpq(int(a[0]), int(a[1]) if len(a) > 1 else 1)
            elif '^' in fac:
                e += int(fac.split('^')[1])
            else:
                e += 1
        cs[e] = cs.get(e, 0) + co
    return fmpq_poly([cs.get(i, 0) for i in range(max(cs) + 1)])
A, B = read('A'), read('B')
g = A.gcd(B)
fac = g.factor()
print('deg D_A = %d, deg D_B = %d, gcd of degree %d: factors %s' % (A.degree(), B.degree(), g.degree(), [(str(q) if q.degree() <= 2 else 'degree %d' % q.degree(), e) for q, e in fac[1]]))
hpow = all(q.degree() == 1 and q.coeffs()[0] == 0 for q, e in fac[1])
print('GCD_IS_H0_POWER: s1 = 0 on the whole line 16 h0 + g0 = 0, h0 != 0' if hpow else 'REMAINING ROOTS: the common roots of D_A and D_B other than h0 = 0 need a separate slice certificate')
