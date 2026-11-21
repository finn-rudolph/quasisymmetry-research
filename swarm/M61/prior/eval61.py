"""M61 prior-art check, idea I11's first test: the t-degree of the minimal polynomial of the separating form
w = 3 a2v + 5 a3v + 7 nr2 + 11 nr3 on the stage-9 variety V9 (all 12 stage-9 rows of M52's core, a4v, a5v kept as
unknowns, nr2 h0 g0 (8h0 + g0) inverted, as swarm/M52/engine.py) along a line (h0, g0) = (a + b t, c + d t) mod p,
reconstructed from point evaluations (msolve -P 1 at each point; w is the last variable).

For N points t_1..t_N the monic minimal polynomial m_t(w) = w^338 + sum_k c_k(t) w^k is computed; each c_k(t) is a
rational function of t.  Rational reconstruction of c_k from the first n values (n = 50, 100, ...) is checked
against all remaining values; the smallest n at which it reproduces every value is reported with deg num / deg den.
Last updated 2026-11-21 08:45 by the brief writer of M61 (Claude Opus 5.5)
usage: swarm/sw run M61 swarm/M61/prior/eval61.py --line a,b,c,d --n N [--ks 337,0,169] [--seed 1] [--p 65521]
Evidence: mod p at points (CLAIM-level measurement); the reconstruction is a degree measurement, not a result."""
import argparse, json, os, re, subprocess, sys, time, random
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from flint import nmod_mpoly_ctx, nmod_poly, Ordering, fmpz_mod_ctx, fmpz_mod_poly_ctx
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--line', required=True)
ap.add_argument('--n', type=int, default=400)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--ks', default='337,336,0,169')
ap.add_argument('--threads', type=int, default=1)
ap.add_argument('--save', default='')
ap.add_argument('--merge', default='')   # comma list of saved JSON files: reconstruct from their union, no evaluation
A = ap.parse_args()
p = A.p
F = fmpz_mod_ctx(p)
R = fmpz_mod_poly_ctx(F)
SCR = os.environ.get('M61_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m61')
os.makedirs(SCR, exist_ok=True)
core = json.load(open(os.path.join(ROOT, 'swarm', 'M52', 'work', 'core_iia_L10_nr2_top_allow.json')))
cn = core['names']
a, b, c, d = [int(x) % p for x in A.line.split(',')]
jet = ['a2v', 'a3v', 'a4v', 'a5v', 's1v', 'nr2', 'nr3']
names = ['t'] + jet + ['zt', 'w']
ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
G = ctx.gens()
gi = {n: G[i] for i, n in enumerate(names)}
T = gi['t']
himg, gimg = a + b * T, c + d * T
t0 = time.time()
polys = []
for terms in core['stage9']['polys']:
    f = ctx.from_dict({})
    for m, co in terms:
        num, _, den = co.partition('/')
        cf = int(num) * pow(int(den) if den else 1, -1, p) % p
        term = ctx.constant(cf)
        for i, e in enumerate(m):
            if e:
                n = cn[i]
                if n == 'h0':
                    term = term * himg ** e
                elif n == 'g0':
                    term = term * gimg ** e
                else:
                    term = term * gi[n] ** e
        f = f + term
    polys.append(f)
guard = himg * gimg * (8 * himg + gimg)
wlin = gi['w'] - (3 * gi['a2v'] + 5 * gi['a3v'] + 7 * gi['nr2'] + 11 * gi['nr3'])
print('line system built in %.1f s; degrees in t:' % (time.time() - t0), [f.degrees()[0] for f in polys], flush=True)
it = 0


