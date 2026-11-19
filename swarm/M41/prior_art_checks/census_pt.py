"""Prior-art check M41: cost of one census point of (ii-a) / (i) from M31's symbolic exports (scratch only).
usage: census_pt.py iia|i p L  h0 g0 [s0] [h0 g0 [s0] ...]
Loads swarm/M31/runs/{iia,i3}_L10.json once, maps to Z/p, specialises the parameters, keeps conditions of stage <= L,
fraction-free linear elimination mod p with numeric pivots (qslib.engines.axis.lin_elim), then msolve -g 1 per
target (Rabinowitsch for (ii-a): nr2, ni2) or the unit test for (i); for stage 9 also the degree of the non-symmetric
part (target nr2) via msolve -g 1 leading ideal + Singular vdim."""
import sys, os, time, json, subprocess
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))  # repository root
from flint import nmod_mpoly_ctx, Ordering
from qslib.engines.axis import lin_elim
from qslib import msolve as qm

S = os.path.dirname(os.path.abspath(__file__))
part, p, L = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rest = sys.argv[4:]
npar = 3 if part == 'i' else 2
pts = [tuple(int(x) for x in rest[i:i + npar]) for i in range(0, len(rest), npar)]
fn = 'swarm/M31/runs/%s_L10.json' % ('i3' if part == 'i' else 'iia')
t0 = time.time()
d = json.load(open(fn))
names = d['names']
ctx = nmod_mpoly_ctx.get(names, p, Ordering.degrevlex)
conds = []
for st, lab, dd in d['conds']:
    if st > L:
        continue
    terms = {}
    for k, v in dd.items():
        num, _, den = (v + '/1').partition('/')
        den = den.split('/')[0]
        c = int(num) * pow(int(den), -1, p) % p
        if c:
            terms[tuple(int(e) for e in k.split(','))] = c
    conds.append((st, ctx.from_dict(terms)))
print('load %s mod %d, stage <= %d: %d conditions (%.1f s)' % (fn.split('/')[-1], p, L, len(conds), time.time() - t0), flush=True)
pnames = ['h0', 'g0', 's0'][:npar]
targets = tuple(os.environ.get('TG', 'nr2,ni2').split(',')) if part == 'iia' else ()
for pt in pts:
    t1 = time.time()
    gens = list(ctx.gens())
    img = [ctx.from_dict({(0,) * len(names): pt[pnames.index(n)] % p}) if n in pnames else gens[i] for i, n in enumerate(names)]
    polys = [f.compose(*img) for st, f in conds]
    polys = [f for f in polys if not f.is_zero()]
    const = [f for f in polys if f.is_constant()]
    red, subs, _ = lin_elim(polys, names, p, protect=targets)
    t2 = time.time()
    used = sorted({names[i] for f in red for i, e in enumerate(f.degrees()) if e}, key=names.index)
    res = []
    labels = [None] if part == 'i' else list(targets)
    for tg in labels:
        if tg is not None and tg not in used:
            res.append((tg, 'absent'))
            continue
        path = os.path.join(S, 'cp_%s_%d_%s_%s.ms' % (part, p, '_'.join(map(str, pt)), tg or 'base'))
        target = ctx.gens()[names.index(tg)] if tg else None
        w = qm.write_input(path, red, p, names, target=target)
        r = qm.run_msolve(path, timeout=600, mode='g1', threads=1)
        a = r.answer
        info = 'unit' if a.is_unit else ('NOT unit, %d LMs' % len(a.leading_monomials()) if a.ok else 'NO ANSWER')
        if a.ok and not a.is_unit:
            try:
                info += ', vdim %s' % (a.vdim(),)
            except Exception as e:
                info += ', vdim ? %s' % str(e)[:60]
        res.append((tg, info, '%.1fs' % r.seconds, '%dMB' % ((r.max_rss_kb or 0) // 1024)))
    print(pt, 'L=%d: %d conds -> %d after elim, %d vars %s; const %d; elim %.1fs; %s; total %.1fs' % (
        L, len(polys), len(red), len(used), used, len(const), t2 - t1, res, time.time() - t1), flush=True)
