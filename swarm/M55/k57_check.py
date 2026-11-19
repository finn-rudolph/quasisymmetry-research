# Last updated 2026-11-19 10:55 by M55 (Claude Opus 5.5)
"""K57 check of the exact export against the output of M34's ORIGINAL ax0_par.py (run by m34_orig.py) at a prime p.
For each of the five target files <stem>_<f>.ms (f = ay, az, s1, uy3, uz3) written by ax0_par.py:
  rows = base equations, T2*gM - 1, T5*(product of the guards) - 1, T*f - 1   (ax0_par.py's order)
Compared with the exact export E (ax0_q.py over Q) reduced mod p:
  (1) base equations: equal as sets of polynomials up to non-zero scalars ('SET');
  (2) gM, the guard product and the target f: equal exactly ('EXACT') or up to a scalar;
  and the five files share the same base rows, T2 row and T5 row.
If (1) fails because M34's pivot path differs at this prime (32003: 52 equations instead of 47), --ideal k compares
at k random h0 in F_p the reduced Groebner bases (Singular, own text) of
  B_Q(h0) = (exact base mod p at h0, T2 gM_Q - 1)   and   B_34(h0) = (M34 base at h0, T2 gM_34 - 1)
and checks that every target is in both (normal form 0) -- the localised ideals the statement uses.
usage: k57_check.py EXPORT.json MSSTEM P [--ideal k]      (MSSTEM = .../AX0P2s10_p65521_L10)"""
import sys, os, re, json, random
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import nmod_mpoly_ctx, Ordering

TARGETS = ['ay', 'az', 's1', 'uy3', 'uz3']
expf, stem, P = sys.argv[1], sys.argv[2], int(sys.argv[3])
nideal = int(sys.argv[sys.argv.index('--ideal') + 1]) if '--ideal' in sys.argv else 0
import lzma
E = json.loads(lzma.open(expf).read() if expf.endswith('.xz') else open(expf).read())
names = E['names']


def read_ms(fn):
    L = open(fn).read().split('\n')
    vs = L[0].strip().split(',')
    assert int(L[1]) == P, (fn, L[1])
    rows = '\n'.join(L[2:]).strip().rstrip(',').split(',\n')
    return vs, rows


def parse(s, ctx, vs):
    d = {}
    for term in s.replace('\n', '').split('+'):
        parts = term.split('*')
        if re.fullmatch(r'\d+', parts[0]):
            c, mons = int(parts[0]), parts[1:]
        else:
            c, mons = 1, parts
        e = [0] * len(vs)
        for m in mons:
            v, _, k = m.partition('^')
            e[vs.index(v)] += int(k) if k else 1
        d[tuple(e)] = (d.get(tuple(e), 0) + c) % P
    return ctx.from_dict({k: v for k, v in d.items() if v})


def exact_modp(terms, ctx, vs):
    d = {}
    for e, c in terms.items():
        e = [int(x) for x in e.split(',')]
        ee = [0] * len(vs)
        for j, n in enumerate(names):
            if e[j]:
                ee[vs.index(n)] = e[j]
        c = Fraction(c)
        d[tuple(ee)] = (d.get(tuple(ee), 0) + c.numerator * pow(c.denominator, -1, P)) % P
    return ctx.from_dict({k: v for k, v in d.items() if v})


def monic(f):
    return f * pow(int(f.leading_coefficient()), -1, P)


def strip_var(f, ctx, vs, v):
    """f = v * g + c0 (c0 constant)  ->  (g, c0)"""
    j = vs.index(v)
    g, c0 = {}, 0
    for m, c in f.to_dict().items():
        if m[j] == 1:
            mm = list(m); mm[j] = 0
            g[tuple(mm)] = int(c)
        elif sum(m) == 0:
            c0 = int(c)
        else:
            raise AssertionError('unexpected term in the %s row: %s' % (v, m))
    return ctx.from_dict(g), c0


