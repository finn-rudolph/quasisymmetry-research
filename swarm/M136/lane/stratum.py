"""M136: exact stratified inputs of the symmetric level-5 system at the top (all constants unknown), stratum j = 1..4.

The m-system along the orbit is linear: rows r_n = (R_FFF,n, R_FGG,n | R_0,n), n = 0..nmax (L5_W12 at Fix and its
derivatives). Exact chain (lane/chain.py, lane/degenerate.py; mod p, polynomial identities):
  S1 (generic): the 2x2 coefficient minor of rows 0, 1 is c * KC1 * gam^3 * bet^16.
  S_j (KC1 = ... = KC_(j-1) = 0): rows 1..j-1 have coefficient parts proportional to row 0 (factor lambda_r, a
       polynomial in gam, bet), giving pure conditions E_r = R_0,r - lambda_r R_0,0; the minor of rows 0, j is
       KC_j times a unit (a constant times a monomial in gam, bet).
On S_j^o = S_j minus {KC_j = 0} the consistency of rows 0..nmax is therefore EQUIVALENT to
  E_1 = ... = E_(j-1) = 0 and det(r_0, r_j, r_n) = 0 for j < n <= nmax.
KC_1..KC_(j-1) are imposed by substitution: hF (KC1), rho (KC2), hFF (KC3), lGG (KC4); each is affine in its variable
with a unit coefficient on the stratum. Equations: N_2..N_Kxi (X^j Xi_4 at Fix) and the above; guard gam*bet; target
KC_j (restricted, units stripped). [1] for j = 1..4 (two primes) = no non-Killing point of V5 (on gam bet != 0).

Usage: stratum.py PICKLE J OUTDIR [--Kxi 6] [--nmax 7] [--gw 4] [--kinds rab,main] [--run SEC --threads 4 --linalg 44]
"""
import argparse, pickle, sys
from pathlib import Path
from flint import nmod_mpoly_ctx
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('pickle'); ap.add_argument('j', type=int); ap.add_argument('out')
ap.add_argument('--Kxi', type=int, default=6); ap.add_argument('--nmax', type=int, default=7)
ap.add_argument('--gw', type=int, default=4); ap.add_argument('--kinds', default='rab')
ap.add_argument('--run', type=int, default=0); ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--linalg', type=int, default=None); ap.add_argument('--maxgb', type=float, default=2.6)
ap.add_argument('--tag', default='')
ap.add_argument('--minors', default='', help='extra equations: 3x3 minors of the augmented rows, e.g. 023,024,123 (necessary everywhere; kill the spurious sets of fixed pivots)')
ap.add_argument('--hyper', default=None, help='random hyperplane slice: this unknown := random affine form in the other unknowns of the stratum (seed --seed); [1] then excludes every positive-dimensional non-Killing component of the stratum')
ap.add_argument('--echart', action='store_true', help='replace the target variable of KC_j (hF, rho, hFF, lGG) by e = KC_j (unit coefficient); target e')
ap.add_argument('--plane', type=int, default=0, help='rung: the free constants on a random integer plane of this dimension (seed --seed); a ladder rung, not the top')
ap.add_argument('--seed', type=int, default=7)
ap.add_argument('--dumpeqs', default=None, help='pickle the equations (dicts over the 8 top names), labels, target')
ap.add_argument('--lam', action='store_true', help='chart Lam = lFF + omF^2 + gam^2 lGG (stored in the lFF slot; J\' at Fix contains lFF, lGG only so); KC4 is then affine in Lam with a unit coefficient, free of lGG')
ap.add_argument('--fix', default=None, help='name=value,... : fix these unknowns (a slice; not a decision)')
ap.add_argument('--drop', default='', help='comma list of equation labels to drop (e.g. D3,D4: a control)')
ap.add_argument('--hrows', default='', help='add the level-5 H rows of the dump (build_l5.py --hrows): with m eliminated by the pivot rows 0, j, each H row is a 3-vector in (hFFF, hFFFF, 1); equations G = 3x3 minors (pivot pair + each other row), e.g. ALL or L5_H22:0,L5_H13:0,..')
ap.add_argument('--hpairs', type=int, default=1, help='number of pivot pairs for the H minors')
ap.add_argument('--blowup', action='store_true', help='with --kcchart: blow up the Killing locus {e_j = .. = e_4 = 0} of stratum j in the chart e_j != 0: e_k := e_j w_k (k > j, w_k in e_k\'s slot), and divide every equation by its power of e_j (strict transforms)')
ap.add_argument('--kcchart', action='store_true', help='chart (gam, bet, e1, e2, e3, omF, lFF, e4): e_i = KC_i replaces hF, rho, hFF, lGG (each affine with a unit coefficient after the previous ones); e_i stored in the replaced slot')
ap.add_argument('--order', default=None, help='comma list: msolve variable order (default: gam,bet,... as in the dump)')
args = ap.parse_args()
dd = pickle.load(open(args.pickle, 'rb'))
names = dd['names']; p = dd['p']
assert tuple(names) == ('gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG'), 'top-rung dump needed'
assert max(dd['rows']) >= args.nmax and max(dd['N']) >= args.Kxi
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
gam, bet = G[0], G[1]
KC = [ctx.from_dict(f) for f in dd['KC']]
rows = {k: [ctx.from_dict(x) for x in dd['rows'][k]] for k in range(args.nmax + 1)}
N = {k: ctx.from_dict(dd['N'][k]) for k in range(2, args.Kxi + 1, 2)}
J = args.j
assert 1 <= J <= 4
H = []
if args.hrows:
    assert not (args.lam or args.echart or args.kcchart), 'H rows: default chart only'
    hsel = [(nm, k) for nm, v in dd['hrows'].items() for k in range(len(v))] if args.hrows == 'ALL' else \
        [(x.split(':')[0], int(x.split(':')[1])) for x in args.hrows.split(',')]
    H = [((nm, k), [ctx.from_dict(x) for x in dd['hrows'][nm][k]]) for nm, k in hsel]
    H = [(lb, h) for lb, h in H if not all(x.is_zero() for x in h)]
