"""M136 lane copy of the brief writer's generator (brief/build_l5.py), extended by --top (the five symmetric
constants themselves as unknowns: the top rung without a plane) and --dump (pickle of the polynomials).
Original docstring: M136 brief writer, first test, part 3: polynomial inputs of the stellarator-symmetric level-5 system on Fix (k = 1)
and a feasibility probe of elimination (msolve) at rung 0 (constants fixed) and rung 1 (constants on a random line).

Symbolic prolongation as in M132's census_slice.py `build` (X64 export r4_exact.json; rational functions num/den
with monomial den), extended by the level-5 W row L5_W12 of X73's export (res_L45.json): jets Q_j = D^(j-2) Q2,
u0 = 1/K0. Symmetric unknowns m = (mFFF, mFGG) (mFFG = mGGG = 0). On Fix the W rows give one new condition per order
n >= 2 (test2_count.txt). Here: W_n = det [[R_FFF,0 R_FGG,0 R_0,0],[R_FFF,1 R_FGG,1 R_0,1],[R_FFF,n R_FGG,n R_0,n]]
(R_x,n the n-th derivative of the m_x-part of L5_W12 at the Fix point; necessary for consistency, also off the
guard), monomial content removed. Equations: N_2, N_4 (X^j Xi_4), W_2..W_nmax; guard gam*bet; target sum c_i KC_i.

Usage: build_l5.py --d 0|1 --seed S --p P --nmax 4 --Kxi 4 --out DIR [--run 600] [--l4 K]  (--l4: the level-4
comparison input N_2..N_K at the same plane)
"""
import argparse, json, random, sys, time, resource
from collections import defaultdict
from pathlib import Path
from flint import nmod_mpoly_ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--d', type=int, default=0)
ap.add_argument('--seed', type=int, default=7)
ap.add_argument('--p', type=int, default=65537)
ap.add_argument('--nmax', type=int, default=4)
ap.add_argument('--Kxi', type=int, default=4)
ap.add_argument('--l4', type=int, default=0)
ap.add_argument('--out', default=str(HERE.parent / 'scratch' / 'brief_runs'))
ap.add_argument('--run', type=int, default=0, help='run msolve (g1, 4 threads) with this timeout on each input')
ap.add_argument('--kinds', default='main,rab')
ap.add_argument('--consts', default=None)
ap.add_argument('--gw', type=int, default=1)
ap.add_argument('--linalg', type=int, default=None)
ap.add_argument('--top', action='store_true', help='constants hF,hFF,omF,lFF,lGG as unknowns (no plane)')
ap.add_argument('--dump', default=None, help='pickle {name: (vars, dict)} of the polynomials here')
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--tgt', default='T', help='T (random combination of KC1..KC4) or KC1 (stratum KC1 != 0)')
ap.add_argument('--maxgb', type=float, default=2.6)
ap.add_argument('--hrows', default='', help='comma list of level-5 H rows of X73 export (e.g. L5_H22,L5_H13,L5_H31): their '
                'parts in the linear unknowns (mFFF, mFGG, hFFF, hFFFF, 1) at Fix, orders 0..--hmax, go into the dump')
ap.add_argument('--hmax', type=int, default=2)
args = ap.parse_args()
p = args.p
from sympy import sqrt_mod
I = int(sqrt_mod(-1, p)); I = min(I, p - I)
t00 = time.time()

STATE = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
SYM = ('hF', 'hFF', 'omF', 'lFF', 'lGG')
ZERO = ('omG', 'lFG', 'mFFG', 'mGGG')
INV = {'u0': 'K0', 'ub0': 'Kb0', 'q0': 'Q0', 'qb0': 'Qb0'}
d = args.d
TN = SYM if args.top else tuple('t%d' % (l + 1) for l in range(d))
if args.top:
    d = 0
NAMES = STATE + TN
n = len(NAMES)
idx = {s: j for j, s in enumerate(NAMES)}
ctx = nmod_mpoly_ctx.get(NAMES, modulus=p)
gens = ctx.gens()

