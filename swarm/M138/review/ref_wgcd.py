"""M138 referee: the structure of J_W on an affine line W of the plane (an elimination json of msolve -e): the gcd of the
basis elements of least degree, its factors, compared with the restrictions of h0 = 3t+u, g0 = 5t+2u, s0 = 7t+4u to W;
and whether the least-degree part is exactly gcd * (all forms of the complementary degree).
usage: ref_wgcd.py JSON p a1:b1:a2:b2:a3:b3"""
import sys, json
from flint import nmod_mpoly_ctx
J = json.load(open(sys.argv[1])); P = int(sys.argv[2]); S = [int(x) for x in sys.argv[3].split(':')]
R = nmod_mpoly_ctx.get(['m', 'l'], P, 'degrevlex'); m, l = R.gens()
def parse(s):
    f = R.from_dict({})
    for t in s.replace(' ', '').replace('-', '+-').split('+'):
        if not t: continue
        sg = -1 if t.startswith('-') else 1; t = t.lstrip('-'); c = 1; e = [0, 0]
        for q in t.split('*'):
            if q.isdigit(): c *= int(q)
            else:
                v, _, k = q.partition('^'); e[['m', 'l'].index(v)] += int(k) if k else 1
        f += R.from_dict({tuple(e): (sg * c) % P})
    return f
B = [parse(s) for s in J['basis']]
D = min(f.total_degree() for f in B)
low = [f for f in B if f.total_degree() == D]
g = low[0]
for f in low[1:]: g = g.gcd(f)
tt, uu, kk = S[0] * m + S[1] * l, S[2] * m + S[3] * l, S[4] * m + S[5] * l
lin = {'h0': 3 * tt + uu, 'g0': 5 * tt + 2 * uu, 's0': 7 * tt + 4 * uu}
def monic(q):
    d = q.to_dict(); lead = max(d); return q * pow(int(d[lead]), -1, P)
print('W %s, p %d: %d basis elements, least degree %d (%d elements)' % (sys.argv[3], P, len(B), D, len(low)))
print('gcd of the degree-%d elements: degree %d; factors %s' % (D, g.total_degree(), [(str(q), e) for q, e in g.factor()[1]]))
print('restrictions to W (monic): %s' % {k: str(monic(v)) for k, v in lin.items()})
cof = None
for k, v in lin.items():
    e = 0; q = g
    while True:
        qq, r = divmod(q, v)
        if r != 0: break
        q = qq; e += 1
    print('  multiplicity of %s in the gcd: %d' % (k, e))
# is the degree-D part exactly g * (all forms of degree D - deg g)?  compare dimensions
dg = D - g.total_degree()
print('degree-%d part: %d independent elements; gcd * forms of degree %d would give %d' % (D, len(low), dg, dg + 1))
# the whole basis: is every element divisible by the gcd of the least-degree part?  and the residual ideal
ga = B[0]
for f in B[1:]: ga = ga.gcd(f)
print('gcd of all %d basis elements: degree %d, factors %s' % (len(B), ga.total_degree(), [(str(q), e) for q, e in ga.factor()[1]]))
for f in B:
    if f.total_degree() > D:
        q, r = divmod(f, g)
        print('  element of degree %d: divisible by the degree-%d gcd: %s; cofactor degree %d' % (f.total_degree(), g.total_degree(), r == 0, q.total_degree() if r == 0 else -1))
