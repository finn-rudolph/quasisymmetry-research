r"""X64 referee: the stellarator-symmetric form of (R4) at one symmetric constant point, W free, mod p.

At a symmetry point of a stellarator-symmetric germ (M126 r4_sym.py, Lemma 7.1): K = Kb = k, g = i gam, gb = -i gam,
Q = i bet, Qb = -i bet, Q' = Qb' = rho, J = 0, and omega_G = l_FG = 0. Every symmetric solution passes through this
4-dimensional set Fix (k, gam, bet, rho) (W = 2i(K gb - Kb g) = 4 k gam is free), and along it Xi_4 is even in s, so
the odd X^k Xi_4 vanish on Fix (checked below) and the conditions are X^k Xi_4 = 0, k = 2, 4, 6, ...
No slicing is needed: the symmetry points of all symmetric solutions at these constants lie in
  V_sigma = Fix /\ {X^(2m) Xi_4 = 0, m >= 1} /\ {k bet gam != 0}.
If V_sigma is finite and consists of Killing points, no non-Killing symmetric solution exists at these constants,
for any W. Killing symmetric jets: m := rho + 2 bet (gam - 2 k bet)/k = 0 (M126).

Usage: python sym_fix.py LANE_DIR [--seed S] [--K 10] [--p 65537] [--run]
"""
import argparse, os, random, subprocess, sys, time
sys.path.insert(0, sys.argv[1])
from flint import nmod_mpoly_ctx
import r4_mod

ap = argparse.ArgumentParser()
ap.add_argument('lane')
ap.add_argument('--seed', type=int, default=7)
ap.add_argument('--K', type=int, default=10)
ap.add_argument('--p', type=int, default=65537)
ap.add_argument('--run', action='store_true')
ap.add_argument('--write', default='', help='only write the msolve input to this path (for a cluster job) and exit')
ap.add_argument('--only-killing', action='store_true', help='solve Fix /\\ {Killing conditions} alone (do the symmetric Killing points exist?)')
ap.add_argument('--la', default='2', help='msolve linear algebra (-l): 2 exact (default), 44 probabilistic')
ap.add_argument('--threads', type=int, default=7)
ap.add_argument('--seconds', type=int, default=1200)
ap.add_argument('--killing-eq', action='store_true', help='adjoin the Killing condition m = 0 (positive control)')
ap.add_argument('--tac', action='store_true', help='phase-quotient coordinates on Fix: t = 1/k^2, a = g/K, c = Kb Q/K, u = Q1/Q (section K = 1)')
args = ap.parse_args()
p = args.p
from sympy import sqrt_mod
I = int(sqrt_mod(-1, p))
rng = random.Random(args.seed)
params = {k: rng.randrange(1, p) for k in r4_mod.PARAM}
params['omG'] = 0
params['lFG'] = 0


def settings(pp, s, killing):
    return I, dict(params), 1


r4_mod.settings = settings
m = r4_mod.Model(p, 0, False, 'raw')
S = nmod_mpoly_ctx.get(('k', 'gam', 'bet', 'rho', 'z'), modulus=p)
k, gam, bet, rho, z = S.gens()
sub = [k, k, gam * I, gam * (p - I), bet * I, bet * (p - I), rho, rho, S.constant(0)]
if args.tac:
    # same Fix in the section K = 1: Kb = 1/t, g = a, gb = b/t with b = -a, Q = c t, Qb = d/t with d = -c,
    # Q' = Q u, Qb' = Qb v with v = -u, J = 0.  Laurent in t: multiply by t^N afterwards (t is a unit).
    S = nmod_mpoly_ctx.get(('t', 'a', 'c', 'u', 'ti', 'z'), modulus=p)
    t, a, c, u, ti, z = S.gens()
    sub = [S.constant(1), ti, a, -a * ti, c * t, -c * ti, c * t * u, c * ti * u, S.constant(0)]
    k, gam, bet = t, a, c          # units for content removal / guard: t, a (W != 0), c (Q != 0)
