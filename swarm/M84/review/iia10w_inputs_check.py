"""Cluster-result check of M61/IIA10W, M84/MPLANE, M84/PCAPCK (swarm/M84/REVIEW.md, Addendum 2026-11-24): the inputs.
Last updated 2026-11-24 17:37 by the cluster-result checker (Claude Opus 5.5)

usage: swarm/sw run M84 swarm/M84/review/iia10w_inputs_check.py <scratch dir>     (about 1 min, 0.6 GB)

1. Regenerates the inputs with M61's generator (swarm/M61/cluster/gen.sh) at 65521 and 65519 and prints their sha256
   (to compare with the job logs: plane 8b94098f..., 276258d6...; line da614562..., 66ed1eb5...); lints them (qslib).
2. Writes flint's own text of the plane charts (swarm/M61/chart61.py --singular 1, written from the flint polynomials,
   not through qslib) and compares it with the .ms files, parsed by a parser written here (K40: one leg off qslib):
   the 23 rows term by term, and the last polynomial = zt*T - 1 with T = flint's target.
3. The inverse against fact b9112a7a: T = c * nr2^2 h0 g0 (8h0 + g0) L'(h0, g0, s1v^2, nr2^2) (Kummer weights 2 on
   s1v and nr2), L' = 64 h0^3 - 36 h0^2 g0 - 3 h0 g0^2 - h0 g0 s1v - 96 h0 nr2 - 8 g0 nr2 - 4 h0 (L = nr2 L' after
   s1 = nr2 s1v).
4. The chart over Q: chart61.py's steps for --spec plane --chart AN --ratio 1 (c17 dropped; a4v, a5v eliminated with
   unit pivots; dedupe; Kummer) redone in fmpq_mpoly; each row reduced mod p must equal the .ms row up to a non-zero
   scalar at both primes (so the two inputs are one rational system, prime aside); coefficients that vanish mod p are
   printed with their value over Q.
"""
import json, os, re, subprocess, sys, time
from fractions import Fraction
from flint import fmpq_mpoly_ctx, Ordering, fmpq

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
D = os.path.abspath(sys.argv[1])
PRIMES = (65521, 65519)
KUMMER = 'a2v=4,a3v=8,s1v=2,nr2=2,nr3=4'
TERM = re.compile(r'^([0-9]+)?((?:\*?[a-z][a-z0-9]*(?:\^[0-9]+)?)*)$')


def show(s):
    print(s.replace(D, '<dir>'), flush=True)


def parse_poly(txt, var, p):
    txt = re.sub(r'\s+', '', txt)
    if txt[0] not in '+-':
        txt = '+' + txt
    d = {}
    for sgn, body in re.findall(r'([+-])([^+-]+)', txt):
        m = TERM.match(body)
        assert m, body
        c = int(m.group(1)) if m.group(1) else 1
        e = [0] * len(var)
        for f in [x for x in m.group(2).split('*') if x]:
            n, _, k = f.partition('^')
            assert e[var.index(n)] == 0, ('repeated variable', body)
            e[var.index(n)] = int(k) if k else 1
        e = tuple(e)
        assert e not in d, ('like terms', body)
        d[e] = (-c if sgn == '-' else c) % p
    return {k: v for k, v in d.items() if v}


def read_ms(path):
    lines = open(path).read().split('\n')
    var, p = lines[0].strip().split(','), int(lines[1].strip())
    return var, p, [parse_poly(x, var, p) for x in ''.join(lines[2:]).split(',') if x.strip()]


def read_sing(path):
    t = open(path).read()
    m = re.search(r'ring R = (\d+), \(([^)]*)\), dp;', t)
    p, var = int(m.group(1)), [v.strip() for v in m.group(2).split(',')]
    items = t.split('ideal I =\n', 1)[1].split(';\nideal G', 1)[0].split(',\n')
    last = items[-1]
    assert last.startswith('zt*(') and last.endswith(')-1'), last[:40]
    return var, p, [parse_poly(x, var, p) for x in items[:-1]], parse_poly(last[4:-3], var, p)


def mul(a, b, p):
    r = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            r[e] = (r.get(e, 0) + ca * cb) % p
    return {k: v for k, v in r.items() if v}


def lin(terms, var, p):
    d = {}
    for c, mono in terms:
        e = [0] * len(var)
        for n, k in mono.items():
            e[var.index(n)] += k
        c = Fraction(c)
        d[tuple(e)] = (d.get(tuple(e), 0) + c.numerator * pow(c.denominator, -1, p)) % p
    return {k: v for k, v in d.items() if v}