rng = random.Random(args.seed)
a = [rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(5)]
if args.consts:
    a = [int(v) for v in args.consts.split(',')]
bs = [[rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(5)] for _ in range(d)]
ci = [rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(4)]
CONS = [ctx.constant(a[i] % p) + sum((gens[len(STATE) + l] * (bs[l][i] % p) for l in range(d)), ctx.constant(0))
        for i in range(5)]
if args.top:
    CONS = [gens[len(STATE) + i] for i in range(5)]


def conv(terms):
    """export terms -> (polynomial in ctx, den exponent vector) with constants substituted"""
    acc = defaultdict(int)
    cpart = defaultdict(list)
    for num, den, factors in terms:
        co = num * pow(den, -1, p) % p
        exp = [0] * n
        cs = []
        dead = False
        for v, e in factors:
            if v == 'I':
                co = co * pow(I, e, p) % p
            elif v in ZERO:
                dead = True
            elif v in INV:
                exp[idx[INV[v]]] -= e
            elif v in SYM:
                cs += [SYM.index(v)] * e
            else:
                exp[idx[v]] += e
        if dead or co == 0:
            continue
        cpart[tuple(cs)].append((tuple(exp), co))
    den = [0] * n
    for lst in cpart.values():
        for e, _ in lst:
            for j in range(n):
                den[j] = max(den[j], -e[j])
    tot = ctx.constant(0)
    for cs, lst in cpart.items():
        f = ctx.from_dict({tuple(e[j] + den[j] for j in range(n)): co for e, co in lst})
        for i in cs:
            f = f * CONS[i]
        tot = tot + f
    return tot, tuple(den)


data = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
Q2, dQ2 = conv(data['Q2'])
Qb2, dQb2 = conv(data['Qb2'])
Im3, dIm3 = conv(data['ImQQ3'])
Xi, dXi = conv(data['Xi'])


def mono(den):
    return ctx.from_dict({tuple(den): 1})


def lift(f, den, to):
    return f * mono([t - s for s, t in zip(den, to)])


def addr(*fr):
    to = [max(x[1][j] for x in fr) for j in range(n)]
    return sum((lift(f, dd, to) for f, dd in fr), ctx.constant(0)), tuple(to)


def mulr(x, y):
    return x[0] * y[0], tuple(a_ + b_ for a_, b_ in zip(x[1], y[1]))


def const_r(c):
    return ctx.constant(c % p), tuple([0] * n)


def g(name):
    return gens[idx[name]], tuple([0] * n)


# field rhs as rationals
mi = pow(2 * I, -1, p)
rhs = [addr(g('g0'), mulr(const_r(-2), mulr(g('Kb0'), g('Q0')))),
       addr(g('gb0'), mulr(const_r(-2), mulr(g('K0'), g('Qb0')))),
       addr(mulr((CONS[0], tuple([0] * n)), g('K0')), mulr(const_r(-2), mulr(g('gb0'), g('Q0')))),
       addr(mulr((CONS[0], tuple([0] * n)), g('Kb0')), mulr(const_r(-2), mulr(g('g0'), g('Qb0')))),
       g('Q1'), g('Qb1'), (Q2, dQ2), (Qb2, dQb2),
       addr(mulr((Q2, dQ2), mulr(const_r(mi), g('Qb1'))), mulr((Qb2, dQb2), mulr(const_r(-mi), g('Q1'))), (Im3, dIm3))]
rhs += [(ctx.constant(0), tuple([0] * n))] * len(TN)          # t' = 0 (constants)
# common denominator M for the field, with x_j | field_j for inverted j
inverted = [idx[v] for v in ('K0', 'Kb0', 'Q0', 'Qb0')]
Mden = [max(r[1][j] for r in rhs) for j in range(n)]
for j in inverted:
    Mden[j] = max(Mden[j], rhs[j][1][j] + 1)
