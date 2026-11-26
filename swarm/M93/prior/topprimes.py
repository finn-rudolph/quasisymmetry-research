"""M93 prior-art check: minimal primes of the weighted top forms of a core fibre (usage: topprimes.py CORE.pkl w1,..,w5 VALUES; VALUES = the parameter values). Measurement, CLAIM level."""
import pickle, sys
from fractions import Fraction
from qslib import singular
D = pickle.load(open(sys.argv[1], 'rb')); p = D['p']; names = D['names']; pars = D['params']
w = [int(x) for x in sys.argv[2].split(',')]; vals = [int(Fraction(s).numerator * pow(Fraction(s).denominator, -1, p) % p) for s in sys.argv[3].split(',')]
unk = [n for n in names if n not in pars]; iu = [names.index(n) for n in unk]; ip = [names.index(q) for q in pars]
def wd(m): return sum(w[i]*m[iu[i]] for i in range(len(iu)))
tops = []
for P in D['polys']:
    Dg = max(wd(m) for m in P); T = {}
    for m, c in P.items():
        if wd(m) == Dg:
            c = int(c)
            for v, i in zip(vals, ip): c = c * pow(v, m[i], p) % p
            k = tuple(m[i] for i in iu); T[k] = (T.get(k, 0) + c) % p
    T = {k: v for k, v in T.items() if v}
    if T: tops.append(T)
def ptxt(P):
    out = []
    for m, c in P.items():
        mon = ['%s^%d' % (unk[i], e) if e > 1 else unk[i] for i, e in enumerate(m) if e]
        cc = c if c <= p // 2 else c - p
        out.append(('%d' % cc) + ('*' + '*'.join(mon) if mon else ''))
    return '+'.join(out).replace('+-', '-')
sc = ['ring r = %d, (%s), dp; short = 0; option(redSB);' % (p, ','.join(unk)),
      'ideal T = ' + ',\n'.join(ptxt(P) for P in tops) + ';', 'LIB "primdec.lib";', 'list M = minAssGTZ(T);',
      'int i; string s = "";', 'for (i = 1; i <= size(M); i++) { s = s + "[" + string(std(M[i])) + "] "; }',
      singular.emit('M', 's'), 'list Q = primdecGTZ(T); string s2 = "";',
      'for (i = 1; i <= size(Q); i++) { s2 = s2 + "{" + string(vdim(std(Q[i][1] + std(Q[i][2]))) ) + "," + string(mult(std(Q[i][1]))) + "} "; }',
      singular.emit('Q', 's2')]
r = singular.run('\n'.join(sc), timeout=300, max_rss_gb=2.5, cores='0-3')
print(r.summary())
print(r.raw_values.get('M')); print(r.raw_values.get('Q'))