num, den = m.num0, m.den0
eqs = []
info = []
start = time.time()
for order in range(1, args.K + 1):
    num, den = m.prolong(num, den)
    f = num.compose(*sub, ctx=S)
    if args.tac and f:
        # Laurent normalisation t*ti = 1
        d = {}
        for ex, cf in f.terms():
            e = list(ex); s_ = e[0] - e[4]
            e[0], e[4] = (s_, 0) if s_ >= 0 else (0, -s_)
            d[tuple(e)] = (d.get(tuple(e), 0) + int(cf)) % p
        f = S.from_dict({e: v for e, v in d.items() if v})
        if f:
            sh = max(ex[4] for ex, _ in f.terms())
            f = S.from_dict({(ex[0] + sh - ex[4], ex[1], ex[2], ex[3], 0, ex[5]): int(cf) for ex, cf in f.terms()})
    if order % 2:
        info.append((order, 'odd', 'vanishes on Fix' if not f else 'NONZERO (%d terms)' % len(f)))
        assert not f, 'odd prolongation does not vanish on Fix: symmetry set-up wrong'
        continue
    cont = f.term_content()
    ex = cont.degrees()
    f = f // S.term(exp_vec=(ex[0], ex[1], ex[2]) + (0,) * (len(ex) - 3))   # k, gam, bet (t, a, c) are units
    info.append((order, len(f), f.total_degree(), f.degrees()))
    eqs.append(f)
print('p', p, 'i', I, 'symmetric constants', params, 'build %.1fs' % (time.time() - start), flush=True)
for row in info:
    print('k', row, flush=True)
polys = eqs + [z * k * gam * bet - 1]
if args.killing_eq:
    # the symmetric Killing (equilibrium) conditions on Fix: Xa = 0, Xc = 0 (M126's m = 0), Q Q'' = Q'^2, J' = 0
    hF = params['hF']
    kill = [hF * k * k + gam * gam - 4 * k * bet * gam, rho * k + 2 * bet * gam - 4 * k * bet * bet]
    Mmon = m.ctx.term(exp_vec=m.M)
    q2 = m.field[6].compose(*sub, ctx=S)
    mm = Mmon.compose(*sub, ctx=S)
    kill.append(q2 * bet * I - mm * rho * rho)
    kill.append(m.field[8].compose(*sub, ctx=S))
    for f in kill:
        if f:
            cont = f.term_content().degrees()
            polys.append(f // S.term(exp_vec=(cont[0], cont[1], cont[2], 0, 0)))
if args.only_killing:
    polys = [polys[len(eqs)]] + polys[len(eqs) + 1:]
if args.write:
    names = 't,a,c,u,z' if args.tac else 'k,gam,bet,rho,z'
    if args.tac:
        T5 = nmod_mpoly_ctx.get(('t', 'a', 'c', 'u', 'z'), modulus=p)
        polys = [T5.from_dict({(e[0], e[1], e[2], e[3], e[5]): int(cf) for e, cf in f.terms()}) for f in polys]
    with open(args.write, 'w') as fh:
        fh.write(names + '\n%d\n' % p + ',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    print('wrote', args.write, len(polys), 'polynomials')
    sys.exit(0)
if args.run:
    work = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work')
    os.makedirs(work, exist_ok=True)
    tag = 'sym%s_s%d_K%d%s_l%s' % ('tac' if args.tac else '', args.seed, args.K, ('_onlykill' if args.only_killing else '_kill') if args.killing_eq else '', args.la)
    src, out, logf = (os.path.join(work, tag + e) for e in ('.ms', '.out', '.log'))
    with open(src, 'w') as fh:
        names = 't,a,c,u,z' if args.tac else 'k,gam,bet,rho,z'
        if args.tac:
            T5 = nmod_mpoly_ctx.get(('t', 'a', 'c', 'u', 'z'), modulus=p)
            polys = [T5.from_dict({(e[0], e[1], e[2], e[3], e[5]): int(cf) for e, cf in f.terms()}) for f in polys]
        fh.write(names + '\n%d\n' % p + ',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    st = time.time()
    with open(logf, 'w') as lf:
        rc = subprocess.call(['timeout', str(args.seconds), '/usr/bin/msolve', '-f', src, '-o', out, '-v', '2', '-g', '1', '-l', args.la,
                              '-t', str(args.threads)], stdout=lf, stderr=subprocess.STDOUT)
    res = open(out).read() if os.path.exists(out) else ''
    print('msolve rc', rc, 'wall %.1f' % (time.time() - st), 'output:', res[:3000], flush=True)
    os.remove(src)

if os.environ.get('SYM_PARITY'):
    for f in eqs:
        for idx, nm in enumerate(S.names()[:4]):
            par = {ex[idx] % 2 for ex, _ in f.terms()}
            print(nm, 'exponent parities', sorted(par), end='; ')
        # joint parities (a, c, u) and (t, c)
        print('joint (a,c,u) parity classes', sorted({(ex[1] % 2, ex[2] % 2, ex[3] % 2) for ex, _ in f.terms()}))
