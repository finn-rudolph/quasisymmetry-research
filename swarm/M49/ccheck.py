"""M49 step 3: second run for (c).  The symbolic stage-10 core G_sym of the cluster job CORE10
(rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz, read directly) is restricted to the line
p0 + t v, p0 = (1, -2, 3/2), and compared, as polynomials in (t; s1v, s2v, nr2, nr3, ni2) over Q, with the output of
core_line.py (the M42 referee's elimination on that line, t = the variable named h0 there; rerun here).
Compared: (1) the 18 eliminated variables, their order and stages; (2) every pivot: CORE10's monomial c h0^a g0^b s0^c
restricted to the line against core_line's pivot polynomial (equal up to a rational constant?); (3) the stage-9 (5)
and stage-10 (19) polynomials: for every polynomial of one list the proportional one of the other list, the ratio
being a rational constant times powers of the three guards restricted to the line.
usage: ccheck.py [v=2,3,5] [coreline json]"""
import sys, os, json, gzip, time
from fractions import Fraction
from flint import fmpq_poly, fmpq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CORE = os.path.join(ROOT, 'rounds', 'R8', 'cluster_out', 'M43_CORE10', 'coresym_L10.json.gz')
v = [Fraction(x) for x in (sys.argv[1] if len(sys.argv) > 1 else '2,3,5').split(',')]
tag = (sys.argv[1] if len(sys.argv) > 1 else '2,3,5').replace(',', '_').replace('/', 'o')
LINE = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'runs', 'coreline_L10_%s.json.out' % tag)
X = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
t0 = time.time()
t = fmpq_poly([0, 1])
fq = lambda c: fmpq(Fraction(c).numerator, Fraction(c).denominator)
H = fmpq_poly([1]) + fq(v[0]) * t
G = fmpq_poly([-2]) + fq(v[1]) * t
S = fmpq_poly([fq(Fraction(3, 2))]) + fq(v[2]) * t
guards = {'h0': H, 'g0': G, 's0': S}

sym = json.load(gzip.open(CORE, 'rt'))
lin = json.load(open(LINE))
print('loaded %.0fs; CORE10 guards %s; core_line guards %s' % (time.time() - t0, sym['guards'], lin['guards']), flush=True)


def pw(base, n, cache={}):
    key = (id(base), n)
    if key not in cache:
        cache[key] = base ** n
    return cache[key]


def restrict_sym(polys, names):
    ix = [names.index(n) for n in X]
    ih, ig, is_ = names.index('h0'), names.index('g0'), names.index('s0')
    other = [i for i in range(len(names)) if i not in ix + [ih, ig, is_]]
    out = []
    for Pl in polys:
        q = {}
        for mon, c in Pl:
            assert all(mon[i] == 0 for i in other)
            e = tuple(mon[i] for i in ix)
            term = pw(H, mon[ih]) * pw(G, mon[ig]) * pw(S, mon[is_]) * fq(c)
            q[e] = q.get(e, 0) + term
        out.append({e: c for e, c in q.items() if c != 0})
    return out


def read_line(polys, names):
    ix = [names.index(n) for n in X]
    it = names.index('h0')
    other = [i for i in range(len(names)) if i not in ix + [it]]
    out = []
    for Pl in polys:
        q = {}
        for mon, c in Pl:
            assert all(mon[i] == 0 for i in other)
            e = tuple(mon[i] for i in ix)
            q[e] = q.get(e, 0) + pw(t, mon[it]) * fq(c)
        out.append({e: c for e, c in q.items() if c != 0})
    return out


def ratio_desc(num, den):
    """num/den (fmpq_poly) -> text: constant * guards^powers, or None if other factors remain"""
    g = num.gcd(den)
    num, den = num // g, den // g
    txt = []
    for nm, gp in guards.items():
        k = 0
        while gp.degree() > 0 and (num % gp) == 0:
            num = num // gp; k += 1
        while gp.degree() > 0 and (den % gp) == 0:
            den = den // gp; k -= 1
        if k:
            txt.append('%s^%d' % (nm, k))
    if num.degree() > 0 or den.degree() > 0:
        return None
    return '%s%s' % (num[0] / den[0], ''.join(' * ' + x for x in txt))


def proportional(a, b):
    """dicts {e: fmpq_poly}: -> ratio text if a = r b with r = constant * guard powers, else None"""
    if set(a) != set(b):
        return None
    e0 = next(iter(a))
    for e in a:
        if a[e] * b[e0] != b[e] * a[e0]:
            return None
    return ratio_desc(a[e0], b[e0])


ok = True
# (1), (2): the eliminated variables and their pivots
es, el = sym['elim'], lin['elim']
same_vars = [a[0] for a in es] == [a[0] for a in el] and [a[1] for a in es] == [a[1] for a in el]
print('(1) eliminated variables, order and stages identical: %s (%d variables: %s)' % (same_vars, len(es), ' '.join(a[0] for a in es)))
ok &= same_vars
npiv = 0
for (va, st, ps), (vb, stb, pl) in zip(es, el):
    a = eval(ps.replace('^', '**'), {'__builtins__': {}}, {'h0': H, 'g0': G, 's0': S})
    b = eval(pl.replace('^', '**'), {'__builtins__': {}}, {'h0': t})
    a = a if isinstance(a, fmpq_poly) else fmpq_poly([a]); b = b if isinstance(b, fmpq_poly) else fmpq_poly([b])
    d = ratio_desc(a, b)
    good = d is not None and '*' not in d
    npiv += good
    if not good:
        ok = False
        print('   PIVOT DIFFERS for %s: CORE10 %s, line %s, ratio %s' % (va, ps, pl[:80], d))
print('(2) pivots: CORE10 monomial restricted to the line = rational constant * core_line pivot for %d of %d' % (npiv, len(es)))
# (3) the polynomials
for st in ('stage9', 'stage10'):
    A = restrict_sym(sym[st]['polys'], sym['names'])
    Bl = read_line(lin[st]['polys'], lin['names'])
    used = set()
    res = []
    for i, a in enumerate(A):
        hit = None
        for k, b in enumerate(Bl):
            if k in used or len(a) != len(b):
                continue
            r = proportional(a, b)
            if r is not None:
                hit = (k, r)
                break
        if hit is None:
            ok = False
            print('   %s: CORE10 polynomial %d (%d x-monomials) has NO proportional partner on the line' % (st, i, len(a)))
        else:
            used.add(hit[0])
            res.append((i, hit[0], hit[1]))
    print('(3) %s: %d CORE10 polynomials, %d line polynomials, matched %d; same positions: %s; ratios: %s   %.0fs' % (
        st, len(A), len(Bl), len(res), all(i == k for i, k, _ in res), sorted(set(r for _, _, r in res)), time.time() - t0), flush=True)
    ok &= len(res) == len(A) == len(Bl)
    if st == 'stage10':
        nt = sum(len(c.coeffs()) for a in A for c in a.values())
        print('    compared %d coefficient polynomials in t (%d rational coefficients in all)' % (sum(len(a) for a in A), nt))
print('RESULT: agreement' if ok else 'RESULT: DIFFERENCE FOUND')
