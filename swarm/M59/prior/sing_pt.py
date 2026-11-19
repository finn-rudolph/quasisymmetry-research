# write a Singular script: the (i) export at a point (h0, s0) mod P, subsets of equations
import json, sys
from fractions import Fraction
E = json.load(open(sys.argv[1]))
P = int(sys.argv[2]); h0 = int(sys.argv[3]); s0 = int(sys.argv[4]); sel = sys.argv[5]; out = sys.argv[6]
names = E['names']; act = E['active']
unk = [n for n in act if n not in ('h', 's')]
ih, is_ = names.index('h'), names.index('s')
def red(c):
    q = Fraction(c); return q.numerator % P * pow(q.denominator % P, -1, P) % P
def ps(d, extra=None):
    terms = {}
    for e, c in d.items():
        e = list(map(int, e.split(',')))
        v = red(c) * pow(h0, e[ih], P) * pow(s0, e[is_], P) % P
        key = tuple(e[names.index(n)] for n in unk)
        terms[key] = (terms.get(key, 0) + v) % P
    s = []
    for k, v in terms.items():
        if v:
            mon = '*'.join('%s^%d' % (n, a) for n, a in zip(unk, k) if a)
            s.append('(%d)%s' % (v, ('*' + mon) if mon else ''))
    return '+'.join(s) if s else '0'
if sel == 'all':
    idx = list(range(len(E['equations'])))
else:
    idx = [int(x) for x in sel.split(',')]
eqs = [ps(E['equations'][i]) for i in idx]
g = ps(E['gM'])
with open(out, 'w') as f:
    f.write('ring r = %d, (T2,%s), dp;\noption(redSB);\n' % (P, ','.join(unk)))
    f.write('ideal I = %s;\n' % ',\n'.join(eqs))
    f.write('poly g = %s;\n' % g)
    f.write('int t0 = timer;\nideal J = std(I); print("noguard dim"); dim(J); print("vdim"); vdim(J);\n')
    f.write('ideal K = std(I + ideal(T2*g - 1)); print("guard dim"); dim(K); vdim(K); size(K);\n')
    f.write('if (size(K) < 40) { K; }\n')
    f.write('quit;\n')