if args.lam:
    ls = list(G); ls[ix['lFF']] = G[ix['lFF']] - G[ix['omF']] ** 2 - G[ix['gam']] ** 2 * G[ix['lGG']]
    rows = {k: [x.compose(*ls, ctx=ctx) for x in v] for k, v in rows.items()}
    N = {k: f.compose(*ls, ctx=ctx) for k, f in N.items()}
    KC = [f.compose(*ls, ctx=ctx) for f in KC]


def subst(f, var, num, den, D=None):
    j = ix[var]
    if D is None:
        D = f.degrees()[j]
    parts = {}
    for e, c in f.to_dict().items():
        ee = tuple(0 if i == j else x for i, x in enumerate(e))
        parts.setdefault(e[j], {})[ee] = c
    out = ctx.constant(0)
    for k, dct in parts.items():
        out += ctx.from_dict(dct) * num ** k * den ** (D - k)
    return out


def strip_units(f):
    d = f.to_dict()
    if not d:
        return f
    m0 = [min(e[i] for e in d) for i in range(2)]
    return ctx.from_dict({(e[0] - m0[0], e[1] - m0[1]) + e[2:]: c for e, c in d.items()})


def is_unit(f):
    return len(f) == 1 and all(x == 0 for x in f.degrees()[2:])


if args.kcchart:
    assert not args.lam and not args.echart
    for i, var in enumerate(('hF', 'rho', 'hFF', 'lGG')):
        kc = strip_units(KC[i]); jv = ix[var]; cf = kc.derivative(jv)
        assert kc.degrees()[jv] == 1 and is_unit(cf), (var, cf)
        num, den = G[jv] - (kc - cf * G[jv]), cf
        rows = {k: [subst(x, var, num, den, max(y.degrees()[jv] for y in v)) for x in v] for k, v in rows.items()}
        N = {k: subst(f, var, num, den) for k, f in N.items()}
        KC = [subst(f, var, num, den) for f in KC]
    print('  kcchart: hF, rho, hFF, lGG replaced by e1..e4 = KC1..KC4', flush=True)
