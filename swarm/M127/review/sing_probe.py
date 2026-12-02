"""M127 referee: a second engine for Step 2 (no code shared with pprobe.py, maccert.py or dixon_abcd.c).

The ideal: an M112 export (M120's raw JSON), parsed by python-flint (Python's evaluator on chunks), homogenised by
this script in the transported parabolic weights (r_k 2k, i_k 2k-1, b_k 2k+1, t_k1 2k-3, parameters 1, eps 2;
the top degree of each generator taken over all its terms, so a model is "the homogenised ideal plus the zeroed
unknowns", as M120 and M127 define it), restricted to a line (b, g) = s (B1, B0) or kept universal.
Singular (char 2147483647, ordering wp(weights)) computes a standard basis truncated at degBound = N; for a
weighted-homogeneous ideal this is exact in every degree <= N.  Each target eps^A s^C r2 (eps^A b^I g^C r2) of degree
n <= N is reduced; printed per degree: the target monomials whose normal form is 0 and the rank of the normal forms
(dim K_n = number of targets - rank).

usage: SW_CORES=16-19 swarm/sw run M127 swarm/M127/review/sing_probe.py RAW WHICH NMIN NMAX [--zero v,..]
       [--prime P] [--timeout S] [--maxgb G]
"""
import argparse
import hashlib
import json
import sys
import time
from fractions import Fraction
from math import lcm
from pathlib import Path

import flint

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib import singular  # noqa: E402  (the fail-closed runner only)

ap = argparse.ArgumentParser()
ap.add_argument('raw'); ap.add_argument('which'); ap.add_argument('nmin', type=int); ap.add_argument('nmax', type=int)
ap.add_argument('--zero', default='')
ap.add_argument('--prime', type=int, default=2147483647)
ap.add_argument('--timeout', type=int, default=3000)
ap.add_argument('--maxgb', type=float, default=3.5)
ap.add_argument('--beta', type=int, default=0, help='the reading P_beta: (x,y,z) -> (mu^2 x, mu^beta y, mu^(beta+1) z), '
                'chi -> mu^(-3 beta) chi; beta = 0 is the lane\'s parabolic scaling; all beta agree on M119')
args = ap.parse_args()
T0 = time.time()


def say(m):
    print(f'[{time.time() - T0:7.1f} s] {m}', flush=True)


def Pw(v):
    if v in ('a', 'b', 'g', 's'):
        return 1
    if v == 'e':
        return 2
    k = int(v[1])
    be = args.beta
    return {'r': 2 * k - 2 * be, 'b': 2 * k + 1 - 2 * be, 'i': 2 * k - 1 + 2 * be, 't': 2 * k - 3 + 4 * be}[v[0]]


def to_dict(text, names):
    ctx = flint.fmpq_mpoly_ctx.get(names, 'lex')
    env = dict(zip(names, ctx.gens()))
    env['Q'] = flint.fmpq
    s = text.replace(' ', '').replace('^', '**')
    cuts = [0] + [i for i in range(1, len(s)) if s[i] in '+-' and s[i - 1] != '*'] + [len(s)]
    out = ctx.from_dict({})
    for a in range(0, len(cuts) - 1, 300):
        chunk = s[cuts[a]:cuts[min(a + 300, len(cuts) - 1)]].replace('/', '*Q(1)/')
        out += eval(compile(chunk, '<p>', 'eval'), {'__builtins__': {}}, env)
    return {tuple(int(x) for x in e): Fraction(int(c.p), int(c.q)) for e, c in out.to_dict().items()}


