"""M43 checker A (python-flint) for the exact slice certificate at p0 = (1, -2, 3/2).
1. Raw stage-<=10 conditions of (AX)(i) at p0 from the model's exporter (swarm/M31/qexp.py, QEng(10, '1','-2','3/2')).
2. Re-derives the slice core by its own implementation of the stage-pure substitution rule of swarm/M31/slices.py
   (constant pivots; per pass w = 9, 10 and candidate variable in M31's order, the pivot row is the one with smallest
   (stage, number of terms)); every substitution v = (c v - f)/c is exact, so each derived polynomial lies in the raw
   ideal and the raw zero set is isomorphic to the zero set of the derived core.  Records the pivot rows by label.
3. Checks that the derived stage-<=10 polynomials equal the certificate's g_i (M42's slice core, made primitive).
4. Parses the cofactor text runs/cert_p0_cof.out (written by cert_slice.py; sha256 in runs/cert_p0_recipe.json) and
   verifies sum_i a_i g_i == 1 exactly.  Conclusion: the raw stage-<=10 system at p0 has no solution over C.
usage: check_cert_flint.py [--fault]   (--fault perturbs one cofactor coefficient: the check must then FAIL)"""
import sys, os, json, time, hashlib, re
sys.set_int_max_str_digits(0)
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M31'))
import qexp
from flint import fmpq_mpoly_ctx, Ordering, fmpq, fmpz

t0 = time.time()
FAULT = '--fault' in sys.argv
E = qexp.QEng(10, '1', '-2', '3/2', verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
ctx, names, ix = E.ctx, E.names, E.ix
rows = [[st, lab, f] for st, lab, f in E.conditions]
print('raw conditions: %d, %.1fs' % (len(rows), time.time() - t0), flush=True)


def normal(f):
    """primitive integer multiple with positive leading coefficient (canonical up to scalar)"""
    if f.is_zero():
        return f
    cs = f.coeffs()
    den = fmpz(1)
    for c in cs:
        den = den * c.q // den.gcd(c.q)
    num = fmpz(0)
    for c in cs:
        num = num.gcd(c.p * (den // c.q))
    g = f * fmpq(den, num)
    return -g if g.leading_coefficient() < 0 else g


def stage_digit(n):
    d = ''.join(ch for ch in n if ch.isdigit())
    return int(d) if d else 0


cand = sorted([n for n in names if n[0] in 'asn' and n != 's0'], key=lambda n: (-stage_digit(n), n))
pivots = []
by_pass = {}
for w in (9, 10):
    while True:
        # remove zero rows and duplicates (keep first occurrence, lowest stage)
        seen = {}
        for r in rows:
            if r[2].is_zero():
                continue
            k = str(r[2])
            if k not in seen:
                seen[k] = r
            elif r[0] < seen[k][0]:
                seen[k][0] = r[0]
        rows = list(seen.values())
        done = False
        for v in cand:
            iv = ix[v]
            best = None
            for r in rows:
                st, lab, f = r
                if st > w or f.degrees()[iv] != 1:
                    continue
                cf = f.derivative(iv)
                if not cf.is_constant():
                    continue
                if best is None or (st, len(f)) < (best[0], len(best[2])):
                    best = r
            if best is None:
                continue
            st0, lab0, f0 = best
            c0 = f0.derivative(iv).coeffs()[0]
            expr = (ctx.gens()[iv] * c0 - f0) * (1 / c0)
            imgs = list(ctx.gens()); imgs[iv] = expr
            new = []
            for r in rows:
                if r is best:
                    continue
                st, lab, f = r
                if f.degrees()[iv]:
                    f = normal(f.compose(*imgs)); st = max(st, st0)
                new.append([st, lab, f])
            rows = new
            pivots.append((v, lab0, st0))
            cand.remove(v)
            done = True
            break
        if not done:
            break
    by_pass[w] = [r for r in rows if r[0] <= w and not r[2].is_zero()]
print('pivots:', [(v, lab) for v, lab, st in pivots], '%.1fs' % (time.time() - t0), flush=True)
der = by_pass[10]
X = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
used = sorted({names[i] for r in der for i, d in enumerate(r[2].degrees()) if d})
assert used == sorted(X), used
# 3. compare with the certificate's g_i
rec = json.load(open(os.path.join(HERE, 'runs', 'cert_p0_recipe.json')))
d = json.load(open(os.path.join(HERE, '..', 'M42', 'runs', 'core_1_m2_3o2_L10.json')))['stage10']
assert d['vars'] == X
cx = fmpq_mpoly_ctx.get(X, Ordering.degrevlex)
sub = [ix[n] for n in X]


def to_cx(f):
    return cx.from_dict({tuple(int(m[i]) for i in sub): c for m, c in f.to_dict().items()})


gs = []
for P in d['polys']:
    gs.append(normal(cx.from_dict({tuple(e): fmpq(*map(int, c.split('/'))) if '/' in c else fmpq(int(c)) for e, c in P})))
dern = [normal(to_cx(r[2])) for r in der]
match = []
for i, g in enumerate(gs):
    js = [j for j, h in enumerate(dern) if h == g]
    match.append(js)
print('derived stage-<=10 polys: %d; certificate polys matched (index of derived poly): %s' % (len(dern), match), flush=True)
assert all(len(m) == 1 for m in match) and len(dern) == len(gs), 'derived core differs from the certificate polys'
labels = [der[m[0]][1] for m in match]
json.dump({'pivots': pivots, 'g_labels': labels}, open(os.path.join(HERE, 'runs', 'cert_p0_pivots.json'), 'w'))
# 4. cofactors from text, identity
txt = open(os.path.join(HERE, 'runs', 'cert_p0_cof.out')).read()
h = hashlib.sha256(txt.encode()).hexdigest()
print('cofactor text sha256 %s (recipe: %s)' % (h, rec['sha256_cof_txt']), flush=True)
lines = txt.rstrip('\n').split('\n')
assert len(lines) == len(gs)
term = re.compile(r'^\((-?\d+)(?:/(\d+))?\)((?:\*[a-z0-9]+(?:\^\d+)?)*)$')
acc = cx.from_dict({})
fault_line = max(i for i, l in enumerate(lines) if l != '0')
for i, line in enumerate(lines):
    if line == '0':
        continue
    dd = {}
    for t in line.split('+('):
        t = t if t.startswith('(') else '(' + t
        m = term.match(t)
        assert m, t[:80]
        c = fmpq(int(m.group(1)), int(m.group(2)) if m.group(2) else 1)
        e = [0] * 5
        for fac in m.group(3).split('*')[1:]:
            nm, _, k = fac.partition('^')
            e[X.index(nm)] += int(k) if k else 1
        dd[tuple(e)] = dd.get(tuple(e), 0) + c
    if FAULT and i == fault_line:
        k0 = next(iter(dd)); dd[k0] = dd[k0] + 1
    acc += cx.from_dict(dd) * gs[i]
ok = acc == cx.from_dict({(0,) * 5: 1})
print('nonzero cofactors:', [i for i, l in enumerate(lines) if l != '0'])
print('IDENTITY sum a_i g_i == 1: %s   (fault injection: %s)   %.1fs' % (ok, FAULT, time.time() - t0))
