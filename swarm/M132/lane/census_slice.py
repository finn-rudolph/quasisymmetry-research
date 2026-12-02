"""M132 lane: SLICED version of brief/census.py for the cluster (constants split into --nslices index ranges; no
full constant array; Hurwitz check by lane/hz.py; helical test |K|^2 const at every non-Killing survivor; JSON out).
Original docstring:
M132 brief writer, first test: exhaustive F_p census of the stellarator-symmetric (R4) at ALL symmetric constants
and all W (fable.md P2), in the dilation chart k = 1.

The set. Every symmetric solution of levels <= 4 passes a symmetry point, where the state lies in
Fix = (k, gam, bet, rho) (M126 Lemma 7.1; K = Kb = k, g = i gam, Q = i bet, Q' = rho, J = 0) and the odd X^j Xi_4
vanish; W = 4 k gam. The field is weighted-homogeneous (weights.py): k, bet weight 1, gam, rho weight 2, and the
symmetric constants hF, hFF, omF, lFF, lGG weights 2, 2, 0, 0, -2. On the guard k gam bet != 0 the dilation
lambda = 1/k (in F_p^*) moves every F_p-point to k = 1 with F_p-constants. So the F_p-points of
  V = {(gam, bet, rho; hF, hFF, omF, lFF, lGG) in F_p^8 : gam bet != 0, N_2 = N_4 = ... = N_K = 0}
are, up to dilation, the F_p-points of the symmetric (R4) set for all constants and all W at once: no constant and no
W is fixed. Killing points: KC1 = ... = KC4 = 0 (M128 gen_jobS.py; M128 REVIEW verdict 3).

Method. N_2..N_K and KC1..KC4 are computed mod p with the constants symbolic (prolongation of X64's raw model as in
symconst_sizes.py) and restricted to Fix with k = 1. Each N_j = sum_alpha A_alpha(gam, bet, rho) c^alpha is evaluated
on the whole grid by a float64 matrix product (exact: all partial sums < 2^53), chunked over the constant points:
the first FULL conditions on the full grid; the rest at the survivors only. Then the survivors are split into
Killing / non-Killing. Positive control: every Killing grid point must survive every N_j.

Usage: python census.py --p 13 --K 16 --full 4 [--chunk 4096]
"""
import argparse, hashlib, json, os, pickle, resource, sys, time
from collections import defaultdict
from itertools import product
from pathlib import Path
import numpy as np
from flint import nmod_mpoly_ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STATE = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
SYM = ('hF', 'hFF', 'omF', 'lFF', 'lGG')
ZERO = ('omG', 'lFG')
INV = {'u0': 'K0', 'ub0': 'Kb0', 'q0': 'Q0', 'qb0': 'Qb0'}
NAMES = STATE + SYM
FIXV = ('gam', 'bet', 'rho')

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, default=13)
ap.add_argument('--K', type=int, default=16)
ap.add_argument('--full', type=int, default=4, help='number of conditions N_2, N_4, ... evaluated on the full grid')
ap.add_argument('--chunk', type=int, default=4096)
ap.add_argument('--hurwitz', type=int, default=0, help='then X^j Xi_4 up to this order at the non-Killing survivors (hurwitz.py)')
ap.add_argument('--slice', type=int, default=0)
ap.add_argument('--nslices', type=int, default=1)
ap.add_argument('--out', default=None)
ap.add_argument('--cache', default=None)
ap.add_argument('--prepare', action='store_true')
ap.add_argument('--fast', action='store_true', help='phase 1 solves N_2 for l_GG (degree <= 2) instead of enumerating '
                'l_GG; slices then run over the p^4 points (hF, hFF, omF, lFF)')
ap.add_argument('--twist', action='store_true', help='twisted chart: gam = sqrt(nu) g, bet = sqrt(nu) b (nu the least '
                'non-square): the F_p-rational orbits that have no F_p-point with k = 1 (twist_test.py)')
args = ap.parse_args()
p = args.p
from sympy import sqrt_mod
assert p % 4 == 1, 'this generator needs sqrt(-1) in F_p (the Fix polynomials themselves are i-free)'
I = int(sqrt_mod(-1, p)); I = min(I, p - I)
n = len(NAMES)
idx = {s: j for j, s in enumerate(NAMES)}


def mono(c=1, **pw):
    e = [0] * n
    for s, k in pw.items():
        e[idx[s]] += k
    return {tuple(e): c % p}


