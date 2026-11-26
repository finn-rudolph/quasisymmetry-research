"""M93 prior-art check: minimal primes of the three-parameter core restricted to a parameter edge (usage: edgeprimes.py CORE3.pkl h0|g0|s0 r1,r2; the edge parameter set to 0, the other two at r1, r2). Measurement, CLAIM level."""
import sys, pickle
from fractions import Fraction
from qslib import singular
D = pickle.load(open(sys.argv[1], 'rb')); p = D['p']; names = D['names']; pars = D['params']
d = sys.argv[2]; vals = [Fraction(s) for s in sys.argv[3].split(',')]
pn = {'h0': 't', 'g0': 'u', 's0': 'v'}[d]; others = [q for q in pars if q != pn]
vv = {q: v.numerator * pow(v.denominator, -1, p) % p for q, v in zip(others, vals)}
unk = [n for n in names if n not in pars]; iu = [names.index(n) for n in unk]; ia = names.index(pn)
polys = []
for P in D['polys']:
    out = {}
    for m, c in P.items():
        if m[ia]: continue     # the edge value 0
        c = int(c)
        for q, v in vv.items(): c = c * pow(v, m[names.index(q)], p) % p
        k = tuple(m[i] for i in iu); out[k] = (out.get(k, 0) + c) % p
    out = {k: v for k, v in out.items() if v}
    if out: polys.append(out)
del D
def ptxt(P):
    t = []
    for m, c in P.items():
        mon = ['%s^%d' % (unk[i], e) if e > 1 else unk[i] for i, e in enumerate(m) if e]
        cc = c if c <= p // 2 else c - p
        t.append(('%d' % cc) + ('*' + '*'.join(mon) if mon else ''))
    return '+'.join(t).replace('+-', '-')
sc = ['ring r = %d, (%s), dp; short = 0; option(redSB);' % (p, ','.join(unk)),
      'ideal I = ' + ',\n'.join(ptxt(P) for P in polys) + ';', 'LIB "primdec.lib";',
      'list M = minAssGTZ(I); int i; string s = "";',
      'for (i = 1; i <= size(M); i++) { s = s + "[dim " + string(dim(std(M[i]))) + ": " + string(std(M[i])) + "] "; }',
      singular.emit('M', 's'), singular.emit('n0', 'size(I)')]
r = singular.run('\n'.join(sc), timeout=600, max_rss_gb=2.0, cores='0-3')
print(d, '= 0 at', sys.argv[3], ':', len(polys), 'nonzero core polys;', r.summary())
print(r.raw_values.get('M'))