field = [lift(f, dd, Mden) for f, dd in rhs]
logfield = {j: field[j] // gens[j] for j in inverted}
for j in inverted:
    assert logfield[j] * gens[j] == field[j]


def D(x):
    num, den = x
    dx = ctx.constant(0)
    for i, f in enumerate(field):
        if not f.is_zero():
            dx += num.derivative(i) * f
    corr = sum((logfield[j] * den[j] for j in inverted if den[j]), ctx.constant(0))
    dx -= num * corr
    return dx, tuple(a_ + b_ for a_, b_ in zip(den, Mden))


# jets
J = {'Q0': g('Q0'), 'Qb0': g('Qb0'), 'Q1': g('Q1'), 'Qb1': g('Qb1'), 'Q2': (Q2, dQ2), 'Qb2': (Qb2, dQb2),
     'K0': g('K0'), 'Kb0': g('Kb0'), 'g0': g('g0'), 'gb0': g('gb0')}
J['u0'] = (ctx.constant(1), tuple(1 if j == idx['K0'] else 0 for j in range(n)))
J['ub0'] = (ctx.constant(1), tuple(1 if j == idx['Kb0'] else 0 for j in range(n)))
for k in range(3, 7 if args.hrows else 6):
    J['Q%d' % k] = D(J['Q%d' % (k - 1)])
    J['Qb%d' % k] = D(J['Qb%d' % (k - 1)])
print('jets built (%.1fs): terms %s' % (time.time() - t00, [len(J['Q%d' % k][0]) for k in range(2, 7 if args.hrows else 6)]),
      flush=True)

row = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())['L5_W12']
parts = {}
for num, den, factors in row:
    co = num * pow(den, -1, p) % p
    key, cs, at = None, [], []
    dead = False
    for v, e in factors:
        if v == 'I':
            co = co * pow(I, e, p) % p
        elif v in ZERO:
            dead = True
        elif v in ('mFFF', 'mFGG'):
            key = v
        elif v in SYM:
            cs += [SYM.index(v)] * e
        else:
            at += [v] * e
    if dead or co == 0:
        continue
    term = const_r(co)
    for i in cs:
        term = mulr(term, (CONS[i], tuple([0] * n)))
    for v in at:
        term = mulr(term, J[v])
    parts.setdefault(key, []).append(term)
R = {k: addr(*v) for k, v in parts.items()}
print('W12 parts built (%.1fs): %s' % (time.time() - t00, {str(k): len(v[0]) for k, v in R.items()}), flush=True)

# restriction to Fix
S = nmod_mpoly_ctx.get(('gam', 'bet', 'rho') + TN, modulus=p)
sg = S.gens()
gam, bet, rho = sg[:3]
one = S.constant(1)
sub = [one, one, gam * I, gam * (p - I), bet * I, bet * (p - I), rho, rho, S.constant(0)] + list(sg[3:])


def fix(x):
    """num at Fix, and the bet-exponent and constant of den at Fix: den = K0^a Kb0^b Q0^c Qb0^e -> (I bet)^c (-I bet)^e"""
    num, den = x
    f = num.compose(*sub, ctx=S)
    c_, e_ = den[idx['Q0']], den[idx['Qb0']]
    for j in range(n):
        if den[j] and NAMES[j] not in ('K0', 'Kb0', 'Q0', 'Qb0'):
            raise ValueError('unexpected denominator variable %s' % NAMES[j])
    cst = pow(I, c_, p) * pow(p - I, e_, p) % p
    return f * pow(cst, -1, p), c_ + e_


def strip(f):
    dd = f.to_dict()
    if not dd:
        return f
    m0 = [min(e[k] for e in dd) for k in range(len(dd and next(iter(dd))))]
    if any(m0[:2]):
        f = S.from_dict({tuple(e[k] - (m0[k] if k < 2 else 0) for k in range(len(e))): c for e, c in dd.items()})
    return f


# derivatives of the parts, at Fix
NM = args.nmax
cur = dict(R)
fixed = {}
for k in range(NM + 1):
    for key in cur:
        fixed[(key, k)] = fix(cur[key])
    if k < NM:
        cur = {key: D(v) for key, v in cur.items()}
    print('  order %d done (%.1fs, maxrss %.2f GB): terms %s' % (
        k, time.time() - t00, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6,
        {str(kk): len(fixed[(kk, k)][0]) for kk in cur}), flush=True)


