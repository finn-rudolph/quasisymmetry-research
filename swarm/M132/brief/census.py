"""M132 brief writer, first test: exhaustive F_p census of the stellarator-symmetric (R4) at ALL symmetric constants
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


cache = HERE / 'scratch' / ('census_polys_p%d_K%d.pkl' % (p, args.K))
t0 = time.time()
if cache.exists():
    eqs, kcd = pickle.loads(cache.read_bytes())
else:
    eqs, kcd = build(args.K)
    cache.parent.mkdir(exist_ok=True)
    cache.write_bytes(pickle.dumps((eqs, kcd)))
print('p %d, K %d: polynomials ready in %.1f s; terms %s; KC terms %s' % (
    p, args.K, time.time() - t0, {k: len(v) for k, v in eqs.items()}, [len(v) for v in kcd]), flush=True)

# grids: Fix points (gam, bet in F_p^*, rho in F_p) and constant points F_p^5
F = np.array([(g, b, r) for g in range(1, p) for b in range(1, p) for r in range(p)], dtype=np.int64)
C = np.array(list(product(range(p), repeat=5)), dtype=np.int64)
nF, nC = len(F), len(C)
print('grid: %d Fix points x %d constant points = %.3g' % (nF, nC, nF * nC), flush=True)


def pow_table(v, m):
    t = np.ones((m + 1, len(v)), dtype=np.int64)
    for k in range(1, m + 1):
        t[k] = t[k - 1] * v % p
    return t


maxdeg = max(max(e[:3]) for poly in list(eqs.values()) + kcd for e in poly) + 1
cmaxdeg = max(max(e[3:]) for poly in list(eqs.values()) + kcd for e in poly) + 1
POW = [pow_table(F[:, j], maxdeg) for j in range(3)]
CPOW = [pow_table(C[:, j], cmaxdeg).astype(np.int16) for j in range(5)]


def split2(poly):
    groups = defaultdict(list)
    for e, c in poly.items():
        groups[e[3:]].append((e[:3], c))
    alphas = sorted(groups)
    A = np.zeros((nF, len(alphas)), dtype=np.int64)
    for col, a in enumerate(alphas):
        acc = np.zeros(nF, dtype=np.int64)
        for (eg, eb, er), c in groups[a]:
            acc = (acc + c * POW[0][eg] % p * POW[1][eb] % p * POW[2][er]) % p
        A[:, col] = acc
    return A, alphas


def cmon(alphas, cidx):
    B = np.ones((len(alphas), len(cidx)), dtype=np.int64)
    for r, a in enumerate(alphas):
        v = np.ones(len(cidx), dtype=np.int64)
        for j, e in enumerate(a):
            if e:
                v = v * CPOW[j][e][cidx] % p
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

# phase 1: full grid for the first conditions, chunked over constant points
surv_f, surv_c = [], []
counts_full = defaultdict(int)
t1 = time.time()
for start in range(0, nC, args.chunk):
    cidx = np.arange(start, min(nC, start + args.chunk))
    mask = None
    for j, k in enumerate(full):
        A, al = mats[k]
        B = cmon(al, cidx)
        val = np.rint(A.astype(np.float64) @ B.astype(np.float64)).astype(np.int64) % p
        z = val == 0
        mask = z if mask is None else (mask & z)
        counts_full[k] += int(mask.sum())
    fi, ci = np.nonzero(mask)
    surv_f.append(fi); surv_c.append(cidx[ci])
surv_f = np.concatenate(surv_f); surv_c = np.concatenate(surv_c)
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
kf, kc_ = [], []
for start in range(0, nC, args.chunk):
    cidx = np.arange(start, min(nC, start + args.chunk))
    mask = None
    for A_al in kmats:
        A, al = A_al
        B = cmon(al, cidx)
        z = (np.rint(A.astype(np.float64) @ B.astype(np.float64)).astype(np.int64) % p) == 0
        mask = z if mask is None else mask & z
    a, b = np.nonzero(mask)
    kf.append(a); kc_.append(cidx[b])
kf = np.concatenate(kf); kc_ = np.concatenate(kc_)
ok = np.ones(len(kf), dtype=bool)
for k in orders:
    ok &= eval_at(mats[k], kf, kc_) == 0
print('positive control: %d Killing grid points (gam bet != 0); all survive N_2..N_%d: %s (%.1f s)' % (
    len(kf), args.K, bool(ok.all()), time.time() - t1), flush=True)

nk = len(fi) - int(killing_mask(fi, ci).sum())
if args.hurwitz and nk:
    sys.path.insert(0, str(HERE))
    import hurwitz
    fld = hurwitz.Field(p, I)
    km = killing_mask(fi, ci)
    nkf, nkc = fi[~km], ci[~km]
    keep = []
    t1 = time.time()
    for a, b in zip(nkf, nkc):
        gam_, bet_, rho_ = (int(v) for v in F[a])
        H = hurwitz.conditions(fld, gam_, bet_, rho_, [int(v) for v in C[b]], args.hurwitz)
        assert all(H[j] == 0 for j in range(2, args.K + 1, 2)), 'symbolic and Hurwitz conditions disagree'
        alive = [j for j in range(args.K + 2, args.hurwitz + 1, 2) if H[j] == 0]
        first_fail = next((j for j in range(args.K + 2, args.hurwitz + 1, 2) if H[j]), None)
        keep.append(first_fail)
        if first_fail is None:
            kcv = [int(eval_at(A_al, np.array([a]), np.array([b]))[0]) for A_al in kmats]
            print('  SURVIVES ALL ORDERS <= %d: (gam, bet, rho) = %s, (hF, hFF, omF, lFF, lGG) = %s, KC1..KC4 = %s'
                  % (args.hurwitz, tuple(int(v) for v in F[a]), tuple(int(v) for v in C[b]), kcv), flush=True)
    from collections import Counter
    cnt = Counter(keep)
    print('Hurwitz check of the %d non-Killing survivors (orders %d..%d, %.1f s): first failing order -> count %s'
          % (len(keep), args.K + 2, args.hurwitz, time.time() - t1, dict(cnt)), flush=True)
    nk_after = cnt.get(None, 0)
    print('non-Killing survivors of ALL even orders up to %d: %d' % (args.hurwitz, nk_after))
print('\nRESULT p=%d K=%d: grid %d x %d; non-Killing survivors of N_2..N_%d: %d; random model (cumulative, '
      'non-Killing): %s' % (p, args.K, nF, nC, args.K, nk,
                            ['%.3g' % (nF * nC / p ** (j + 1)) for j in range(len(orders))]))
for row in hist:
    print('  %-28s survivors %10d  Killing %8d  non-Killing %10d' % (row[0], row[1], row[2], row[1] - row[2]))
if nk:
    km = killing_mask(fi, ci)
    for a, b in list(zip(fi[~km], ci[~km]))[:50]:
        print('  NON-KILLING SURVIVOR (gam, bet, rho) = %s, (hF, hFF, omF, lFF, lGG) = %s' % (tuple(F[a]), tuple(C[b])))
print('total %.1f s, max RSS %.0f MB' % (time.time() - t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024))
