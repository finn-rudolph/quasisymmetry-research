"""M52 core CHECK (instrumented copy of core.py; writes nothing): contents and pivot constants mod the primes used.
M52 core builder (copied from the prior-art probe core_iia_allow.py, prior/; algorithm unchanged).
Last updated 2026-11-19 09:20 by M52 (Claude Opus 5.5)
Top-down linear elimination (M43 core10_sym order) of M31's (AX) conditions with s0 = 0 ((ii-a)), (h0, g0) symbolic,
exact over Q.  Pivots: coefficients in (h0, g0) only, non-zero at p0; non-monomial pivot factors restricted to the
list ALLOWED (default '8*h0 + g0'), so the guards are exactly g0, h0, 8h0 + g0.
usage: core.py L protect(comma list, e.g. nr2) [p0 h,g] [order top|small]
Writes swarm/M52/work/core_iia_L<L>_<protect>_<order>_allow.json (polys as dicts over Q)."""
import sys, os, json, time
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp
from flint import fmpq, fmpz

L = int(sys.argv[1])
PROTECT = set(sys.argv[2].split(',')) if len(sys.argv) > 2 and sys.argv[2] else set()
P0 = [Fraction(v) for v in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['5/7', '13/3'])]
ORDER = sys.argv[4] if len(sys.argv) > 4 else 'top'
PARS = ('h0', 'g0')
OUTD = os.path.join(ROOT, 'swarm', 'M52', 'work')
os.makedirs(OUTD, exist_ok=True)


def rss():
    return [int(l.split()[1]) // 1024 for l in open('/proc/self/status') if l.startswith('VmRSS')][0]


CHECK_PRIMES = [65521, 65519, 101, 103, 107, 109, 113, 127, 131]
BAD = []
NPRIM = [0]


def prim(f):
    if f.is_zero():
        return f
    den = fmpz(1); num = fmpz(0)
    cs = f.coeffs()
    for co in cs:
        den = den.lcm(co.q)
    for co in cs:
        num = num.gcd(co.p * (den // co.q))
    NPRIM[0] += 1
    for q in CHECK_PRIMES:
        if num % q == 0:
            BAD.append(('content', q))
        if den % q == 0:
            BAD.append(('denominator', q))
    f = f * fmpq(den, num)
    return -f if f.leading_coefficient() < 0 else f


t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', '0', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
ctx, names, gen, ix = E.ctx, E.names, E.gen, E.ix
print('raw conditions: %d, %.1fs, RSS %d' % (len(E.conditions), time.time() - t0, rss()), flush=True)
pidx = [ix[n] for n in PARS]


def at_p0(c):
    val = Fraction(0)
    for mon, co in c.to_dict().items():
        t = Fraction(int(co.p), int(co.q))
        for i, n in enumerate(PARS):
            t *= P0[i] ** int(mon[pidx[i]])
        val += t
    return val


ALLOWED = os.environ.get('ALLOWED', '8*h0 + g0')
def par_only(c):
    if not all(names[i] in PARS for i, dg in enumerate(c.degrees()) if dg):
        return False
    if ALLOWED is None or len(c) == 1:
        return True
    co, fac = c.factor()
    return all(len(q) == 1 or str(prim(q)) in ALLOWED.split(';') for q, e in fac)


def is_mono(c):
    return len(c) == 1


guards = [gen['g0']]
polys = [(st, prim(f)) for st, lab, f in E.conditions]
vkey = lambda n: (-int(''.join(ch for ch in n if ch.isdigit()) or 0), n)
cand = sorted([n for n in names if n[0] in 'asn' and n != 's0' and n not in PROTECT], key=vkey)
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
W0 = int(os.environ.get('W0', '9'))
for w in range(W0, L + 1):
    changed = True
    while changed:
        changed = False
        polys = dedupe(polys)
        best = None
        for v in cand:
            iv = ix[v]
            for st, f in polys:
                if st > w or f.degrees()[iv] != 1:
                    continue
                cf = f.derivative(iv)
                if not par_only(cf):
                    continue
                if at_p0(cf) == 0:
                    continue
                if ORDER == 'top':
                    key = (0 if cf.is_constant() else (1 if is_mono(cf) else 2), st, len(cf), len(f))
                    # top-down: first candidate variable (highest index) that has any admissible pivot
                else:
                    key = (0 if is_mono(cf) else 1, len(cf), len(f))
                if best is None or key < best[0]:
                    best = (key, st, f, cf, v)
            if ORDER == 'top' and best is not None:
                break
        if best is None:
            continue
        _, st0, f, cf, v = best
        iv = ix[v]
        mono = is_mono(cf)
        if not cf.is_constant():
            for q, _e in cf.factor()[1]:
                q = prim(q)
                if all(str(q) != str(g_) for g_ in guards):
                    guards.append(q)
                    print('  NEW GUARD', q, flush=True)
        mg = -(f - cf * gen[v])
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
        elim.append((v, st0, str(cf), mono))
        for q in CHECK_PRIMES:
            cc = cf.content() if hasattr(cf, 'content') else None
            ccv = [int(co.p) for co in cf.coeffs()]
            from math import gcd
            gg = 0
            for x in ccv:
                gg = gcd(gg, x)
            if gg % q == 0:
                BAD.append(('pivot', v, q))
        cand.remove(v)
        print('  pass %d: elim %s (stage %d, pivot %s%s), %d polys, max terms %d, %.1fs, RSS %d MB' % (
            w, v, st0, cf, '' if mono else '  [NON-MONOMIAL]', len(polys), max(len(f) for s, f in polys),
            time.time() - t0, rss()), flush=True)
        changed = True
    polys = dedupe(polys)
    by_pass[w] = [f for st, f in polys if st <= w]


def used(ps):
    return [n for i, n in enumerate(names) if any(f.degrees()[i] for f in ps)]


out = {'names': names, 'p0': [str(x) for x in P0], 'guards': [str(g) for g in guards], 'elim': elim, 'L': L,
       'protect': sorted(PROTECT)}
for w in range(9, L + 1):
    ps = by_pass[w]
    vs = used(ps)
    out['stage%d' % w] = {'vars': vs, 'polys': [[[[int(a) for a in m], str(c)] for m, c in f.to_dict().items()] for f in ps]}
    print('pass', w, 'vars', vs, 'n', len(ps), 'tdeg', sorted(int(f.total_degree()) for f in ps),
          'terms', sorted(len(f) for f in ps), flush=True)
    for f in ps:
        dg = f.degrees()
        print('   terms %6d  tdeg %3d  deg(h0,g0) %s  jetvars %s' % (len(f), f.total_degree(),
              (dg[ix['h0']], dg[ix['g0']]), {names[i]: int(e) for i, e in enumerate(dg) if e and names[i] not in PARS}))
print('CHECK prim calls', NPRIM[0], 'bad', BAD)
if False: json.dump(out, open(os.path.join(OUTD, 'core_iia_L%d_%s_%s%s.json' % (L, '_'.join(sorted(PROTECT)) or 'none', ORDER, '_allow' if ALLOWED else '')), 'w'))
print('guards', [str(g) for g in guards])
print('done %.1fs RSS %d' % (time.time() - t0, rss()))