def row_at(k):
    ents = [fixed[('mFFF', k)], fixed[('mFGG', k)], fixed[(None, k)]]
    e = max(x[1] for x in ents)
    return [x[0] * bet ** (e - x[1]) for x in ents]


r0, r1 = row_at(0), row_at(1)


def det3(A):
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
            + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))


def row_e(k):
    return max(x[1] for x in (fixed[('mFFF', k)], fixed[('mFGG', k)], fixed[(None, k)]))


# cross-check against the numeric filter (l5w.py, Hurwitz series along the orbit) at random points, rung 0 only
if d == 0 and not args.top:
    sys.path.insert(0, str(ROOT / 'swarm/M136/brief')); sys.path.insert(0, str(ROOT / 'swarm/M132/lane'))
    import l5w, hz
    mdl = hz.Model()
    rawW = l5w.load_rows(('L5_W12',))
    for trial in range(3):
        pt = [rng.randrange(1, p) for _ in range(3)]
        rs, _ = l5w.run_point(hz.fix_state(*pt, I, p), [x % p for x in a], p, I, NM, rawW, mdl)
        for k in range(2, NM + 1):
            A = [[rs['L5_W12'].get(m, [0] * (NM + 1))[j] for m in ('mFFF', 'mFGG', None)] for j in (0, 1, k)]
            dnum = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
                    + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])) % p
            dsym = int(det3([r0, r1, row_at(k)])(*pt)) % p
            e = row_e(0) + row_e(1) + row_e(k)
            ok = dsym == dnum * pow(pt[1], e, p) % p
            print('  check W_%d at %s: symbolic == numeric * bet^%d: %s' % (k, pt, e, ok), flush=True)
            assert ok

HK = ('mFFF', 'mFGG', 'hFFF', 'hFFFF', None)
HROWS = {}
for hname in [x for x in args.hrows.split(',') if x]:
    hraw = json.loads((ROOT / 'swarm/X73/brief/res_L45.json').read_text())[hname]
    hp = {}
    for num, den_, factors in hraw:
        co = num * pow(den_, -1, p) % p
        key, cs, at, dead = None, [], [], False
        for v, e in factors:
            if v == 'I':
                co = co * pow(I, e, p) % p
            elif v in ZERO:
                dead = True
            elif v in HK:
                assert e == 1 and key is None, (hname, factors)
                key = v
            elif v in SYM:
                cs += [SYM.index(v)] * e
            else:
                at += [v] * e
        if dead or co == 0:
            continue
        term = const_r(co)
        for i in cs:
            term = mulr(term, (CONS[i], tuple([0] * n)))
        for v in at:
            term = mulr(term, J[v])
        hp.setdefault(key, []).append(term)
    HR = {k: addr(*v) for k, v in hp.items()}
    hrows = []
    for k in range(args.hmax + 1):
        fx = {key: fix(HR[key]) if key in HR else (S.constant(0), 0) for key in HK}
        e = max(x[1] for x in fx.values())
        hrows.append([fx[key][0] * bet ** (e - fx[key][1]) for key in HK])
        if k < args.hmax:
            HR = {key: D(v) for key, v in HR.items()}
        print('  %s order %d at Fix: terms %s (%.1fs, maxrss %.2f GB)' % (hname, k, [len(x) for x in hrows[-1]],
              time.time() - t00, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6), flush=True)
    HROWS[hname] = hrows

W = {}
for k in range(2, NM + 1):
    W[k] = strip(det3([r0, r1, row_at(k)]))
    print('  W_%d: %d terms, total degree %d (%.1fs)' % (k, len(W[k]), W[k].total_degree(), time.time() - t00),
          flush=True)

# Xi_4 conditions and KC
xi = (Xi, dXi)
NX = {}
for k in range(1, max(args.Kxi, args.l4) + 1):
    xi = D(xi)
    if k % 2 == 0:
        NX[k] = strip(fix(xi)[0])
        print('  N_%d: %d terms, total degree %d (%.1fs)' % (k, len(NX[k]), NX[k].total_degree(), time.time() - t00),
              flush=True)