files = {f: read_ms('%s_%s.ms' % (stem, f)) for f in TARGETS}
vs = files['ay'][0]
assert all(files[f][0] == vs for f in TARGETS), 'variable lists differ between the target files'
ctx = nmod_mpoly_ctx.get(vs, P, Ordering.degrevlex)
nb = None
base_ref = None
ok_all = True
for f in TARGETS:
    _, rows = files[f]
    polys = [parse(r, ctx, vs) for r in rows]
    tag = [r.split('*')[1] if re.fullmatch(r'\d+', r.split('*')[0]) else r.split('*')[0] for r in rows]
    iT2 = [i for i, r in enumerate(rows) if 'T2' in r]
    iT5 = [i for i, r in enumerate(rows) if 'T5' in r]
    iT = [i for i, r in enumerate(rows) if re.search(r'(^|\*|\+)T(\*|\+|\^|$)', r.replace('\n', ''))]
    assert len(iT2) == 1 and len(iT5) == 1 and len(iT) == 1, (f, iT2, iT5, iT)
    base = [p for i, p in enumerate(polys) if i not in iT2 + iT5 + iT]
    if base_ref is None:
        base_ref = base
        nb = len(base)
        gm34, c2 = strip_var(polys[iT2[0]], ctx, vs, 'T2')
        g534, c5 = strip_var(polys[iT5[0]], ctx, vs, 'T5')
        assert c2 == P - 1 and c5 == P - 1
        A = sorted(str(monic(exact_modp(t, ctx, vs))) for t in E['equations'])
        B = sorted(str(monic(q)) for q in base)
        base_eq = A == B
        gmQ = exact_modp(E['gM'], ctx, vs)
        gq = ctx.from_dict({(0,) * len(vs): 1})
        for g in E['guards']:
            assert g == 'h', g                       # the exact export's guard list is {h}
            gq = gq * ctx.gens()[vs.index('h')]
        print('p = %d: base equations: exact %d, M34 %d: %s' % (P, len(E['equations']), len(base),
                                                               'SET-EQUAL (up to scalars)' if base_eq else 'DIFFERENT'))
        print('p = %d: gM: %s; guard product: exact %s, M34 %s: %s' % (
            P, 'EXACT' if gmQ == gm34 else ('up to scalar' if monic(gmQ) == monic(gm34) else 'DIFFERENT'),
            gq, g534, 'EXACT' if gq == g534 else 'DIFFERENT'))
        ok_all &= (gq == g534)
    else:
        assert len(base) == nb and all(a == b for a, b in zip(base, base_ref)), 'base rows differ between files'
        g2, _ = strip_var(polys[iT2[0]], ctx, vs, 'T2')
        assert g2 == gm34, 'T2 rows differ between files'
    ft, ct = strip_var(polys[iT[0]], ctx, vs, 'T')
    assert ct == P - 1
    fq = exact_modp(E['targets'][f], ctx, vs)
    st = 'EXACT' if fq == ft else ('up to scalar' if monic(fq) == monic(ft) else 'DIFFERENT')
    print('p = %d: target %-3s: %s (exact %d terms, M34 %d terms)' % (P, f, st, len(fq), len(ft)))
    files[f] = (ft, fq, st)
if base_eq:
    ok_all &= monic(gmQ) == monic(gm34) and all(files[f][2] != 'DIFFERENT' for f in TARGETS)
    print('RESULT p = %d: %s' % (P, 'EXPORT = M34 ORIGINAL (equations as sets up to scalars, gM, guard, five targets)'
                                 if ok_all else 'MISMATCH'))
    sys.exit(0 if ok_all else 1)
if not nideal:
    print('RESULT p = %d: base equations differ as sets (other pivot path); rerun with --ideal k' % P)
    sys.exit(1)
# ---- ideal-level comparison at random h0 (Singular, own text)
from singrun import run
unk = [v for v in vs if v not in ('T', 'T2', 'T5', 'h')]
ih = vs.index('h')


def sing(f, h0):
    out = []
    for m, c in f.to_dict().items():
        c = int(c) * pow(h0, m[ih], P) % P
        if not c:
            continue
        mon = '*'.join('%s^%d' % (v, k) for v, k in zip(vs, m) if k and v != 'h')
        out.append('%d%s' % (c, '*' + mon if mon else ''))
    return '+'.join(out) or '0'


rng = random.Random(11)
okI = True
for a in range(nideal):
    h0 = rng.randrange(1, P)
    s = ['ring r = %d, (%s,T2), dp;' % (P, ','.join(unk)), 'option(redSB);']
    s.append('ideal BQ = %s,\nT2*(%s)-1;' % (',\n'.join(sing(exact_modp(t, ctx, vs), h0) for t in E['equations']),
                                             sing(gmQ, h0)))
    s.append('ideal B34 = %s,\nT2*(%s)-1;' % (',\n'.join(sing(q, h0) for q in base_ref), sing(gm34, h0)))
    s.append('ideal GQ = std(BQ); ideal G34 = std(B34);')
    s.append('print("NF34inQ " + string(size(reduce(G34, GQ)))); print("NFQin34 " + string(size(reduce(GQ, G34))));')
    s.append('print("DIMQ " + string(dim(GQ))); print("SIZEQ " + string(size(GQ)));')
    for f in TARGETS:
        s.append('print("T %s " + string(reduce(%s, GQ) == 0) + " " + string(reduce(%s, G34) == 0));' % (
            f, sing(files[f][1], h0), sing(files[f][0], h0)))
    s.append('quit;')
    sf = os.path.join(HERE, 'work', 'k57_%d_%d.sing' % (P, a))
    open(sf, 'w').write('\n'.join(s) + '\n')
    rc, el, peak, why = run(sf, sf + '.out', 600, 2.7)
    txt = open(sf + '.out').read().split('\n')
    get = lambda k: [l for l in txt if l.startswith(k)]
    errs = [l for l in txt if l.lstrip().startswith('?')]
    good = (rc == 0 and not why and not errs and get('NF34inQ') == ['NF34inQ 0'] and get('NFQin34') == ['NFQin34 0']
            and all(l.endswith('1 1') for l in get('T ')) and len(get('T ')) == 5)
    print('p = %d, h0 = %d: %s %s %s %s targets (exact, M34) in the ideal: %s  -> %s (%.1f s)' % (
        P, h0, get('NF34inQ'), get('NFQin34'), get('DIMQ'), get('SIZEQ'), [l[2:] for l in get('T ')],
        'IDEALS EQUAL' if good else 'FAILED', el))
    okI &= good
print('RESULT p = %d: %s' % (P, ('localised ideals (base + T2 gM - 1) EQUAL at %d random h0, five targets in both; '
                                 'guard product equal' % nideal) if okI and ok_all else 'MISMATCH'))
sys.exit(0 if okI and ok_all else 1)