subs_vars = ('hF', 'rho', 'hFF', 'lFF' if args.lam else 'lGG')[:J - 1]
for i, var in enumerate(subs_vars):
    kc = strip_units(KC[i])
    jv = ix[var]
    coef = kc.derivative(jv)
    assert kc.degrees()[jv] == 1 and is_unit(coef), (var, coef)
    num, den = -(kc - coef * G[jv]), coef
    rows = {k: [subst(x, var, num, den, max(y.degrees()[jv] for y in v)) for x in v] for k, v in rows.items()}
    N = {k: subst(f, var, num, den) for k, f in N.items()}
    KC = [subst(f, var, num, den) for f in KC]
    H = [(lb, [subst(x, var, num, den, max(y.degrees()[jv] for y in h)) for x in h]) for lb, h in H]
r0 = rows[0]
E = []
for r in range(1, J):
    lam, rem = divmod(rows[r][0], r0[0])
    assert rem.is_zero(), 'row %d not proportional' % r
    assert (rows[r][1] - lam * r0[1]).is_zero(), 'row %d not proportional (col 2)' % r
    E.append(strip_units(rows[r][2] - lam * r0[2]))
mu = r0[0] * rows[J][1] - r0[1] * rows[J][0]
kcj = strip_units(KC[J - 1])
q, rem = divmod(strip_units(mu), kcj)
assert rem.is_zero() and is_unit(q), 'pivot minor is not KC_%d times a unit' % J
print('stratum %d: pivot minor of rows 0, %d = KC%d * (%s): checked' % (J, J, J, q), flush=True)
if args.echart:
    var = ('hF', 'rho', 'hFF', 'lFF' if args.lam else 'lGG')[J - 1]
    jv = ix[var]
    cf = kcj.derivative(jv)
    assert kcj.degrees()[jv] == 1 and is_unit(cf), (var, cf)
    num, den = G[jv] - (kcj - cf * G[jv]), cf          # var = (e - rest)/coef, e stored in var's slot
    rows = {k: [subst(x, var, num, den, max(y.degrees()[jv] for y in v)) for x in v] for k, v in rows.items()}
    N = {k: subst(f, var, num, den) for k, f in N.items()}
    KC = [subst(f, var, num, den) for f in KC]
    r0 = rows[0]
    E = []
    for r in range(1, J):
        lam_, rem = divmod(rows[r][0], r0[0])
        assert rem.is_zero()
        E.append(strip_units(rows[r][2] - lam_ * r0[2]))
    kcj = G[jv]
    print('  echart: %s replaced by e = KC%d' % (var, J), flush=True)


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]))


D = [strip_units(det3(r0, rows[J], rows[n])) for n in range(J + 1, args.nmax + 1)]
eqs = [strip_units(f) for f in N.values()] + E + D
labels = ['N%d' % k for k in N] + ['E%d' % r for r in range(1, J)] + ['D%d' % n for n in range(J + 1, args.nmax + 1)]
for tr in [t for t in args.minors.split(',') if t]:
    i_, j_, k_ = (int(c) for c in tr)
    mnr = det3(rows[i_], rows[j_], rows[k_])
    if mnr.is_zero():
        print('  minor %s vanishes identically on the stratum: skipped' % tr, flush=True)
        continue
    eqs.append(strip_units(mnr)); labels.append('M' + tr)
if H:
    rj = rows[J]
    A1 = r0[1] * rj[2] - r0[2] * rj[1]
    A2 = r0[2] * rj[0] - r0[0] * rj[2]
    mu_ = r0[0] * rj[1] - r0[1] * rj[0]
    red = []
    for lb, h in H:     # h = (c_mFFF, c_mFGG, c_hFFF, c_hFFFF, c_1); m = (A1, A2)/mu from rows 0, j
        v = [h[2], h[3], h[0] * A1 + h[1] * A2 + h[4] * mu_]
        red.append(('%s%d' % (lb[0][-3:], lb[1]), v))
    print('  H rows used: %s' % [lb for lb, _ in red], flush=True)
    pairs = []
    for a_ in range(len(red)):
        for b_ in range(a_ + 1, len(red)):
            mn = red[a_][1][0] * red[b_][1][1] - red[a_][1][1] * red[b_][1][0]
            if not mn.is_zero() and len(pairs) < args.hpairs:
                pairs.append((a_, b_))
                print('  H pivot pair %s, %s: 2x2 minor %d terms, degree %d' % (red[a_][0], red[b_][0], len(mn), mn.total_degree()), flush=True)
    seen = set()
    for a_, b_ in pairs:
        for c_ in range(len(red)):
            if c_ in (a_, b_):
                continue
            key = tuple(sorted((a_, b_, c_)))
            if key in seen:
                continue
            seen.add(key)
            gg = det3(red[a_][1], red[b_][1], red[c_][1])
            if gg.is_zero():
                print('  G(%s,%s,%s) vanishes identically' % (red[a_][0], red[b_][0], red[c_][0]), flush=True)
                continue
            eqs.append(strip_units(gg)); labels.append('G%s_%s_%s' % (red[a_][0], red[b_][0], red[c_][0]))