cons_S = [c.compose(*sub, ctx=S) for c in CONS]
KC1 = cons_S[0] + gam * gam - 4 * bet * gam
KC2 = rho + 2 * bet * gam - 4 * bet * bet
q2f, e2 = fix((Q2, dQ2))
KC3 = (bet * I) * q2f - rho * rho * bet ** e2      # (Q0 Q2 - Q1^2) * bet^e2
jpf, _ = fix((field[8], tuple(Mden)))
KC4 = jpf
T = sum((f * (c % p) for f, c in zip((KC1, KC2, KC3, KC4), ci)), S.constant(0))
if args.tgt == 'KC1':
    T = KC1

afix = {}
if args.dump:
    av = (g('g0')[0], tuple(1 if j == idx['K0'] else 0 for j in range(n)))     # the slope a = g/K
    for k in range(1, 5):
        av = D(av)
        fx = fix(av)
        afix[k] = (fx[0].to_dict(), fx[1])
if args.dump:
    import pickle
    dd = {'names': ('gam', 'bet', 'rho') + TN, 'p': p, 'ci': ci,
          'N': {k: v.to_dict() for k, v in NX.items()}, 'W': {k: v.to_dict() for k, v in W.items()},
          'KC': [f.to_dict() for f in (KC1, KC2, KC3, KC4)],
          'rows': {k: [x.to_dict() for x in row_at(k)] for k in range(NM + 1)},
          'hrows': {nm: [[x.to_dict() for x in r] for r in v] for nm, v in HROWS.items()},
          'Qfix': {k: (lambda fx: (fx[0].to_dict(), fx[1]))(fix(J['Q%d' % k])) for k in (2, 3)},
          'afix': afix}
    pickle.dump(dd, open(args.dump, 'wb'))
    print('dumped to', args.dump, flush=True)
out = Path(args.out)
out.mkdir(parents=True, exist_ok=True)
names = ('gam', 'bet', 'rho') + TN
tag = ('l5_top' if args.top else 'l5_d%d_s%d' % (d, args.seed)) + '_p%d_X%d_W%d_g%d' % (p, args.Kxi, NM, args.gw) + ('' if args.tgt == 'T' else '_' + args.tgt) + ('_fixed' if args.consts else '')
sets = {'l5': [NX[k] for k in range(2, args.Kxi + 1, 2)] + [W[k] for k in range(2, NM + 1)]}
if args.l4:
    sets['l4'] = [NX[k] for k in range(2, args.l4 + 1, 2)]
files = []
for sname, polys in sets.items():
    for kind in args.kinds.split(','):
        tg = tag if sname == 'l5' else 'l4_d%d_s%d_p%d_K%d' % (d, args.seed, p, args.l4) + ('_fixed' if args.consts else '')
        path = out / ('%s_%s.ms' % (tg, kind))
        pl = {'main': polys, 'rab': polys, 'ctl': polys + [KC1, KC2, KC3, KC4], 'kill': [KC1, KC2, KC3, KC4]}[kind]
        w = msolve.write_input(str(path), pl, p, names, guards=[gam * bet], target=T if kind == 'rab' else None,
                               guard_weight=args.gw, target_weight=args.gw, keep_unused=True, aux_last=True)
        print('%s: %d polys, sha256 %s, lint %s' % (path.name, w.n_polys, w.sha256[:16],
                                                    msolve.lint_file(str(path)).summary()), flush=True)
        files.append(path)
print('built in %.1fs' % (time.time() - t00), flush=True)
if args.run:
    for path in files:
        try:
            r = msolve.run_msolve(str(path), timeout=args.run, mode='g1', threads=args.threads, linalg=args.linalg, max_rss_gb=args.maxgb)
            print('RUN %s: %s' % (path.name, r.summary()), flush=True)
        except Exception as e:  # noqa: BLE001
            print('RUN %s: no answer (%s: %s)' % (path.name, type(e).__name__, e), flush=True)
