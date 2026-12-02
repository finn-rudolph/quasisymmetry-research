r"""M128 referee: the symmetries of the level-<=4 vector field X (r4_mod, raw chart) that underlie Job S.

Independent of gen_jobS.py's assertions (which inspect the computed N_k up to k = 12): here the vector field and
Xi_4 themselves are tested for exact identities of Laurent polynomials mod p, which give the claims for EVERY k.

State x = (K, Kb, g, gb, Q, Qb, Q1, Qb1, J); symmetric constants (omega_G = l_FG = 0), random, h_F < 0.
  sigma : (K, Kb, g, gb, Q, Qb, Q1, Qb1, J) -> (Kb, K, -gb, -g, -Qb, -Q, Qb1, Q1, sJ*J)   (M126 Lemma 7.1, complexified)
  R     : (g, gb, Q, Qb) -> -(g, gb, Q, Qb), the rest fixed, J -> sJ*J                       (a reversor)
  D1    : (K, Kb, g, gb) -> -(K, Kb, g, gb), the rest fixed                                  (rotation by pi, weights)
Tested: X(L x) = eps_L * L X(x) (eps = -1 for sigma, R: time reversal; +1 for D1) and Xi_4(L x) = Xi_4(x), for both
signs sJ, reporting which one holds.
Consequences (char p != 2), for every k >= 1, with X^k Xi_4 = num_k / mon_k (mon_k a monomial in K, Kb, Q, Qb):
  (a) X^k Xi_4 o sigma = (-1)^k X^k Xi_4; on the fixed set Fix of sigma the odd ones vanish (all k, not only k <= 11);
      Fix = {K = Kb, g = -gb, Q = -Qb, Q1 = Qb1, J = sJ J}: 4-dimensional iff sJ = -1 (J = 0 on Fix);
  (b) R and D1 preserve Fix and act there as (k, gam, bet, rho) -> (k, -gam, -bet, rho), (-k, -gam, bet, rho):
      they generate M128's group G = {(e_k, e_g, e_b): e_k = e_g e_b}; X^(2m) Xi_4 is invariant under R and D1, so
      num_(2m)|Fix is G-semi-invariant (character = the sign of mon_(2m) under G): all its monomials lie in one coset
      of {000, 111} in the parities of (k, gam, bet) -- M128's parity claim, for every even order.
Usage: python swarm/M128/review/field_symmetries.py [--p P] [--seed S]
"""
import argparse, random, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'swarm' / 'X64' / 'lane'))
import r4_mod

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--seed', type=int, default=2024)
a = ap.parse_args()
p = a.p
from sympy import sqrt_mod
I = int(sqrt_mod(-1, p))
rng = random.Random(a.seed)
params = {nm: rng.randrange(1, p) for nm in r4_mod.PARAM}
params['omG'] = 0
params['lFG'] = 0
params['hF'] = p - params['hF']          # any nonzero value; the sign is irrelevant mod p
r4_mod.settings = lambda pp, s, killing: (I, dict(params), 1)
m = r4_mod.Model(p, 0, False, 'raw')
assert m.names == r4_mod.STATE
rhs, xi = m.rhs, m.xi
N = len(m.names)
ix = {nm: j for j, nm in enumerate(m.names)}


def apply(f, perm, sign):
    """f(L x) for the signed permutation (L x)_{perm[j]} = sign[j] * x_j (f a Laurent dict)."""
    inv = [0] * N
    for j in range(N):
        inv[perm[j]] = j
    out = {}
    for e, c in f.items():
        ne = [0] * N
        cc = c
        for mpos in range(N):
            src = inv[mpos]
            ne[src] = e[mpos]
            if sign[src] == -1 and e[mpos] % 2:
                cc = -cc
        ne = tuple(ne)
        out[ne] = (out.get(ne, 0) + cc) % p
    return {e: v for e, v in out.items() if v}


def same(f, g, scale=1):
    d = dict(f)
    for e, v in g.items():
        d[e] = (d.get(e, 0) - scale * v) % p
    return all(v % p == 0 for v in d.values())


def make(spec):
    """spec: {source name: (target name, sign)}; unspecified coordinates fixed."""
    perm, sign = list(range(N)), [1] * N
    for s, (t, sg) in spec.items():
        perm[ix[s]], sign[ix[s]] = ix[t], sg
    return perm, sign


def test(name, spec, eps):
    perm, sign = make(spec)
    ok_f = all(same(apply(rhs[perm[j]], perm, sign), rhs[j], eps * sign[j]) for j in range(N))
    ok_xi = same(apply(xi, perm, sign), xi)
    bad = [m.names[j] for j in range(N) if not same(apply(rhs[perm[j]], perm, sign), rhs[j], eps * sign[j])]
    print('%-6s eps %+d: field %s%s; Xi_4 invariant %s' % (name, eps, 'OK' if ok_f else 'FAILS', '' if ok_f else
                                                       ' (components %s)' % bad, ok_xi))
    return ok_f and ok_xi


print('p %d, i %d, symmetric constants %s' % (p, I, params))
print('term counts of the field', [len(f) for f in rhs], 'Xi_4', len(xi))
res = {}
for sJ in (1, -1):
    sig = {'K': ('Kb', 1), 'Kb': ('K', 1), 'g0': ('gb0', -1), 'gb0': ('g0', -1), 'Q0': ('Qb0', -1),
           'Qb0': ('Q0', -1), 'Q1': ('Qb1', 1), 'Qb1': ('Q1', 1), 'J': ('J', sJ)}
    sig = {('K0' if s == 'K' else 'Kb0' if s == 'Kb' else s): (('K0' if t == 'K' else 'Kb0' if t == 'Kb' else t), sg)
           for s, (t, sg) in sig.items()}
    res[('sigma', sJ)] = test('sigma(sJ=%+d)' % sJ, sig, -1)
    R = {'g0': ('g0', -1), 'gb0': ('gb0', -1), 'Q0': ('Q0', -1), 'Qb0': ('Qb0', -1), 'J': ('J', sJ)}
    res[('R', sJ)] = test('R(sJ=%+d)' % sJ, R, -1)
D1 = {'K0': ('K0', -1), 'Kb0': ('Kb0', -1), 'g0': ('g0', -1), 'gb0': ('gb0', -1)}
res[('D1', 0)] = test('D1', D1, 1)
ok = res[('sigma', -1)] and (res[('R', -1)] or res[('R', 1)]) and res[('D1', 0)]
# U(1) weights: every monomial of X_j has weight W_j, Xi_4 weight 0 (so x(s) = exp(i tau W s) x0 solves x' = X(x)
# iff X(x0) = i tau W x0: the relative equilibria = Killing solutions; the residual is checked in series_fix_check.py)
Wt = [1, -1, 1, -1, 2, -2, 2, -2, 0]
wt = lambda e: sum(a * b for a, b in zip(e, Wt))
ok_w = all(wt(e) == Wt[j] for j in range(N) for e in rhs[j]) and all(wt(e) == 0 for e in xi)
print('U(1) weights (K, Kb, g, gb, Q, Qb, Q1, Qb1, J) = %s: field homogeneous and Xi_4 of weight 0: %s' % (Wt, ok_w))
ok = ok and ok_w
print('VERDICT:', 'sigma (with J -> -J), R and D1 are exact symmetries as stated: Fix is 4-dimensional with J = 0, '
      'odd X^k Xi_4 vanish on Fix and even ones are G-semi-invariant, for all k' if ok else 'NOT AS STATED')
sys.exit(0 if ok else 1)
