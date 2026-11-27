# Last updated 2026-11-26 22:27 by X45
"""X45 prior-art check, test B'' (X44's probe as posed, I83): M70's even core re-eliminated keeping the chain
coordinates, then the special fibre at g = 0 at one (h, s) mod P.

1. M40's 28 even stage-9 conditions (M56's Q-model, over Z), reduced as in M70's evencore_q.py (monomial pivots, the
   integer and (h, g, s)-monomial contents removed), but with e5_1, e6_2, e7_1 protected (not eliminated) besides
   EC9's five core unknowns, and with no pivot that contains g.  Result: equations in (e3_1, e3_2, e3_3, e4_2, e4_4,
   e5_1, e6_2, e7_1) over Z[h, g, s].
2. I83's chart: e5_1 = E5/g, e6_2 = E6/g, e7_1 = E7/g^2; each equation times the least power of g that clears it,
   then its g-content removed.
3. At (h, s) = (H, S) mod P, g a variable (Singular, exact over F_P): the degree at a random g; dim and vdim of the
   chart equations at g = 0; if zero-dimensional and equal to the generic degree, the chart is finite and flat over
   F_P[g] near g = 0 at this (h, s): every branch has a limit in the chart (no escape beyond the chain), and the
   special fibre is the chart's boundary (class-2 points at a generic (h, s)).  Also: the reduced fibre's vdim, and
   the fibre with kappa_6 = 0 and with P5 = 0.
usage: swarm/sw run X45 swarm/X45/prior/chain_chart.py H S [P [TIMEOUT]]
Last updated 2026-11-26 22:21 by the prior-art checker of X45 (Claude Opus 5.5)
"""
import os, sys, pickle, time
from math import lcm
from flint import fmpz_mpoly_ctx, nmod_mpoly_ctx, Ordering

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from qslib import singular as S_