def eval_at(tv):
    """monic minimal polynomial of w at t = tv (coefficient list, constant first), or None"""
    global it
    it += 1
    sub = [f.subs({0: tv}) for f in polys]
    F = [f for f in sub if not f.is_zero()] + [gi['zt'] * gi['nr2'] * guard.subs({0: tv}) - 1, wlin]
    vars_ = [n for n in names[1:]]
    path = os.path.join(SCR, 'ev_%d_%d.ms' % (os.getpid(), it % 4))
    msolve.write_input(path, F, p, vars_)
    r = subprocess.run(['msolve', '-f', path, '-o', path + '.out', '-P', '1', '-t', str(A.threads)],
                       capture_output=True, text=True, timeout=600, env=dict(os.environ, OMP_NUM_THREADS=str(A.threads)))
    txt = open(path + '.out').read() if os.path.exists(path + '.out') else ''
    for x in (path, path + '.out'):
        if os.path.exists(x):
            os.remove(x)
    m = re.search(r'\[1,\s*\[\[(\d+),\s*\[([^\]]*)\]', txt)
    if not m:
        return None
    co = [int(x) % p for x in m.group(2).split(',')]
    inv = pow(co[-1], -1, p)
    return [x * inv % p for x in co]


RX = None


def ratrec(xs, ys, n):
    """rational function N/D with deg N + deg D < n through (xs[:n], ys[:n]): Euclid on (prod(t - x), interpolant),
    stopped at deg remainder < n/2 (balanced degrees)"""
    M = R([1])
    for x in xs[:n]:
        M = M * R([(-x) % p, 1])
    P = interp(xs[:n], ys[:n], M)
    r0, r1 = M, P
    s0, s1 = R([0]), R([1])
    half = n // 2
    while not r1.is_zero() and r1.degree() >= half:
        q, r = divmod(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, s0 - q * s1
    if s1.is_zero():
        return None
    return r1, s1


def interp(xs, ys, M):
    """Lagrange interpolation mod p: sum y_i M/(t - x_i) / M'(x_i)"""
    dM = M.derivative()
    dv = dM.multipoint_evaluate([F(x) for x in xs])
    P = R([0])
    for x, y, dd in zip(xs, ys, dv):
        Q = M.exact_division(R([(-x) % p, 1]))
        P = P + Q * (F(y) / dd)
    return P


rng = random.Random(A.seed)
xs, vals = [], []
tt = time.time()
fails = 0
if A.merge:
    for fn in A.merge.split(','):
        D = json.load(open(fn))
        assert D['line'] == A.line and D['p'] == p
        for x, v in zip(D['xs'], D['vals']):
            if x not in xs:
                xs.append(x)
                vals.append(v)
    A.n = len(xs)
    print('merged %d evaluations' % len(xs), flush=True)
while len(xs) < A.n:
    tv = rng.randrange(1, p)
    if tv in xs:
        continue
    hv, gv = (a + b * tv) % p, (c + d * tv) % p
    if hv * gv * (8 * hv + gv) % p == 0:
        continue
    co = eval_at(tv)
    if co is None or len(co) != 339:
        fails += 1
        if fails > 20:
            raise SystemExit('too many failed evaluations (last degree %s)' % (None if co is None else len(co) - 1))
        continue
    xs.append(tv)
    vals.append(co)
    if len(xs) in (1, 10, 50) or len(xs) % 200 == 0:
        print('%d evaluations, %.2f s each, %d skipped' % (len(xs), (time.time() - tt) / len(xs), fails), flush=True)
if A.save:
    json.dump(dict(line=A.line, p=p, xs=xs, vals=vals), open(A.save, 'w'))
res = {}
for k in [int(x) for x in A.ks.split(',')]:
    ys = [v[k] for v in vals]
    found = None
    n = 50
    while n <= A.n - 20:
        rr = ratrec(xs, ys, n)
        if rr is not None:
            num, den = rr
            nv = num.multipoint_evaluate([F(x) for x in xs[n:]])
            dv = den.multipoint_evaluate([F(x) for x in xs[n:]])
            ok = all(int(dd) != 0 and int(nn) == int(dd) * y % p for nn, dd, y in zip(nv, dv, ys[n:]))
            if ok:
                found = dict(n=n, deg_num=num.degree(), deg_den=den.degree())
                break
        n += 50
    res[k] = found
    print('coefficient of w^%d: %s' % (k, found), flush=True)
print('EVAL', json.dumps(dict(line=A.line, n=A.n, sec_per_eval=round((time.time() - tt) / max(1, len(xs)), 2),
                              res=res)), flush=True)
