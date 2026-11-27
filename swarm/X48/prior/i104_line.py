# Last updated 2026-11-27 08:55 by the prior-art checker of X48 (Claude Opus 5.5)
"""I104 first test: X45's single-pole residue system (EC9 at g = 0, P5 = 0, guard h s kappa) with e3_1 eliminated by
the kappa pivot of P5, solved on a parameter line instead of the point (3, 7).

Counting: after the elimination there are 5 equations in the 4 core unknowns e3_2, e3_3, e4_2, e4_4 and the two
parameters h, s.  If the system has points on a generic line, the plane system is a curve, not `[1]`.
Usage: swarm/sw run X48 swarm/X48/prior/i104_line.py {line3|lineg|point H S|plane} [--timeout T]"""
import sys, argparse, pickle
from pathlib import Path
from functools import lru_cache
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'swarm/X45'))
sys.path.insert(0, str(ROOT/'swarm/M40'))
from flint import nmod_mpoly_ctx, Ordering
from audit import P, load, parts
from m40_red import _coeffs_in, _strip_units
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('mode', choices=['line3', 'lineg', 'point', 'plane'])
ap.add_argument('hs', nargs='*', type=int)
ap.add_argument('--timeout', type=float, default=600)
args = ap.parse_args()
OUT = ROOT/'swarm/X48/scratch'

with (ROOT/'swarm/M79/scratch/tmp/evencore_q.pkl').open('rb') as f:
    ec9 = pickle.load(f)
qnames, Q, rows, om = load()
_, _, kappa, _, p5, *_ = parts(qnames, Q, rows, om)
core = ec9['core_vars']
variables = tuple(core) + ('ph', 'ps')
ctx = nmod_mpoly_ctx.get(variables, P, Ordering.degrevlex)
base = dict(zip(variables, ctx.gens()))
elim = {n: (num, piv) for n, num, piv in ec9['elim']}
one = ctx.constant(1)
coef = lambda c: int(c.numerator)*pow(int(c.denominator), -1, P) % P

def evaluate(data, names):
    terms = [(m, c) for m, c in data.items() if not m[names.index('pg')]]
    if not terms:
        return ctx.constant(0), one
    deps = [(j, value(n), max(m[j] for m, c in terms)) for j, n in enumerate(names) if any(m[j] for m, c in terms)]
    den = one
    for _, (_, d), n in deps:
        den *= d**n
    out = ctx.constant(0)
    for m, c in terms:
        v = ctx.constant(coef(c))
        for j, (a, d), n in deps:
            v *= a**m[j]*d**(n-m[j])
        out += v
    return out, den

@lru_cache
def value(n):
    if n in base:
        return base[n], one
    num, piv = elim[n]
    a, b = evaluate(num, ec9['names'])
    c, d = evaluate(piv, ec9['names'])
    assert len(c) == 1 and all(not c.degrees()[variables.index(j)] for j in core)
    return a*d, b*c

hsi = [variables.index('ph'), variables.index('ps')]
def projected(data, names):
    a, _ = evaluate(data, names)
    return _strip_units(a, hsi, ctx)

rows5 = [projected(f, ec9['names']) for f in ec9['core']]
p5p = projected(p5.to_dict(), qnames)
kap = projected(kappa.to_dict(), qnames)
ib = variables.index('e3_1')
piv = p5p.derivative(ib)
assert not piv.degrees()[ib] and p5p.degrees()[ib] == 1
q, r = divmod(piv, kap)
assert not r and q.is_constant(), 'P5 pivot is not a constant times kappa'
num = -(p5p - base['e3_1']*piv)
red = []
for f in rows5:
    d = f.degrees()[ib]
    if d > 0:
        f = sum((c*num**k*piv**(d-k) for k, c in _coeffs_in(f, ib, ctx).items()), ctx.constant(0))
    f = _strip_units(f, hsi, ctx)
    while True:                      # kappa is a unit on the chart: strip its powers
        qq, rr = divmod(f, kap)
        if rr or not qq:
            break
        f = qq
    red.append(f)
print('EC9 rows after e3_1 = -P5_0/(c kappa):', [(len(f), f.total_degree()) for f in red], flush=True)
print('kappa terms', len(kap), 'uses', [n for n, d in zip(variables, kap.degrees()) if d], flush=True)
guard = base['ph']*base['ps']*kap
unk = [n for n in variables if n != 'e3_1']

if args.mode == 'plane':
    fs, gs, tag = red, [guard], 'plane'
else:
    if args.mode == 'line3':
        H, S = ctx.constant(3), base['ps']
    elif args.mode == 'lineg':     # a generic line h = 3 + 5 t, s = 7 + 11 t with t = ps
        H, S = 3 + 5*base['ps'], 7 + 11*base['ps']
    else:
        H, S = ctx.constant(args.hs[0]), ctx.constant(args.hs[1])
    imgs = [H if n == 'ph' else S if n == 'ps' else base[n] for n in variables]
    fs = [f.compose(*imgs) for f in red]
    gs = [guard.compose(*imgs)]
    tag = args.mode + ('_%d_%d' % tuple(args.hs) if args.mode == 'point' else '')
used = [n for i, n in enumerate(variables) if any(f.degrees()[i] > 0 for f in fs+gs)]
path = OUT/('i104_%s.ms' % tag)
w = msolve.write_input(path, fs, P, used, guards=gs)
print('input', path.name, w.sha256, w.nbytes, 'variables', used, flush=True)
run = msolve.run_msolve(path, mode='g2', linalg=2, threads=4, timeout=args.timeout, max_rss_gb=2.6)
a = run.answer
print(run.summary(), flush=True)
if a.ok:
    print('status', a.status, 'vdim', a.vdim(), flush=True)
    if a.status == msolve.BASIS:
        print('basis elements', len(a.basis), 'leading monomials', a.leading_monomials()[:12], flush=True)
else:
    sys.exit(3)