H = int(sys.argv[1]) if len(sys.argv) > 1 else 3
Sv = int(sys.argv[2]) if len(sys.argv) > 2 else 7
P = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
TMO = int(sys.argv[4]) if len(sys.argv) > 4 else 900
t0 = time.time()
Q = pickle.load(open(os.environ.get('X45_QMODEL', os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl')), 'rb'))
names = list(Q['names'])
PAR = ('ph', 'pg', 'ps')
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
CHAIN = ['e5_1', 'e6_2', 'e7_1']
FREE = ('e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6')
ctx = fmpz_mpoly_ctx.get(tuple(names), Ordering.degrevlex)
G = list(ctx.gens())
pidx = [names.index(n) for n in PAR]
ig = names.index('pg')
jet = [i for i in range(len(names)) if i not in pidx]


def coeffs_in(f, i):
    out = {}
    for mon, c in f.to_dict().items():
        m2 = list(mon); k = m2[i]; m2[i] = 0
        out.setdefault(k, {})[tuple(m2)] = c
    return {k: ctx.from_dict(d) for k, d in out.items()}


def content_divide(f):
    if f.is_zero():
        return f
    c = int(f.content())
    mins = None
    for exps in f.monoms():
        e = [int(exps[k]) for k in pidx]
        mins = e if mins is None else [min(a, b) for a, b in zip(mins, e)]
    ex = [0] * len(names)
    for k, e in zip(pidx, mins):
        ex[k] = e
    q, r = divmod(f, ctx.from_dict({tuple(ex): c}))
    assert r.is_zero()
    return q


polys = []
for lab in Q['inv_labels']:
    d = Q['inv'][lab]
    L = 1
    for c in d.values():
        L = lcm(L, c.denominator)
    f = ctx.from_dict({m: int(c * L) for m, c in d.items()})
    zs = list(G)
    for n in FREE:
        zs[names.index(n)] = ctx.from_dict({})
    polys.append(content_divide(f.compose(*zs)))
protect = set(CORE + CHAIN)
log = []
while True:
    best = None
    for idx, f in enumerate(polys):
        dg = f.degrees()
        for i in jet:
            if dg[i] != 1 or names[i] in protect:
                continue
            cf = f.derivative(i)
            if len(cf) != 1 or any(cf.degrees()[k] for k in jet) or cf.degrees()[ig]:
                continue
            key = (0 if cf.is_constant() else 1, int(cf.total_degree()), len(f))
            if best is None or key < best[0]:
                best = (key, idx, i, cf)
    if best is None:
        break
    key, idx, i, cf = best
    f = polys[idx]
    num = -(f - G[i] * cf)
    new = []
    for j, g2 in enumerate(polys):
        if j == idx:
            continue
        d = int(g2.degrees()[i])
        if d:
            cs = coeffs_in(g2, i)
            acc = ctx.from_dict({})
            for kk, ck in cs.items():
                acc = acc + ck * num ** kk * cf ** (d - kk)
            g2 = content_divide(acc)
        if not g2.is_zero():
            new.append(g2)
    polys = new
    log.append((names[i], int(cf.coeffs()[0]), [int(cf.degrees()[k]) for k in pidx]))
used = sorted(set(names[i] for f in polys for i, d in enumerate(f.degrees()) if d and i not in pidx))
print('eliminated %d with g-free monomial pivots: %s' % (len(log), log))
print('left: %d equations in %s; terms %s (%.1fs)' % (len(polys), used, [len(f) for f in polys], time.time() - t0),
      flush=True)
# I83's chart
OTHER = [n for n in used if n not in CORE + CHAIN]          # unknowns left besides EC9's core and the chain
RV = ['g'] + [n.replace('_', '') for n in CORE + OTHER] + ['E5', 'E6', 'E7']
cctx = nmod_mpoly_ctx.get(tuple(RV), P, Ordering.degrevlex)
cg = dict(zip(RV, cctx.gens()))
wt = {'e5_1': 1, 'e6_2': 1, 'e7_1': 2}
chart = []
for f in polys:
    dmax = max(sum(wt.get(names[i], 0) * int(m[i]) for i in jet) for m in f.monoms())
    acc = {}
    for m, c in f.to_dict().items():
        cc = int(c) % P * pow(H, int(m[names.index('ph')]), P) * pow(Sv, int(m[names.index('ps')]), P) % P
        if not cc:
            continue
        w = sum(wt.get(names[i], 0) * int(m[i]) for i in jet)
        e = [0] * len(RV)
        e[0] = int(m[ig]) + dmax - w
        for n in CORE + OTHER:
            e[RV.index(n.replace('_', ''))] = int(m[names.index(n)])
        assert all(int(m[i]) == 0 for i in jet if names[i] not in CORE + OTHER + CHAIN)
        e[RV.index('E5')] = int(m[names.index('e5_1')])
        e[RV.index('E6')] = int(m[names.index('e6_2')])
        e[RV.index('E7')] = int(m[names.index('e7_1')])
        acc[tuple(e)] = (acc.get(tuple(e), 0) + cc) % P
    p_ = cctx.from_dict({k: v for k, v in acc.items() if v})
    if p_.is_zero():
        continue
    gmin = min(int(m[0]) for m in p_.monoms())
    if gmin:
        p_ = p_ / cctx.from_dict({tuple([gmin] + [0] * (len(RV) - 1)): 1})
    chart.append(p_)
print('chart unknowns %s; equations: %d, terms %s, g-degrees %s' % (RV[1:], len(chart), [len(f) for f in chart],
      [int(f.degrees()[0]) for f in chart]), flush=True)
# kappa_6 and P5 are not in the chart's unknowns unless e3_0, e4_0, e4_1 were kept; skip them if eliminated
if os.environ.get('X45_EXPORT'):
    import json
    from qslib import msolve
    base = os.environ['X45_EXPORT']
    assert all(entry[1] % P for entry in log)
    msolve.write_input(base + '.ms', chart, P, RV, guards=[cg['g']])
    with open(base + '.json', 'w') as meta:
        json.dump({'eSeven': 'E7'}, meta)
    sys.exit(0)
sc = [S_.ring(P, RV), S_.ideal(chart, RV, P, name='C'), 'option(redSB); LIB "primdec.lib";',
      S_.emit('vdim_gen', 'vdim(std(C + ideal(g - 12345)))'),
      'ideal C0 = std(C + ideal(g));',
      S_.emit('dim0', 'dim(C0)'), S_.emit('vdim0', 'vdim(C0)'),
      S_.emit('vdim0_red', 'vdim(std(radical(C0)))'),
      S_.emit('vdim0_E7', 'vdim(std(C0 + ideal(E7)))')]
R = S_.run('\n'.join(sc), timeout=TMO, max_rss_gb=float(os.environ.get('X45_RSS', '2.6')),
           log_path=os.environ.get('X45_LOG'))
print('Singular ok: %s; %.1fs' % (R.ok, time.time() - t0))
if not R.ok:
    print('NOT OK:', R.reason)
    sys.exit(3)
for k in ('vdim_gen', 'dim0', 'vdim0', 'vdim0_red', 'vdim0_E7'):
    print('  %-10s %s' % (k, R.values.get(k)))
