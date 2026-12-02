r"""M132: msolve inputs for ladder rung d of the stellarator-symmetric (R4) in the dilation chart k = 1.

The symmetric constants are restricted to a random affine d-plane c = a + t_1 b_1 + ... + t_d b_d (a, b_l random
nonzero INTEGER vectors, the same at both primes; seed-determined); unknowns gam, bet, rho, t_1..t_d. Equations
N_2, N_4, ..., N_K (K >= 2d + 10), the conditions X^j Xi_4 on Fix at k = 1 (lane/census_slice.py's prolongation with
all constants symbolic, cached by `census_slice.py --prepare`), monomial content gam^a bet^b removed. Guard gam*bet
(weight gw). Killing conditions KC1..KC4 as in brief/census.py (= M128 gen_jobS.py at k = 1).

Kinds (file rung<d>_s<seed>_p<p>_K<K>_g<gw>_<kind>.ms):
  main : N_2..N_K, guard                     (exact run: what V looks like on the plane)
  rab  : main + target T = sum c_i KC_i      (decisive: [1] <=> every point of V over the plane is Killing)
  ctl  : main + KC1..KC4                     (positive control: vdim(ctl) == vdim(kill) > 0)
  kill : KC1..KC4, guard                     (the Killing points over the plane)
A unit ideal for rab at rung d excludes every non-Killing component of V whose image in the 5-dimensional constant
space (k = 1 chart) has codimension <= d (generic plane). The known helical points (codimension 5) are invisible
below d = 5.
Usage: python gen_rung.py --d 1 --seed 7 --p 65537 [--K 12] [--gw 4] --cache CACHE.pkl --out DIR
"""
import argparse, pickle, random, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from flint import nmod_mpoly_ctx
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--d', type=int, required=True)
ap.add_argument('--seed', type=int, required=True)
ap.add_argument('--p', type=int, required=True)
ap.add_argument('--K', type=int, default=None)
ap.add_argument('--gw', type=int, default=4)
ap.add_argument('--cache', required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--kinds', default='main,rab,ctl,kill')
ap.add_argument('--consts', default=None, help='d = 0 only: the five constants mod p, comma separated (e.g. the '
                'helical point reduced mod p: a positive control of the Rabinowitsch read-out)')
ap.add_argument('--helguard', action='store_true', help='add the guard f(omF) != 0, f the omega_F minimal polynomial '
                'of the 4 helical non-Killing points (needed at D = 5, the top, where they lie on the plane)')
args = ap.parse_args()
p, d = args.p, args.d
K = args.K or 2 * d + 10
eqs, kcd = pickle.loads(Path(args.cache).read_bytes())
assert max(eqs) >= K, 'cache has N_j only up to %d' % max(eqs)
rng = random.Random(args.seed)
a = [rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(5)]
if args.consts:
    assert d == 0
    a = [int(v) for v in args.consts.split(',')]
bs = [[rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(5)] for _ in range(d)]
ci = [rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6) for _ in range(4)]
tn = ['t%d' % (l + 1) for l in range(d)]
names = ('gam', 'bet', 'rho') + tuple(tn)
S = nmod_mpoly_ctx.get(names, modulus=p)
gs = S.gens()
gam, bet, rho = gs[:3]
ts = gs[3:]
cons = [S.constant(a[i] % p) + sum((ts[l] * (bs[l][i] % p) for l in range(d)), S.constant(0)) for i in range(5)]
src = nmod_mpoly_ctx.get(('gam', 'bet', 'rho', 'hF', 'hFF', 'omF', 'lFF', 'lGG'), modulus=p)


def to_plane(poly):
    f = src.from_dict({e: c for e, c in poly.items()})
    g = f.compose(gam, bet, rho, *cons, ctx=S)
    # remove monomial content gam^i bet^j
    dd = g.to_dict()
    mi = [min(e[k] for e in dd) for k in range(len(names))]
    if any(mi[:2]):
        g = S.from_dict({tuple(e[k] - (mi[k] if k < 2 else 0) for k in range(len(names))): c for e, c in dd.items()})
    return g


N = [to_plane(eqs[j]) for j in range(2, K + 1, 2)]
KC = [to_plane(f) for f in kcd]
T = sum((KC[i] * (ci[i] % p) for i in range(4)), S.constant(0))
print('rung %d, seed %d, p %d, K %d, gw %d; a = %s, b = %s, c_KC = %s' % (d, args.seed, p, K, args.gw, a, bs, ci))
for j, f in zip(range(2, K + 1, 2), N):
    print('  N_%d: %d terms, total degree %d' % (j, len(f), f.total_degree()))
out = Path(args.out)
out.mkdir(parents=True, exist_ok=True)
tag = 'rung%d_s%d_p%d_K%d_g%d' % (d, args.seed, p, K, args.gw) + ('_fixed' if args.consts else '')
guard = gam * bet
guards = [guard]
if args.helguard:
    omF_t = cons[2]
    guards.append(omF_t * omF_t * (378254065877 % p) - omF_t * (2889266257719 % p) + S.constant(5509756883844 % p))
    tag += '_hel'
kinds = args.kinds.split(',')
for kind in kinds:
    polys = {'main': N, 'rab': N, 'ctl': N + KC, 'kill': KC}[kind]
    tgt = T if kind == 'rab' else None
    path = out / ('%s_%s.ms' % (tag, kind))
    w = msolve.write_input(str(path), polys, p, names, guards=guards, target=tgt, guard_weight=args.gw,
                           target_weight=args.gw, keep_unused=True, aux_last=True)
    lint = msolve.lint_file(str(path)).summary()
    print('  %s: %d polys, sha256 %s, lint %s' % (path.name, w.n_polys, w.sha256[:16], lint))