def add(*fs):
    out = defaultdict(int)
    for f in fs:
        for e, v in f.items():
            out[e] += v
    return {e: v % p for e, v in out.items() if v % p}


def mul(f, g):
    out = defaultdict(int)
    for a, v in f.items():
        for b, w in g.items():
            out[tuple(i + j for i, j in zip(a, b))] += v * w
    return {e: v % p for e, v in out.items() if v % p}


def build(K):
    data = json.loads((ROOT / 'swarm/X64/lane/r4_exact.json').read_text())
    pol = {}
    for key, terms in data.items():
        a = defaultdict(int)
        for num, den, factors in terms:
            coeff = num * pow(den, -1, p)
            exp = [0] * n
            dead = False
            for v, e in factors:
                if v == 'I':
                    coeff *= pow(I, e, p)
                elif v in ZERO:
                    dead = True
                elif v in INV:
                    exp[idx[INV[v]]] -= e
                else:
                    exp[idx[v]] += e
            if not dead:
                a[tuple(exp)] += coeff
        pol[key] = add(a)
    mi = pow(2 * I, -1, p)
    sh = lambda f, c=1, **pw: mul(f, mono(c, **pw))
    rhs = [add(mono(1, g0=1), mono(-2, Kb0=1, Q0=1)),
           add(mono(1, gb0=1), mono(-2, K0=1, Qb0=1)),
           add(mono(1, hF=1, K0=1), mono(-2, gb0=1, Q0=1)),
           add(mono(1, hF=1, Kb0=1), mono(-2, g0=1, Qb0=1)),
           mono(1, Q1=1), mono(1, Qb1=1), pol['Q2'], pol['Qb2'],
           add(sh(pol['Q2'], mi, Qb1=1), sh(pol['Qb2'], -mi, Q1=1), pol['ImQQ3'])]
    xi = pol['Xi']
    ctx = nmod_mpoly_ctx.get(NAMES, modulus=p)
    inverted = {j for f in [*rhs, xi] for e in f for j, k in enumerate(e) if k < 0}
    M = tuple(max([0] + [int(j == i and j in inverted) - e[j] for i, f in enumerate(rhs) for e in f])
              for j in range(n))
    den0 = tuple(max(0, -min(e[j] for e in xi)) for j in range(n))
    clear = lambda f, den: ctx.from_dict({tuple(a + b for a, b in zip(e, den)): v for e, v in f.items()})
    field = [clear(f, M) for f in rhs]
    logfield = {j: f // ctx.gen(j) for j, f in enumerate(field) if j in inverted}
    S = nmod_mpoly_ctx.get(FIXV + SYM, modulus=p)
    gs = S.gens()
    gam, bet, rho = gs[:3]
    one = S.constant(1)
    sub = [one, one, gam * I, gam * (p - I), bet * I, bet * (p - I), rho, rho, S.constant(0)] + list(gs[3:])
    num, den = clear(xi, den0), den0
    eqs = {}
    for k in range(1, K + 1):
        dx = ctx.constant(0)
        for i, f in enumerate(field):
            dx.iadd(num.derivative(i) * f)
        corr = sum((den[j] * f for j, f in logfield.items() if den[j]), ctx.constant(0))
        dx.isub(num * corr)
        num, den = dx, tuple(a + b for a, b in zip(den, M))
        f = num.compose(*sub, ctx=S)
        if k % 2:
            assert not f, 'odd N_%d nonzero on Fix' % k
            continue
        eqs[k] = {tuple(e): int(c) for e, c in f.to_dict().items()}
        print('  built N_%d: %d terms (%.0f MB)' % (k, len(f), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024),
              flush=True)
    hF = gs[3]
    kc = [hF + gam * gam - 4 * bet * gam, rho + 2 * bet * gam - 4 * bet * bet]
    Mmon = ctx.term(exp_vec=M)
    kc.append(field[6].compose(*sub, ctx=S) * bet * I - Mmon.compose(*sub, ctx=S) * rho * rho)
    kc.append(field[8].compose(*sub, ctx=S))
    kcd = [{tuple(e): int(c) for e, c in f.to_dict().items()} for f in kc]
    return eqs, kcd


cache = Path(args.cache) if args.cache else HERE / 'scratch' / ('census_polys_p%d_K%d.pkl' % (p, args.K))
t0 = time.time()
if cache.exists():
    eqs, kcd = pickle.loads(cache.read_bytes())
else:
    eqs, kcd = build(args.K)
    cache.parent.mkdir(exist_ok=True)
    tmpc = cache.with_suffix('.tmp%d' % os.getpid())
    tmpc.write_bytes(pickle.dumps((eqs, kcd)))
    os.replace(tmpc, cache)
if args.prepare:
    print('prepared', cache)
    raise SystemExit(0)
NU = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
if args.twist:
    def _tw(poly):
        # each polynomial has a + b of one parity par (sign group); N(sqrt(nu) g, sqrt(nu) b) = sqrt(nu)^par * (F_p poly)
        pars = {(e[0] + e[1]) % 2 for e in poly}
        assert len(pars) == 1, 'mixed parity of gam^a bet^b'
        par = pars.pop()
        return {e: c * pow(NU, (e[0] + e[1] - par) // 2, p) % p for e, c in poly.items()}
    eqs = {k: _tw(v) for k, v in eqs.items()}
    kcd = [_tw(f) for f in kcd]
    print('TWISTED chart: gam = sqrt(%d) g, bet = sqrt(%d) b' % (NU, NU), flush=True)
print('p %d, K %d: polynomials ready in %.1f s; terms %s; KC terms %s' % (
    p, args.K, time.time() - t0, {k: len(v) for k, v in eqs.items()}, [len(v) for v in kcd]), flush=True)

# grids: Fix points (gam, bet in F_p^*, rho in F_p) and constant points F_p^5
F = np.array([(g, b, r) for g in range(1, p) for b in range(1, p) for r in range(p)], dtype=np.int64)
nF, nC = len(F), p ** 5
LO, HI = args.slice * nC // args.nslices, (args.slice + 1) * nC // args.nslices
if args.fast:
    n4 = p ** 4
    LO4, HI4 = args.slice * n4 // args.nslices, (args.slice + 1) * n4 // args.nslices
    LO, HI = LO4 * p, HI4 * p
print('slice %d of %d: constant indices [%d, %d)' % (args.slice, args.nslices, LO, HI), flush=True)


def cdigits(cidx):
    return [(cidx // p ** (4 - j)) % p for j in range(5)]
print('grid: %d Fix points x %d constant points = %.3g' % (nF, nC, nF * nC), flush=True)


def pow_table(v, m):
    t = np.ones((m + 1, len(v)), dtype=np.int64)
    for k in range(1, m + 1):
        t[k] = t[k - 1] * v % p
    return t


maxdeg = max(max(e[:3]) for poly in list(eqs.values()) + kcd for e in poly) + 1
cmaxdeg = max(max(e[3:]) for poly in list(eqs.values()) + kcd for e in poly) + 1
POW = [pow_table(F[:, j], maxdeg) for j in range(3)]
POWC = pow_table(np.arange(p, dtype=np.int64), cmaxdeg)


def split2(poly):
    groups = defaultdict(list)
    for e, c in poly.items():
        groups[e[3:]].append((e[:3], c))
    alphas = sorted(groups)
    A = np.zeros((nF, len(alphas)), dtype=np.int16)     # values < p < 2^15: int16 storage (memory at p = 41)
    for col, a in enumerate(alphas):
        acc = np.zeros(nF, dtype=np.int64)
        for (eg, eb, er), c in groups[a]:
            acc = (acc + c * POW[0][eg] % p * POW[1][eb] % p * POW[2][er]) % p
        A[:, col] = acc
    return A, alphas


def cmon(alphas, cidx):
    B = np.ones((len(alphas), len(cidx)), dtype=np.int64)
    dg = cdigits(np.asarray(cidx, dtype=np.int64))
    for r, a in enumerate(alphas):
        v = np.ones(len(cidx), dtype=np.int64)
        for j, e in enumerate(a):
            if e:
                v = v * POWC[e][dg[j]] % p
        B[r] = v
    return B


orders = sorted(eqs)
full = orders[:args.full]
rest = orders[args.full:]
t1 = time.time()
mats = {k: split2(eqs[k]) for k in orders}
kmats = [split2(f) for f in kcd]
print('coefficient matrices: %s monomials in the constants; %.1f s' % ({k: len(mats[k][1]) for k in orders},
                                                                       time.time() - t1), flush=True)

# fast phase 1: N_full[0] solved for l_GG (degree <= 2), the other full conditions evaluated at the roots
SQRT = -np.ones(p, dtype=np.int64)
for r_ in range(p):
    if SQRT[r_ * r_ % p] < 0:
        SQRT[r_ * r_ % p] = r_
INV = np.array([0] + [pow(v, -1, p) for v in range(1, p)], dtype=np.int64)


def split_lgg(poly):
    by = defaultdict(dict)
    for e, c in poly.items():
        by[e[7]][e[:7] + (0,)] = c
    out = {}
    for k_, sub in by.items():
        A_, al = split2(sub)
        out[k_] = (A_.astype(np.float64), [a_[:4] for a_ in al])
    return out


def cmon4(alphas4, c4idx):
    B = np.ones((len(alphas4), len(c4idx)), dtype=np.int64)
    dg = [(c4idx // p ** (3 - j)) % p for j in range(4)]
    for r_, a_ in enumerate(alphas4):
        v = np.ones(len(c4idx), dtype=np.int64)
        for j, e in enumerate(a_):
            if e:
                v = v * POWC[e][dg[j]] % p
        B[r_] = v
    return B


def coeffs(spl, c4idx):
    return {k_: (np.rint(A_ @ cmon4(al, c4idx).astype(np.float64)).astype(np.int64) % p) for k_, (A_, al) in spl.items()}


def at_roots(C, pos, r):
    tot = np.zeros(len(pos), dtype=np.int64)
    for k_, M_ in C.items():
        tot = (tot + M_.ravel()[pos] * pow_vec(r, k_)) % p
    return tot


def pow_vec(r, k_):
    out = np.ones(len(r), dtype=np.int64)
    for _ in range(k_):
        out = out * r % p
    return out


if args.fast:
    assert all(max(e[7] for e in eqs[k]) <= 2 for k in full[:1]), 'N_2 has l_GG-degree > 2'
    SPL = {k: split_lgg(eqs[k]) for k in full}
    KSPL = [split_lgg(f) for f in kcd]
    surv_f, surv_c, kf_l, kc_l = [], [], [], []
    counts_full = defaultdict(int)
    nz_all = 0
    t1 = time.time()
    for start in range(LO4, HI4, args.chunk):
        c4 = np.arange(start, min(HI4, start + args.chunk))
        nch = len(c4)
        C2 = coeffs(SPL[full[0]], c4)
        a0, a1, a2 = (C2.get(k_, np.zeros((nF, nch), dtype=np.int64)) for k_ in (0, 1, 2))
        del C2
        pos_l, r_l = [], []
        mq = a2 != 0
        disc = (a1 * a1 - 4 * a0 * a2) % p
        sq = SQRT[disc]
        ok = mq & (sq >= 0)
        inv2 = INV[(2 * a2) % p]
        pos = np.flatnonzero(ok)
        r1 = ((-a1.ravel()[pos] + sq.ravel()[pos]) * inv2.ravel()[pos]) % p
        pos_l.append(pos); r_l.append(r1)
        pos2 = np.flatnonzero(ok & (sq > 0))
        r2 = ((-a1.ravel()[pos2] - sq.ravel()[pos2]) * inv2.ravel()[pos2]) % p
        pos_l.append(pos2); r_l.append(r2)
        ml = np.flatnonzero((~mq) & (a1 != 0))
        pos_l.append(ml); r_l.append((-a0.ravel()[ml] * INV[a1.ravel()[ml]]) % p)
        mz = np.flatnonzero((~mq) & (a1 == 0) & (a0 == 0))
        nz_all += len(mz)
        if len(mz):
            pos_l.append(np.repeat(mz, p)); r_l.append(np.tile(np.arange(p, dtype=np.int64), len(mz)))
        del a0, a1, a2, disc, sq, ok, inv2, mq
        pos = np.concatenate(pos_l); r = np.concatenate(r_l)
        counts_full[full[0]] += len(pos)
        # positive control: Killing points among the roots of N_2
        km = np.ones(len(pos), dtype=bool)
        for spl in KSPL:
            km &= at_roots(coeffs(spl, c4), pos, r) == 0
        kp, kr = pos[km], r[km]
        kf_l.append(kp // nch); kc_l.append(c4[kp % nch] * p + kr)
        for k in full[1:]:
            v = at_roots(coeffs(SPL[k], c4), pos, r)
            keep = v == 0
            pos, r = pos[keep], r[keep]
            counts_full[k] += len(pos)
        surv_f.append(pos // nch); surv_c.append(c4[pos % nch] * p + r)
    surv_f = np.concatenate(surv_f) if surv_f else np.zeros(0, np.int64)
    surv_c = np.concatenate(surv_c) if surv_c else np.zeros(0, np.int64)
    print('fast phase 1 (%.1f s): candidates (roots of N_%d) and survivors after %s: %s; degenerate (N_%d = 0 for all '
          'l_GG) grid points: %d' % (time.time() - t1, full[0], full, [counts_full[k] for k in full], full[0], nz_all),
          flush=True)

# phase 1: full grid for the first conditions, chunked over constant points
MATSF = {k: mats[k][0].astype(np.float64) for k in (full if not args.fast else [])}
if not args.fast:
    surv_f, surv_c = [], []
    counts_full = defaultdict(int)
t1 = time.time()
for start in (range(LO, HI, args.chunk) if not args.fast else []):
    cidx = np.arange(start, min(HI, start + args.chunk))
    mask = None
    for j, k in enumerate(full):
        A, al = mats[k]
        B = cmon(al, cidx)
        val = np.rint(MATSF[k] @ B.astype(np.float64)).astype(np.int64) % p
        z = val == 0
        mask = z if mask is None else (mask & z)
        counts_full[k] += int(mask.sum())
    fi, ci = np.nonzero(mask)
    surv_f.append(fi); surv_c.append(cidx[ci])
if not args.fast:
    surv_f = np.concatenate(surv_f) if surv_f else np.zeros(0, np.int64); surv_c = np.concatenate(surv_c) if surv_c else np.zeros(0, np.int64)
print('phase 1 (%.1f s): cumulative survivors after %s: %s' % (time.time() - t1, full,
                                                                [counts_full[k] for k in full]), flush=True)


def eval_at(A_al, fi, ci):
    A, al = A_al
    out = np.zeros(len(fi), dtype=np.int64)
    step = max(200, int(2e7 / max(1, len(al))))
    for s in range(0, len(fi), step):
        B = cmon(al, ci[s:s + step])          # m x n
        out[s:s + step] = np.einsum('ij,ji->i', A[fi[s:s + step]].astype(np.float64), B.astype(np.float64)).round().astype(np.int64) % p
    return out


# Killing classification of all survivors so far, and of the whole Killing set (positive control)
def killing_mask(fi, ci):
    m = np.ones(len(fi), dtype=bool)
    for A_al in kmats:
        m &= eval_at(A_al, fi, ci) == 0
    return m


hist = [('after ' + '+'.join('N%d' % k for k in full), len(surv_f), int(killing_mask(surv_f, surv_c).sum()))]
fi, ci = surv_f, surv_c
for k in rest:
    v = eval_at(mats[k], fi, ci)
    keep = v == 0
    fi, ci = fi[keep], ci[keep]
    km = killing_mask(fi, ci)
    hist.append(('after N%d' % k, len(fi), int(km.sum())))
    print('  %s: %d survivors, %d Killing, %d non-Killing' % (hist[-1][0], len(fi), km.sum(), len(fi) - km.sum()),
          flush=True)

# positive control: the Killing grid points (all of them) and their survival
t1 = time.time()
kf, kc_ = ([], []) if not args.fast else (kf_l, kc_l)
for start in (range(LO, HI, args.chunk) if not args.fast else []):
    cidx = np.arange(start, min(HI, start + args.chunk))
    mask = None
    for A_al in kmats:
        A, al = A_al
        B = cmon(al, cidx)
        z = (np.rint(A.astype(np.float64) @ B.astype(np.float64)).astype(np.int64) % p) == 0
        mask = z if mask is None else mask & z
    a, b = np.nonzero(mask)
    kf.append(a); kc_.append(cidx[b])
kf = np.concatenate(kf) if kf else np.zeros(0, np.int64); kc_ = np.concatenate(kc_) if kc_ else np.zeros(0, np.int64)
ok = np.ones(len(kf), dtype=bool)
for k in orders:
    ok &= eval_at(mats[k], kf, kc_) == 0
print('positive control: %d Killing grid points (gam bet != 0); all survive N_2..N_%d: %s (%.1f s)' % (
    len(kf), args.K, bool(ok.all()), time.time() - t1), flush=True)

nk = len(fi) - int(killing_mask(fi, ci).sum())
if args.hurwitz and nk:
    sys.path.insert(0, str(HERE))
    import hz
    from math import comb as _comb
    mdl = hz.Model()

    def state(gam_, bet_, rho_, cc):
        if not args.twist:
            return hz.fix_state(gam_, bet_, rho_, I, p), cc
        nu = NU
        st = [1, nu, nu * I * gam_ % p, -nu * nu * I * gam_ % p, I * bet_ % p, -nu * nu * I * bet_ % p, rho_ % p,
              nu * nu * rho_ % p, 0]
        return st, [nu * cc[0] % p, nu * cc[1] % p, cc[2], cc[3], cc[4] * pow(nu, -1, p) % p]

    def helical_test(gam_, bet_, rho_, cc, n=12):
        st, ct = state(gam_, bet_, rho_, cc)
        _, A = mdl.run(st, ct, n, p, I)
        K, Kb = A[0], A[1]
        kk = [sum(_comb(m, j) * K[j] * Kb[m - j] for j in range(m + 1)) % p for m in range(n + 1)]
        return all(v == 0 for v in kk[1:])
    km = killing_mask(fi, ci)
    nkf, nkc = fi[~km], ci[~km]
    keep = []
    t1 = time.time()
    SURV = []
    for a, b in zip(nkf, nkc):
        gam_, bet_, rho_ = (int(v) for v in F[a])
        cc = [int(v) for v in cdigits(int(b))]
        st, ct = state(gam_, bet_, rho_, cc)
        H, _ = mdl.run(st, ct, args.hurwitz, p, I)
        assert all(H[j] == 0 for j in range(2, args.K + 1, 2)), 'symbolic and Hurwitz conditions disagree'
        alive = [j for j in range(args.K + 2, args.hurwitz + 1, 2) if H[j] == 0]
        first_fail = next((j for j in range(args.K + 2, args.hurwitz + 1, 2) if H[j]), None)
        keep.append(first_fail)
        if first_fail is None:
            kcv = [int(eval_at(A_al, np.array([a]), np.array([b]))[0]) for A_al in kmats]
            hel = helical_test(gam_, bet_, rho_, cc)
            SURV.append({'gam': gam_, 'bet': bet_, 'rho': rho_, 'c': cc, 'KC': kcv, 'helical': hel})
            print('  SURVIVES ALL ORDERS <= %d: (gam, bet, rho) = %s, (hF, hFF, omF, lFF, lGG) = %s, KC1..KC4 = %s, helical (|K|^2 const to order 12): %s'
                  % (args.hurwitz, (gam_, bet_, rho_), tuple(cc), kcv, hel), flush=True)
    from collections import Counter
    cnt = Counter(keep)
    print('Hurwitz check of the %d non-Killing survivors (orders %d..%d, %.1f s): first failing order -> count %s'
          % (len(keep), args.K + 2, args.hurwitz, time.time() - t1, dict(cnt)), flush=True)
    nk_after = cnt.get(None, 0)
    print('non-Killing survivors of ALL even orders up to %d: %d' % (args.hurwitz, nk_after))
OUT = {'p': p, 'twist': NU if args.twist else 0, 'K': args.K, 'hurwitz': args.hurwitz, 'slice': args.slice, 'nslices': args.nslices, 'lo': LO, 'hi': HI,
       'nF': nF, 'hist': hist, 'killing_grid_points': int(len(kf)), 'killing_all_survive': bool(ok.all()),
       'nonkilling_after_K': nk}
if args.hurwitz and nk:
    OUT['first_fail_counts'] = {str(k): v for k, v in cnt.items()}
    OUT['survivors_all_orders'] = SURV
if args.out:
    Path(args.out).write_text(json.dumps(OUT, default=int))
print('\nRESULT p=%d K=%d: grid %d x %d; non-Killing survivors of N_2..N_%d: %d; random model (cumulative, '
      'non-Killing): %s' % (p, args.K, nF, nC, args.K, nk,
                            ['%.3g' % (nF * nC / p ** (j + 1)) for j in range(len(orders))]))
for row in hist:
    print('  %-28s survivors %10d  Killing %8d  non-Killing %10d' % (row[0], row[1], row[2], row[1] - row[2]))
if nk:
    km = killing_mask(fi, ci)
    for a, b in list(zip(fi[~km], ci[~km]))[:50]:
        print('  NON-KILLING SURVIVOR (gam, bet, rho) = %s, (hF, hFF, omF, lFF, lGG) = %s' % (tuple(F[a]), tuple(cdigits(int(b)))))
print('total %.1f s, max RSS %.0f MB' % (time.time() - t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024))
