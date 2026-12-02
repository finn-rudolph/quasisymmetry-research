"""M132 brief writer, first test: sizes of the stellarator-symmetric conditions N_k = X^k Xi_4 on Fix with the five
symmetric constants SYMBOLIC (all constants free), in the dilation chart k = 1.

Model: M126's level-<=4 field as exported by X64 (swarm/X64/lane/r4_exact.json, read-only), raw 9 state variables,
prolongation as in swarm/X64/lane/r4_mod.py (Model.prolong: monomial denominators cleared), but over the ring
F_p[state, hF, hFF, omF, lFF, lGG] (omG = lFG = 0). After each prolongation N_k is restricted to Fix
(K = Kb = k, g = i gam, gb = -i gam, Q = i bet, Qb = -i bet, Q' = Qb' = rho, J = 0) with k = 1: the dilation
(weights below, from weights.py) acts on k with weight 1, so on the guard k != 0 it can be normalised to k = 1, with
no strata. Prints, per order: terms, total degree, degree in each variable, wall time, memory.

Usage: python symconst_sizes.py [--K 12] [--p 65537] [--conj]   (--conj uses the other square root of -1)
"""
import argparse, json, resource, sys, time
from collections import defaultdict
from pathlib import Path
from flint import nmod_mpoly_ctx

ROOT = Path(__file__).resolve().parents[3]
STATE = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
SYM = ('hF', 'hFF', 'omF', 'lFF', 'lGG')
ZERO = ('omG', 'lFG')
INV = {'u0': 'K0', 'ub0': 'Kb0', 'q0': 'Q0', 'qb0': 'Qb0'}
NAMES = STATE + SYM

ap = argparse.ArgumentParser()
ap.add_argument('--K', type=int, default=12)
ap.add_argument('--p', type=int, default=65537)
ap.add_argument('--conj', action='store_true')
ap.add_argument('--fixvars', default='gam,bet,rho', help='Fix variables kept (k = 1 always)')
args = ap.parse_args()
p = args.p
from sympy import sqrt_mod
I = int(sqrt_mod(-1, p)); I = min(I, p - I)
if args.conj:
    I = p - I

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
assert inverted <= set(range(9))
M = tuple(max([0] + [int(j == i and j in inverted) - e[j] for i, f in enumerate(rhs) for e in f]) for j in range(n))
den0 = tuple(max(0, -min(e[j] for e in xi)) for j in range(n))
clear = lambda f, den: ctx.from_dict({tuple(a + b for a, b in zip(e, den)): v for e, v in f.items()})
field = [clear(f, M) for f in rhs]
logfield = {j: f // ctx.gen(j) for j, f in enumerate(field) if j in inverted}
num, den = clear(xi, den0), den0

fixv = args.fixvars.split(',')
S = nmod_mpoly_ctx.get(tuple(fixv) + SYM, modulus=p)
G = dict(zip(fixv + list(SYM), S.gens()))
one = S.constant(1)
gam, bet, rho = G.get('gam', one), G.get('bet', one), G.get('rho', one)
sub = [one, one, gam * I, gam * (p - I), bet * I, bet * (p - I), rho, rho, S.constant(0)] + [G[s] for s in SYM]


def prolong(num, den):
    dx = ctx.constant(0)
    for i, f in enumerate(field):
        dx.iadd(num.derivative(i) * f)
    corr = sum((den[j] * f for j, f in logfield.items() if den[j]), ctx.constant(0))
    dx.isub(num * corr)
    return dx, tuple(a + b for a, b in zip(den, M))


def strip(f):
    e = list(f.term_content().degrees())
    for j, s in enumerate(S.names()):
        if s in SYM or s == 'rho':
            e[j] = 0
    return f // S.term(exp_vec=tuple(e))


print('p %d, i %d, field term counts %s, M %s' % (p, I, [len(f) for f in field], M), flush=True)
t0 = time.time()
for k in range(1, args.K + 1):
    t1 = time.time()
    num, den = prolong(num, den)
    f = num.compose(*sub, ctx=S)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
    if k % 2:
        print('N_%d raw terms %d; on Fix: %s  (%.1f s, %d MB)' % (k, len(num), 'zero' if not f else 'NONZERO %d' % len(f),
                                                              time.time() - t1, rss), flush=True)
        assert not f
        continue
    f = strip(f)
    degs = dict(zip(S.names(), f.degrees()))
    # degree in the constants jointly
    dc = max(sum(e[len(fixv):]) for e in f.monoms())
    import hashlib; hh = hashlib.sha256(str(sorted(f.to_dict().items())).encode()).hexdigest()[:12]
    print("  hash N_%d %s" % (k, hh))
    print('N_%d raw terms %d; on Fix (k=1): %d terms, total degree %d, joint degree in constants %d, degrees %s '
          '(%.1f s, %d MB)' % (k, len(num), len(f), f.total_degree(), dc, degs, time.time() - t1, rss), flush=True)
print('total %.1f s' % (time.time() - t0))