# 1. generator, hashes, lint
gen, sing = os.path.join(D, 'gen'), os.path.join(D, 'sing')
os.makedirs(gen, exist_ok=True); os.makedirs(sing, exist_ok=True)
env = dict(os.environ, PYTHON=sys.executable, M61_SCR=sing)
for P in PRIMES:
    t = time.time()
    r = subprocess.run(['bash', 'swarm/M61/cluster/gen.sh', str(P), gen], cwd=ROOT, env=env, capture_output=True, text=True)
    show('gen.sh %d: rc %d, %.0f s' % (P, r.returncode, time.time() - t))
    for l in r.stdout.splitlines():
        if not l.startswith('CHART'):
            show('  ' + l)
    assert r.returncode == 0, r.stderr[-1000:]
    r = subprocess.run([sys.executable, '-B', 'swarm/M61/chart61.py', '--core', os.path.join(gen, 'core_iia_L10_nr2_top_allow.json'),
                        '--spec', 'plane', '--chart', 'AN', '--ratio', '1', '--p', str(P), '--kummer', KUMMER, '--outdir', sing,
                        '--out', 'iiaW_%d_AN' % P, '--singular', '1'], cwd=ROOT, env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-1000:]
    a, b = (open(os.path.join(x, 'iiaW_%d_AN.ms' % P), 'rb').read() for x in (gen, sing))
    show('  chart61 --singular %d: its .ms equals gen.sh\'s byte for byte: %s' % (P, a == b))
r = subprocess.run([sys.executable, '-m', 'qslib.msolve', 'lint'] + [os.path.join(gen, 'iiaW_%d_%s.ms' % (P, k)) for P in PRIMES for k in ('AN', 'l1')],
                   cwd=ROOT, env=env, capture_output=True, text=True)
show('lint (qslib) of the four inputs: rc %d: %s' % (r.returncode, r.stdout.strip().splitlines()[-1]))

# 2.-3. own parser against flint's text; the inverse against b9112a7a's L
files = {}
for P in PRIMES:
    var, p, polys = read_ms(os.path.join(gen, 'iiaW_%d_AN.ms' % P))
    svar, sp, srows, starget = read_sing(os.path.join(sing, 'iiaW_%d_AN.sing' % P))
    assert p == sp == P and var == svar, (p, sp, var, svar)
    rows, inv = polys[:-1], polys[-1]
    show('%d: variables %s, %d polynomials (header characteristic %d)' % (P, ','.join(var), len(polys), p))
    show('%d: 23 rows equal flint\'s text, same order and coefficients: %s' % (P, len(rows) == len(srows) and all(x == y for x, y in zip(rows, srows))))
    zi, zero = var.index('zt'), tuple([0] * len(var))
    assert inv.get(zero) == P - 1 and all(e == zero or e[zi] == 1 for e in inv)
    T = {tuple(0 if i == zi else x for i, x in enumerate(e)): c for e, c in inv.items() if e != zero}
    show('%d: last polynomial = zt*T - 1 with T = flint\'s target: %s (%d terms)' % (P, T == starget, len(T)))
    Lp = lin([(64, {'h0': 3}), (-36, {'h0': 2, 'g0': 1}), (-3, {'h0': 1, 'g0': 2}), (-1, {'h0': 1, 'g0': 1, 's1v': 2}),
              (-96, {'h0': 1, 'nr2': 2}), (-8, {'g0': 1, 'nr2': 2}), (-4, {'h0': 1})], var, P)
    G = mul(mul(lin([(1, {'h0': 1})], var, P), lin([(1, {'g0': 1})], var, P), P), lin([(8, {'h0': 1}), (1, {'g0': 1})], var, P), P)
    W = mul(mul(lin([(1, {'nr2': 2})], var, P), G, P), Lp, P)
    k0 = next(iter(W)); c = T[k0] * pow(W[k0], -1, P) % P
    show("%d: T = c * nr2^2 h0 g0 (8h0 + g0) L'(h0, g0, s1v^2, nr2^2) with b9112a7a's L': %s" % (P, set(W) == set(T) and all(T[k] == W[k] * c % P for k in W)))
    files[P] = (var, polys)
(va, A), (vb, B) = files[65521], files[65519]
show('65521 vs 65519: same variable order %s; same number of polynomials %s; rows whose support differs: %s'
     % (va == vb, len(A) == len(B), [(i, sorted(set(x) ^ set(y))) for i, (x, y) in enumerate(zip(A, B)) if set(x) != set(y)]))

