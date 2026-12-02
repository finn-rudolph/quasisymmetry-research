r"""M128: msolve inputs for Job S, the stellarator-symmetric form of (R4) at one symmetric constant point, W free.

Adapted from the X64 referee's swarm/X64/review/sym_fix.py (same reduction, same Fix, same Killing conditions), with
three changes: (1) the symmetric constants are random nonzero INTEGERS (h_F < 0), so the same rational constant point
is reduced at both primes; (2) the inputs are written by qslib.msolve.write_input (strict format, linted), with the
guard k*gam*bet and a Rabinowitsch target as qslib rows, at a chosen guard weight; (3) four kinds of input per point.

At a symmetry point (M126 Lemma 7.1): K = Kb = k, g = i gam, gb = -i gam, Q = i bet, Qb = -i bet, Q' = Qb' = rho,
J = 0, omega_G = l_FG = 0; W = 4 k gam is free. The odd X^k Xi_4 vanish on Fix (asserted below), so
  V_sigma = Fix /\ {N_2 = N_4 = ... = N_K = 0} /\ {k gam bet != 0},   N_k = X^k Xi_4 on Fix (content removed).
Symmetric Killing conditions on Fix (the referee's --killing-eq): KC1 = h_F k^2 + gam^2 - 4 k bet gam,
KC2 = k rho + 2 bet gam - 4 k bet^2 (= k m), KC3 = Q Q'' - Q'^2 (times the denominator), KC4 = J'.

Kinds (file <tag>_<kind>.ms, tag = s<seed>_p<p>_K<K>_g<w>):
  main : N_2..N_K, guard k*gam*bet                       (exact run: dimension and vdim of V_sigma)
  rab  : main + target T = sum c_i KC_i (random c_i)     (decisive: [1] <=> every point of V_sigma has T = 0)
  ctl  : main + KC1..KC4                                 (positive control: vdim(ctl) == vdim(kill) > 0)
  kill : KC1..KC4, guard                                 (the symmetric Killing points of Fix, length n_K)
  ctlrab: ctl + target T                                 (known answer [1]: a test of the read-out)
  kill3rab: KC1..KC3, guard, target T                    (known answer non-unit: KC4 is not implied; read-out test)

Usage (repository root):
  python swarm/M128/gen_jobS.py --seed S --p P [--K 12] [--gw 4] [--kinds main,rab,ctl,kill] [--chart xbz] --out DIR
(--chart xbz: the same system on the quotient by the sign group of order 4, tag s<seed>_p<p>_K<K>_xbz_g<w>.)
Prints the constants, per k the size of N_k, per file sha256 and the linter's verdict; exit 1 if a lint fails.
"""
import argparse, hashlib, os, random, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LANE = ROOT / 'swarm' / 'X64' / 'lane'
R4_MOD_SHA = '558797119e72c6a7'   # sha256(swarm/X64/lane/r4_mod.py) at commit 72cfa65, first 16 hex; checked below
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(LANE))
from flint import nmod_mpoly_ctx
from qslib import msolve
import r4_mod

ap = argparse.ArgumentParser()
ap.add_argument('--seed', type=int, required=True)
ap.add_argument('--p', type=int, required=True)
ap.add_argument('--K', type=int, default=12)
ap.add_argument('--gw', type=int, default=4, help='guard (and target) weight: z -> z^gw')
ap.add_argument('--kinds', default='main,rab,ctl,kill')
ap.add_argument('--out', required=True)
ap.add_argument('--chart', default='', choices=('', 'xbz'),
                help='xbz: the quotient by the sign symmetries (see the docstring): variables X = k^2, B = bet^2, '
                     'Z = k gam bet, rho')
args = ap.parse_args()
p = args.p

sha = hashlib.sha256((LANE / 'r4_mod.py').read_bytes()).hexdigest()
if not sha.startswith(R4_MOD_SHA):
    sys.exit('r4_mod.py changed (sha256 %s): the inputs would differ from the tested ones' % sha[:16])

from sympy import sqrt_mod
assert p % 4 == 1
I = int(sqrt_mod(-1, p))
I = min(I, p - I)   # a fixed choice of the square root of -1 (a choice of prime of Z[i] above p)
rng = random.Random(args.seed)
ints = {nm: 0 for nm in r4_mod.PARAM}
for nm in ('hF', 'hFF', 'omF', 'lFF', 'lGG'):
    v = 0
    while v == 0:
        v = rng.randint(-10**6, 10**6)
    ints[nm] = v
ints['hF'] = -abs(ints['hF'])                     # elliptic axis (h_F < 0); symmetric: omG = lFG = 0
crng = random.Random(1000 * args.seed + 1)        # the target's coefficients: integers too, same at both primes
cint = [crng.randint(1, 10**6) for _ in range(4)]
params = {nm: v % p for nm, v in ints.items()}


def settings(pp, s, killing):
    return I, dict(params), 1


r4_mod.settings = settings
m = r4_mod.Model(p, 0, False, 'raw')
S = nmod_mpoly_ctx.get(('k', 'gam', 'bet', 'rho'), modulus=p)
k, gam, bet, rho = S.gens()
sub = [k, k, gam * I, gam * (p - I), bet * I, bet * (p - I), rho, rho, S.constant(0)]


def strip(f):
    """Divide by the largest monomial in k, gam, bet (units off the guard)."""
    e = f.term_content().degrees()
    return f // S.term(exp_vec=(e[0], e[1], e[2], 0))