raw = (ROOT / args.raw).read_bytes() if not Path(args.raw).is_absolute() else Path(args.raw).read_bytes()
d = json.loads(raw)
names0 = d['names']
zero = [v for v in args.zero.split(',') if v]
pars = [v for v in ('a', 'b', 'g') if v in names0]
univ = args.which == 'univ'
line = None if univ else dict(zip(pars, [Fraction(x) for x in args.which.split(':')]))
unk = [v for v in names0 if v not in pars and v not in zero]
vars_ = unk + (pars if univ else ['s']) + ['e']
W = [Pw(v) for v in vars_]
pos = {v: i for i, v in enumerate(vars_)}
gens = []
for gk in sorted(d['groups'], key=int):
    for t in d['groups'][gk]:
        f = to_dict(t, names0)
        top = max(sum(Pw(v) * x for v, x in zip(names0, e)) for e in f)
        h = {}
        for e, c in f.items():
            dg = sum(Pw(v) * x for v, x in zip(names0, e))
            assert (top - dg) % 2 == 0
            ex = [0] * len(vars_)
            dead = False
            for v, x in zip(names0, e):
                if not x:
                    continue
                if v in zero:
                    dead = True
                    break
                if v in pars and not univ:
                    c *= line[v] ** x
                    ex[pos['s']] += x
                else:
                    ex[pos[v]] += x
            if dead or c == 0:
                continue
            ex[pos['e']] = (top - dg) // 2
            ex = tuple(ex)
            h[ex] = h.get(ex, 0) + c
        h = {e: c for e, c in h.items() if c}
        if h:
            L = lcm(*[c.denominator for c in h.values()])
            gens.append({e: int(c * L) for e, c in h.items()})
for g in gens:
    assert len({sum(a * b for a, b in zip(W, e)) for e in g}) == 1


def ptext(g):
    out = []
    for e, c in g.items():
        mono = '*'.join(f'{v}^{x}' if x > 1 else v for v, x in zip(vars_, e) if x)
        out.append(f'({c})' + ('*' + mono if mono else ''))
    return '+'.join(out)


tpar = (['e'] + pars) if univ else ['e', 's']


def targets(n):
    left = n - Pw('r2')
    out = []

    def rec(i, rem, cur):
        v = tpar[i]
        if i == len(tpar) - 1:
            if rem % Pw(v) == 0:
                out.append(cur + [rem // Pw(v)])
            return
        x = 0
        while x * Pw(v) <= rem:
            rec(i + 1, rem - x * Pw(v), cur + [x])
            x += 1
    if left >= 0:
        rec(0, left, [])
    return ['*'.join([f'{v}^{x}' for v, x in zip(tpar, mu) if x] + ['r2']) for mu in out]


say(f'beta {args.beta}; ' f'{Path(args.raw).name} (sha256 {hashlib.sha256(raw).hexdigest()[:16]}..), {args.which}, zero {zero}: '
    f'{len(vars_)} variables {dict(zip(vars_, W))}, {len(gens)} generators of degrees '
    f'{sorted(sum(a * b for a, b in zip(W, next(iter(g)))) for g in gens)}; prime {args.prime}')
lines = [f'ring R = {args.prime}, ({",".join(vars_)}), wp({",".join(map(str, W))});', 'option(redSB);',
         'ideal I = ' + ',\n'.join(ptext(g) for g in gens) + ';',
         f'degBound = {args.nmax};', 'ideal G = std(I);', 'degBound = 0;']
for n in range(args.nmin, args.nmax + 1):
    tl = targets(n)
    lines.append('ideal T = ' + (','.join(tl) if tl else '0') + ';')
    lines.append('ideal NFT = reduce(T, G);')
    lines.append('string zs = ""; int ii; for (ii = 1; ii <= ncols(T); ii++) { if (NFT[ii] == 0) '
                 '{ zs = zs + string(T[ii]) + " "; } }')
    # rank of the normal forms: they are homogeneous of one degree, so interred is Gaussian elimination
    lines.append('ideal NI = interred(NFT); int rk = size(NI);')
    lines.append(singular.emit(f'n{n}_nt', 'ncols(T)'))
    lines.append(singular.emit(f'n{n}_rank', 'rk'))
    lines.append(singular.emit(f'n{n}_zero', 'zs'))
lines.append(singular.emit('gb_size', 'size(G)'))
run = singular.run('\n'.join(lines), timeout=args.timeout, max_rss_gb=args.maxgb, cores='16-19')
say(run.summary())
if not run.ok:
    say(f'RESULT: Singular did not finish ({run.reason}): unfinished, no conclusion')
    sys.exit(3)
v = run.values
say(f'truncated standard basis: {v["gb_size"]} elements')
for n in range(args.nmin, args.nmax + 1):
    nt, rk = int(v[f'n{n}_nt']), int(v[f'n{n}_rank'])
    zs = v[f'n{n}_zero'].split()
    if nt == 1 and not targets(n):
        nt = 0
    say(f'RESULT degree {n}: K_n dimension {nt - rk} of {nt} targets; monomials in the ideal: {", ".join(zs) or "none"}')
say('done')