if args.blowup:
    assert args.kcchart
    slots = [ix[v] for v in ('hF', 'rho', 'hFF', 'lGG')]
    jv = slots[J - 1]
    bm = list(G)
    for k in range(J, 4):
        bm[slots[k]] = G[jv] * G[slots[k]]

    def strict(f):
        f = f.compose(*bm, ctx=ctx)
        d = f.to_dict()
        m = min(e[jv] for e in d)
        return ctx.from_dict({tuple(x - m if i == jv else x for i, x in enumerate(e)): c for e, c in d.items()}), m
    neq = []
    for lb, f in zip(labels, eqs):
        g_, m = strict(f)
        neq.append(strip_units(g_))
        print('  blowup %s: divided by e%d^%d -> %d terms, degree %d' % (lb, J, m, len(g_), g_.total_degree()), flush=True)
    eqs = neq
    KC = [f.compose(*bm, ctx=ctx) for f in KC]
fixd = dict((kv.split('=')[0], int(kv.split('=')[1]) % p) for kv in args.fix.split(',')) if args.fix else {}
if fixd:
    fa = [ctx.constant(fixd[n]) if n in fixd else G[i] for i, n in enumerate(names)]
    eqs = [f.compose(*fa, ctx=ctx) for f in eqs]
    kcj = kcj.compose(*fa, ctx=ctx)
    KC = [f.compose(*fa, ctx=ctx) for f in KC]
drop = set(x for x in args.drop.split(',') if x)
eqs = [f for lb, f in zip(labels, eqs) if lb not in drop]
labels = [lb for lb in labels if lb not in drop]
keep = [n for n in names if n not in subs_vars and n not in fixd]
if args.order:
    assert sorted(args.order.split(',')) == sorted(keep), keep
    keep = args.order.split(',')
kidx = [ix[n] for n in keep]
for f in eqs + [kcj]:
    for n in tuple(subs_vars) + tuple(fixd):
        assert f.degrees()[ix[n]] == 0


def proj(f):
    return {tuple(e[i] for i in kidx): c for e, c in f.to_dict().items()}


fv = list(keep)
if args.hyper:
    import random as _r
    assert not args.plane and args.hyper in keep
    rg = _r.Random(args.seed)
    others = [n for n in keep if n != args.hyper]
    coef = {n: rg.randrange(1, p) for n in others}; c0 = rg.randrange(1, p)
    fv = others
    ctx2 = nmod_mpoly_ctx.get(fv, modulus=p)
    G2 = ctx2.gens(); i2 = {n: i for i, n in enumerate(fv)}
    lin = ctx2.constant(c0) + sum((G2[i2[n]] * coef[n] for n in others), ctx2.constant(0))
    mp = [lin if n == args.hyper else (G2[i2[n]] if n in i2 else ctx2.constant(0)) for n in names]
    print('  hyperplane: %s = %d + %s' % (args.hyper, c0, coef), flush=True)

    def proj(f):  # noqa: F811
        return f.compose(*mp, ctx=ctx2).to_dict()
