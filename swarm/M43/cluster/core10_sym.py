"""M43 copy of swarm/M42/core_sym.py (cluster request CORE10): stage-10 core of (AX)(i), (h0, g0, s0) SYMBOLIC, over Q.
Changes: imports by absolute path, RSS logged at every pivot, full output gzipped, small summary (pivots, guards,
term counts, generic B-degrees and B-top forms of all polynomials) written separately.

Original docstring:

Raw conditions: M31's exporter swarm/M31/qexp.py (QEng(L, 'sym', 'sym', 'sym')).  Elimination: stage-pure passes as in
swarm/M31/slices.py (after pass w the polynomials of stage <= w are equivalent to the raw conditions of stage <= w),
but a pivot may be a polynomial in the parameters only (h0, g0, s0), required non-zero at the base point p0; numeric
pivots are preferred.  Substitution v = -g/c is fraction-free: h -> sum_k h_k (-g)^k c^(d-k); afterwards every factor
of a guard (irreducible factors of the parameter pivots, and g0) is divided out as often as it divides.
The reduced system is equivalent to the raw one off the guard loci.

usage: core_sym.py [L=10] [p0 = 1,-2,3/2]
writes runs/coresym_L<L>.json: {'names', 'guards', 'elim': [(var, stage, pivot)], 'stage<w>': {'vars', 'polys'}}
polys as lists of [exponents over 'names', 'num/den'].
"""
import sys, os, json, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp
from flint import fmpq, fmpz

L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
P0 = [Fraction(v) for v in (sys.argv[2].split(',') if len(sys.argv) > 2 else ['1', '-2', '3/2'])]
PARS = ('h0', 'g0', 's0')