t0 = time.time()
num, den = m.num0, m.den0
eqs, info = [], []
for order in range(1, args.K + 1):
    num, den = m.prolong(num, den)
    f = num.compose(*sub, ctx=S)
    if order % 2:
        assert not f, 'odd prolongation %d does not vanish on Fix: symmetry set-up wrong' % order
        info.append('N_%d: vanishes on Fix (odd)' % order)
        continue
    f = strip(f)
    eqs.append(f)
    info.append('N_%d: %d terms, degree %d, degrees %s' % (order, len(f), f.total_degree(), tuple(f.degrees())))
hF = params['hF']
kc = [hF * k * k + gam * gam - 4 * k * bet * gam, rho * k + 2 * bet * gam - 4 * k * bet * bet]
Mmon = m.ctx.term(exp_vec=m.M)
kc.append(m.field[6].compose(*sub, ctx=S) * bet * I - Mmon.compose(*sub, ctx=S) * rho * rho)
kc.append(m.field[8].compose(*sub, ctx=S))
assert all(kc), 'a Killing condition vanishes identically on Fix'
kc = [strip(f) for f in kc]
target = sum((c * f for c, f in zip(cint, kc)), S.constant(0))
guard = k * gam * bet
print('M128 gen_jobS: p %d, i %d, seed %d, K %d, guard weight %d, r4_mod sha256 %s' % (p, I, args.seed, args.K,
                                                                                     args.gw, sha[:16]))
print('symmetric constants (integers):', ints)
print('target coefficients c (integers):', cint)
print('build %.1f s' % (time.time() - t0))
for row in info:
    print('  ' + row)
for i, f in enumerate(kc):
    print('  KC%d: %d terms, degree %d' % (i + 1, len(f), f.total_degree()))
print('  target: %d terms, degree %d' % (len(target), target.total_degree()))

names = ('k', 'gam', 'bet', 'rho')
if args.chart == 'xbz':
    # Every N_k has monomials k^e gam^a bet^b rho^r with (e, a, b) = (1, 0, 0) or (0, 1, 1) mod 2 (checked): V_sigma is
    # invariant under the sign group G = {(e_k, e_g, e_b): e_k = e_g e_b} (order 4). Its invariant Laurent monomials
    # are e = a = b mod 2, with basis X = k^2, B = bet^2, Z = k gam bet: k^e gam^a bet^b = X^((e-a)/2) B^((b-a)/2) Z^a.
    # On the torus k gam bet != 0 the map (k, gam, bet) -> (X, B, Z) is onto the torus X B Z != 0 with the G-orbits as
    # fibres (char != 2), so V_sigma = preimage of V_red and every [1] (Rabinowitsch) is the same statement.
    # A polynomial in another coset is multiplied by k, gam or bet first; then shifted by a unit monomial X^i B^j Z^l.
    R = nmod_mpoly_ctx.get(('X', 'B', 'Z', 'rho'), modulus=p)

    def to_xbz(f):
        tm = list(f.terms())
        v = [x % 2 for x in tm[0][0][:3]]
        # the coset of the parity vector modulo {000, 111} picks the unit (k, gam or bet) that makes f invariant
        lift = (0, 0, 0) if v[0] == v[1] == v[2] else (1, 0, 0) if v[1] == v[2] else (0, 1, 0) if v[0] == v[2] \
            else (0, 0, 1)
        d = {}
        for ex, cf in tm:
            e, a, b, r = ex
            e, a, b = e + lift[0], a + lift[1], b + lift[2]
            assert e % 2 == a % 2 == b % 2, 'a monomial outside the invariant lattice: no sign symmetry'
            d[((e - a) // 2, (b - a) // 2, a, r)] = int(cf)
        mins = [min(ex[j] for ex in d) for j in range(3)]
        return R.from_dict({(x - mins[0], w - mins[1], z - mins[2], r): c for (x, w, z, r), c in d.items()})

    eqs = [to_xbz(f) for f in eqs]
    kc = [to_xbz(f) for f in kc]
    target = sum((c * f for c, f in zip(cint, kc)), R.constant(0))
    X_, B_, Z_, _r = R.gens()
    guard = X_ * B_ * Z_
    names = ('X', 'B', 'Z', 'rho')
    for i, f in enumerate(eqs):
        print('  xbz N_%d: %d terms, degree %d, degrees %s' % (2 * i + 2, len(f), f.total_degree(), tuple(f.degrees())))
    print('  xbz target: %d terms, degree %d' % (len(target), target.total_degree()))
kinds = {
    'main': (eqs, None),
    'rab': (eqs, target),
    'ctl': (eqs + kc, None),
    'kill': (kc, None),
    'ctlrab': (eqs + kc, target),
    'kill3rab': (kc[:3], target),
}
os.makedirs(args.out, exist_ok=True)
tag = 's%d_p%d_K%d%s_g%d' % (args.seed, p, args.K, '_' + args.chart if args.chart else '', args.gw)
bad = 0
for kind in args.kinds.split(','):
    polys, tgt = kinds[kind]
    path = os.path.join(args.out, '%s_%s.ms' % (tag, kind))
    w = msolve.write_input(path, polys, p, names, guards=[guard], target=tgt,
                           guard_weight=args.gw, target_weight=args.gw, keep_unused=True, aux_last=True)
    lint = msolve.lint_file(path).summary()
    bad += lint != 'OK'
    print('wrote %s: variables %s, %d polynomials, %d bytes, sha256 %s, lint %s'
          % (path, ','.join(w.variables), w.n_polys, os.path.getsize(path), w.sha256, lint))
sys.exit(1 if bad else 0)