if args.plane:
    import random as _r
    CON = ('hF', 'hFF', 'omF', 'lFF', 'lGG')
    free = [n for n in keep if n in CON]
    assert args.plane < len(free)
    rg = _r.Random(args.seed)
    a = {n: rg.choice([-1, 1]) * rg.randrange(1, 10 ** 6) for n in free}
    b = [{n: rg.choice([-1, 1]) * rg.randrange(1, 10 ** 6) for n in free} for _ in range(args.plane)]
    fv = [n for n in keep if n not in CON] + ['t%d' % (l + 1) for l in range(args.plane)]
    ctx2 = nmod_mpoly_ctx.get(fv, modulus=p)
    G2 = ctx2.gens(); i2 = {n: i for i, n in enumerate(fv)}
    mp = []
    for n in names:
        if n in free:
            mp.append(ctx2.constant(a[n] % p) + sum((G2[i2['t%d' % (l + 1)]] * (b[l][n] % p) for l in range(args.plane)), ctx2.constant(0)))
        elif n in fv:
            mp.append(G2[i2[n]])
        else:
            mp.append(ctx2.constant(0))
    print('  plane: %s = a + sum t_l b_l, a = %s, b = %s' % (free, a, b), flush=True)

    def proj(f):  # noqa: F811
        return f.compose(*mp, ctx=ctx2).to_dict()


for lb, f in zip(labels, eqs):
    dg = f.degrees()
    aff = []
    for n in keep:
        if dg[ix[n]] == 1:
            cf = f.derivative(ix[n])
            aff.append('%s(coef %s)' % (n, ('unit' if is_unit(cf) else '%d terms' % len(cf))))
    print('  %s: %d terms, total degree %d; per var %s; affine in %s' % (
        lb, len(f), f.total_degree(), ','.join('%s%d' % (n, dg[ix[n]]) for n in keep), aff), flush=True)
print('  target KC%d: %s' % (J, kcj if len(kcj) < 20 else '%d terms' % len(kcj)), flush=True)
if args.dumpeqs:
    pickle.dump({'labels': labels, 'eqs': [f.to_dict() for f in eqs], 'target': kcj.to_dict(), 'names': names,
                 'subs': subs_vars, 'lam': args.lam, 'fix': fixd}, open(args.dumpeqs, 'wb'))
out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
tag = 'S%d_p%d_X%d_R%d_g%d%s%s%s%s' % (J, p, args.Kxi, args.nmax, args.gw, '_lam' if args.lam else '', ('_e' if args.echart else (('_kcb' if args.blowup else '_kc') if args.kcchart else '')) + ('_H%d' % args.hpairs if args.hrows else ''), '_d%d_s%d' % (args.plane, args.seed) if args.plane else ('_h%s_s%d' % (args.hyper, args.seed) if args.hyper else ''), args.tag)
guard = {tuple(1 if n in ('gam', 'bet') else 0 for n in fv): 1}
files = []
for kind in args.kinds.split(','):
    path = out / ('%s_%s.ms' % (tag, kind))
    kills = [strip_units(f) for f in KC[J - 1:]]
    pl = {'rab': eqs, 'main': eqs, 'kill': kills, 'ctl': eqs + kills}[kind]
    w = msolve.write_input(str(path), [proj(f) for f in pl], p, fv, guards=[guard],
                           target=proj(kcj) if kind == 'rab' else None, guard_weight=args.gw, target_weight=args.gw,
                           keep_unused=True, aux_last=True)
    print('%s: %d polys, %d variables, sha256 %s, lint %s' % (path.name, w.n_polys, len(fv) + 1 + (kind == 'rab'),
                                                           w.sha256[:16], msolve.lint_file(str(path)).summary()), flush=True)
    files.append(path)
res = {}
if args.run:
    for path in files:
        try:
            ex = 'kill' in path.name or 'ctl' in path.name
            r = msolve.run_msolve(str(path), timeout=args.run, mode='g2' if ex else 'g1', threads=args.threads,
                                  linalg=2 if ex else args.linalg, max_rss_gb=args.maxgb)
            print('RUN %s: %s' % (path.name, r.summary()), flush=True)
            res[path.name.rsplit('_', 1)[1]] = r
        except Exception as e:  # noqa: BLE001
            print('RUN %s: no answer (%s: %s)' % (path.name, type(e).__name__, e), flush=True)
if 'kill.ms' in res and 'ctl.ms' in res:
    print('CONTROL kill == ctl (reduced bases): %s' % (res['kill.ms'].answer.basis == res['ctl.ms'].answer.basis), flush=True)