def rss():
    try:
        return [int(l.split()[1]) // 1024 for l in open('/proc/self/status') if l.startswith('VmRSS')][0]
    except Exception:
        return -1


def prim(f):
    if f.is_zero():
        return f
    den = fmpz(1); num = fmpz(0)
    cs = f.coeffs()
    for co in cs:
        den = den.lcm(co.q)
    for co in cs:
        num = num.gcd(co.p * (den // co.q))
    f = f * fmpq(den, num)
    return -f if f.leading_coefficient() < 0 else f


t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
ctx, names, gen, ix = E.ctx, E.names, E.gen, E.ix
print('raw conditions: %d, %.1fs' % (len(E.conditions), time.time() - t0), flush=True)
pidx = [ix[n] for n in PARS]


def at_p0(c):
    """value of a parameter-only polynomial at p0 (Fraction)"""
    val = Fraction(0)
    for mon, co in c.to_dict().items():
        t = Fraction(int(co.p), int(co.q))
        for i, n in enumerate(PARS):
            t *= P0[i] ** int(mon[pidx[i]])
        val += t
    return val


def par_only(c):
    return all(names[i] in PARS for i, dg in enumerate(c.degrees()) if dg)


guards = [gen['g0']]
polys = [(st, prim(f)) for st, lab, f in E.conditions]
vkey = lambda n: (-int(''.join(ch for ch in n if ch.isdigit()) or 0), n)
cand = sorted([n for n in names if n[0] in 'asn' and n != 's0'], key=vkey)
zero = ctx.from_dict({})


def dedupe(polys):
    seen = {}
    for st, f in polys:
        if f.is_zero():
            continue
        k = str(f)
        if k not in seen or st < seen[k][0]:
            seen[k] = (st, f)
    return list(seen.values())


def strip_guards(f):
    for q in guards:
        while not f.is_zero():
            quo, rem = divmod(f, q)
            if not rem.is_zero():
                break
            f = quo
    return f


elim = []
by_pass = {}
for w in range(9, L + 1):
    changed = True
    while changed:
        changed = False
        polys = dedupe(polys)
        for v in cand:
            iv = ix[v]
            best = None
            for st, f in polys:
                if st > w or f.degrees()[iv] != 1:
                    continue
                cf = f.derivative(iv)
                if not par_only(cf):
                    continue
                if at_p0(cf) == 0:
                    continue
                key = (0 if cf.is_constant() else 1, st, len(cf), len(f))
                if best is None or key < best[0]:
                    best = (key, st, f, cf)
            if best is None:
                continue
            _, st0, f, cf = best
            if not cf.is_constant():
                for q, _e in cf.factor()[1]:
                    q = prim(q)
                    if all(str(q) != str(g_) for g_ in guards):
                        guards.append(q)
                        print('  new guard', q, 'value at p0', at_p0(q), flush=True)
            mg = -(f - cf * gen[v])                 # v = mg / cf, mg free of v
            img0 = list(ctx.gens()); img0[iv] = zero
            new = []
            for st, f2 in polys:
                if f2 is f:
                    continue
                d = f2.degrees()[iv]
                if d == 0:
                    new.append((st, f2))
                    continue
                acc, cur, fact = zero, f2, 1
                for k in range(d + 1):
                    hk = cur.compose(*img0) * fmpq(1, fact)
                    if not hk.is_zero():
                        acc = acc + hk * mg ** k * cf ** (d - k)
                    cur = cur.derivative(iv)
                    fact *= (k + 1)
                acc = prim(strip_guards(acc))
                if not acc.is_zero():
                    new.append((max(st, st0), acc))
            polys = new
            elim.append((v, st0, str(cf)))
            cand.remove(v)
            print('  pass %d: eliminated %s (stage %d, pivot %s), %d polys, max terms %d, %.1fs, RSS %d MB' % (
                w, v, st0, cf, len(polys), max(len(f) for s, f in polys), time.time() - t0, rss()), flush=True)
            changed = True
            break
    polys = dedupe(polys)
    by_pass[w] = [f for st, f in polys if st <= w]


def used(ps):
    return [n for i, n in enumerate(names) if any(f.degrees()[i] for f in ps)]


out = {'names': names, 'p0': [str(x) for x in P0], 'guards': [str(g) for g in guards], 'elim': elim, 'L': L}
for w in range(9, L + 1):
    ps = by_pass[w]
    vs = used(ps)
    out["stage%d" % w] = {"vars": vs, "polys": [[[[int(a) for a in m], str(c)] for m, c in f.to_dict().items()] for f in ps]}
    print('pass', w, 'vars', vs, 'n', len(ps), 'tdeg', [f.total_degree() for f in ps], 'terms', [len(f) for f in ps])
import gzip
OUT = os.environ.get('M43_OUT', os.path.join(HERE, '..', 'runs'))
os.makedirs(OUT, exist_ok=True)
json.dump(out, gzip.open(os.path.join(OUT, 'coresym_L%d.json.gz' % L), 'wt'))
# small summary: B-degrees (B = (2,4,1,3,2) on s1v,s2v,nr2,nr3,ni2) and B-top forms with p symbolic
B = dict(zip(['s1v', 's2v', 'nr2', 'nr3', 'ni2'], (2, 4, 1, 3, 2)))
summ = {'names': names, 'guards': [str(g) for g in guards], 'elim': elim, 'L': L, 'polys': {}}
for w in range(9, L + 1):
    rows = []
    for f in by_pass[w]:
        dct = f.to_dict()
        bdeg = lambda m: sum(B.get(names[i], 0) * int(e) for i, e in enumerate(m))
        top = max(bdeg(m) for m in dct)
        rows.append({'terms': len(f), 'tdeg': int(f.total_degree()), 'bdeg': int(top),
                     'btop': [[[int(a) for a in m], str(c)] for m, c in dct.items() if bdeg(m) == top]})
    summ['polys']['stage%d' % w] = rows
json.dump(summ, open(os.path.join(OUT, 'coresym_L%d_summary.json' % L), 'w'))
print('guards', [str(g) for g in guards])
print('done %.1fs' % (time.time() - t0))
