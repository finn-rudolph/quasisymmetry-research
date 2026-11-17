"""Cluster job LD (verifier): python3 swarm/M31/cluster/lineD_verify.py A|B     (repository root; python-flint)
Reads lineD_system.json and the multiplier records lineD_<tag>_<i>.terms.txt written by Singular, clears the
denominators (D = lcm of all denominators, a polynomial in h0), and checks by exact multiplication in Q[h0][tt, a2v, nr3, s1v]
      sum_i (D c_i) f_i  ==  D        (f_6 = 1 - tt*s1v).
Consequence: for every h0 != 0 with D(h0) != 0 the system has no solution with s1 != 0.  Writes lineD_<tag>.target.txt
(D, factored) and prints EXACT_PARAMETER_IDENTITY_PASS."""
import sys, os, json, re
sys.set_int_max_str_digits(0)
from flint import fmpq_mpoly_ctx, fmpq, fmpq_poly, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
tag = sys.argv[1]
d = json.load(open(os.path.join(HERE, os.environ.get('LD_SYSTEM', 'lineD_system.json'))))
names = ['tt', 'a2v', 'nr3', 's1v', 'h0']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex); ix = {n: i for i, n in enumerate(names)}
def parse(s):
    out = {}
    for t in re.findall(r'[+-]?[^+-]+', s.replace(' ', '').replace('(', '').replace(')', '')):
        sg = -1 if t[0] == '-' else 1
        t = t.lstrip('+-')
        co = fmpq(sg); mon = [0] * len(names)
        for fac in t.split('*'):
            if fac[0].isdigit():
                a = fac.split('/'); co = co * fmpq(int(a[0]), int(a[1]) if len(a) > 1 else 1)
            elif '^' in fac:
                v, e = fac.split('^'); mon[ix[v]] += int(e)
            else:
                mon[ix[fac]] += 1
        mon = tuple(mon); out[mon] = out.get(mon, 0) + co
    return ctx.from_dict(out)
fs = [parse(s) for s in d['polys']] + [parse('1-tt*s1v')]
h = ctx.gens()[ix['h0']]
def upoly(f):        # polynomial in h0 only -> fmpq_poly
    cs = {}
    for mon, co in f.to_dict().items():
        assert all(e == 0 for i, e in enumerate(mon) if i != ix['h0'])
        cs[mon[ix['h0']]] = co
    return fmpq_poly([cs.get(i, 0) for i in range(max(cs) + 1)]) if cs else fmpq_poly([0])
recs = []; D = fmpq_poly([1])
for i in range(1, len(fs) + 1):
    path = os.path.join(HERE, 'lineD_%s_%d.terms.txt' % (tag, i))
    terms = []
    if os.path.exists(path):
        for line in open(path):
            num, den, mon = line.strip().split('|')
            den_p = upoly(parse(den))
            terms.append((parse(num), den_p, parse(mon)))
            g = D.gcd(den_p)
            D = D * den_p / g if True else D
            D = fmpq_poly([int(c) if False else c for c in (D).coeffs()])
    recs.append(terms)
# D := lcm of the denominators (exact quotient above); make it primitive
def to_mpoly(p):
    return ctx.from_dict({tuple(e if j == ix['h0'] else 0 for j in range(len(names))): c for e, c in enumerate(p.coeffs()) if c != 0})
total = ctx.from_dict({})
for terms, f in zip(recs, fs):
    c = ctx.from_dict({})
    for num, den_p, mon in terms:
        q = D / den_p
        assert (q * den_p - D) == 0
        c = c + num * to_mpoly(q) * mon
    total = total + c * f
Dm = to_mpoly(D)
assert (total - Dm).is_zero(), 'IDENTITY FAILS'
fac = D.factor()
open(os.path.join(HERE, 'lineD_%s.target.txt' % tag), 'w').write(str(Dm) + '\n')
print('target D(h0): degree %d; irreducible factors (degree, multiplicity): %s' % (D.degree(), [(g.degree(), e) for g, e in fac[1]]))
print('EXACT_PARAMETER_IDENTITY_PASS  sum_i (D c_i) f_i = D  (tag %s; multiplier terms %s)' % (tag, [len(t) for t in recs]))