# 4. the chart over Q
t0 = time.time()
d = json.load(open(os.path.join(gen, 'core_iia_L10_nr2_top_allow.json')))
names = d['names']
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
gens = ctx.gens(); gn = dict(zip(names, gens)); idx = {n: i for i, n in enumerate(names)}
polys = []
for k, t in enumerate(d['stage10']['polys']):
    dd = {}
    for m, c in t:
        num, _, den = c.partition('/')
        dd[tuple(m)] = fmpq(int(num), int(den) if den else 1)
    polys.append(('c%d' % k, ctx.from_dict(dd)))
img = list(gens)
for v in ('s1v', 'nr3'):
    img[idx[v]] = gn['nr2'] * gn[v]
rp = []
for l, g in polys:
    g = g.compose(*img)
    while True:
        q, r = divmod(g, gn['nr2'])
        if not r.is_zero():
            break
        g = q
    rp.append((l, g))
units = [gn['g0'], gn['h0'], 8 * gn['h0'] + gn['g0'], gn['nr2']]


def dedupe(ps):
    seen, out = set(), []
    for l, f in ps:
        if not f.is_zero():
            f = f / f.leading_coefficient()
            if str(f) not in seen:
                seen.add(str(f)); out.append((l, f))
    return out


def strip(f):
    for u in units:
        while not f.is_zero():
            q, r = divmod(f, u)
            if not r.is_zero():
                break
            f = q
    return f


def subst(ps, f, i, cpiv):
    mg = -(f - cpiv * gens[i])
    img0 = list(gens); img0[i] = ctx.from_dict({})
    new = []
    for l, h in ps:
        if h is f:
            continue
        dd = h.degrees()[i]
        if dd == 0:
            new.append((l, h)); continue
        acc, cur, fact = ctx.from_dict({}), h, 1
        for k in range(dd + 1):
            hk = cur.compose(*img0) / fact
            if not hk.is_zero():
                acc = acc + hk * mg ** k * cpiv ** (dd - k)
            cur = cur.derivative(i); fact *= k + 1
        acc = strip(acc)
        if not acc.is_zero():
            new.append((l, acc))
    return new


polys = dedupe(rp)
row17 = [(l, f) for l, f in polys if f.degrees()[idx['a6v']] > 0]
assert len(row17) == 1 and row17[0][0] == 'c17' and row17[0][1].degrees()[idx['a6v']] == 1
polys = [(l, f) for l, f in polys if l != 'c17']
for v, lab in (('a4v', 'c2'), ('a5v', 'c12')):
    f = [g for l, g in polys if l == lab][0]
    c = f.derivative(idx[v])
    assert f.degrees()[idx[v]] == 1 and not c.is_zero() and strip(c).total_degree() == 0, (v, lab)
    show('Q: %s eliminated via %s, pivot %s (a unit on the chart)' % (v, lab, c))
    polys = dedupe(subst(polys, f, idx[v], c))
assert all(f.degrees()[idx[v]] == 0 for l, f in polys for v in ('a4v', 'a5v', 'a6v'))
labels = [l for l, f in polys]
kimg = list(gens)
for item in KUMMER.split(','):
    v, k = item.split('=')
    kimg[idx[v]] = gens[idx[v]] ** int(k)
polys = [f.compose(*kimg) for l, f in polys]
show('Q: chart AN over Q, %d rows %s, %.1f s' % (len(polys), ','.join(labels), time.time() - t0))
for P in PRIMES:
    var, p, rows = read_ms(os.path.join(gen, 'iiaW_%d_AN.ms' % P))
    rows = rows[:-1]
    assert len(rows) == len(polys)
    msidx = [names.index(v) for v in var if v != 'zt']
    ok_all = True
    for j, (f, r) in enumerate(zip(polys, rows)):
        red, vanish = {}, []
        for e, c in f.to_dict().items():
            assert int(c.q) % P, 'denominator divisible by p'
            assert all(e[i] == 0 for i in range(len(names)) if i not in msidx)
            v = int(c.p) * pow(int(c.q), -1, P) % P
            ee = tuple(e[i] for i in msidx) + (0,)
            if v:
                red[ee] = v
            else:
                vanish.append((ee, str(c)))
        k0 = next(iter(r))
        sc = r[k0] * pow(red[k0], -1, P) % P if k0 in red else None
        ok = sc is not None and set(red) == set(r) and all(r[k] == red[k] * sc % P for k in r)
        ok_all &= ok
        if vanish or not ok:
            show('%d: row %d (%s): equal to the Q row mod p up to a scalar: %s; Q coefficients that vanish mod p: %s'
                 % (P, j, labels[j], ok, ['%s: %s' % x for x in vanish]))
    show('%d: every row of the input = (row of the Q chart) mod %d, up to a non-zero scalar: %s' % (P, P, ok_all))
