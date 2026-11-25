"""M87/M88 prior-art check, first test: generator-level leading systems of the stage-11 plane core h0 = 3 at the
boundary of the plane (g0 -> 0, s0 -> 0, (g0, s0) -> infinity, corners, jet escape).

Input: core60.py pickle of the plane h0 = 3 (50 polys in s1v nr2 nr3 ni2 ni3 + t = g0, u = s0, mod 65521).
For every weight vector w = (w_x (5), w_t, w_u) of a grid, a generator whose w-initial form is a single monomial
excludes every branch with valuation vector w (no torus zero). The survivors (every initial form has >= 2 terms) are
the grid points of the generators' tropical prevariety; for a sample of them the initial system is tested for torus
zeros mod p with msolve (Rabinowitsch variable on the product of all variables; one variable of non-zero weight set
to 1 by the torus action).
usage: trop_scan.py CORE.pkl OUTDIR [xr] [pr] [ntest]
"""
import sys, os, time, pickle, itertools, json
import numpy as np

core, outdir = sys.argv[1], sys.argv[2]
xr = int(sys.argv[3]) if len(sys.argv) > 3 else 3
pr = int(sys.argv[4]) if len(sys.argv) > 4 else 2
ntest = int(sys.argv[5]) if len(sys.argv) > 5 else 12
D = pickle.load(open(core, 'rb'))
names, p = D['names'], D['p']
print('core', core, 'names', names, 'p', p, 'polys', len(D['polys']), flush=True)
nv = len(names)
it, iu = names.index('t'), names.index('u')
ix = [i for i in range(nv) if i not in (it, iu)]
E = [np.array(list(f.keys()), dtype=np.int32) for f in D['polys']]
order = sorted(range(len(E)), key=lambda k: len(E[k]))

# weight grid: params (w_t, w_u) in [-pr, pr]^2, unknowns in [-xr, xr]^5; drop w = 0 and non-primitive vectors
rng_x = range(-xr, xr + 1)
W = []
for wt in range(-pr, pr + 1):
    for wu in range(-pr, pr + 1):
        for wx in itertools.product(rng_x, repeat=len(ix)):
            w = [0] * nv
            for i, v in zip(ix, wx):
                w[i] = v
            w[it], w[iu] = wt, wu
            if np.gcd.reduce(np.abs(w)) != 1:
                continue
            W.append(w)
W = np.array(W, dtype=np.int32)
print('weights', len(W), flush=True)


def region(w):
    wt, wu = int(w[it]), int(w[iu])
    if wt == 0 and wu == 0:
        return 'interior/jet-escape' if min(w[i] for i in ix) < 0 else 'interior/jets->0'
    if min(wt, wu) < 0 and max(wt, wu) > 0:
        return 'corner inf x 0 (%s)' % ('g0->inf,s0->0' if wt < 0 else 'g0->0,s0->inf')
    if min(wt, wu) < 0:
        return 'infinity (%s)' % ('both' if wt < 0 and wu < 0 else ('g0' if wt < 0 else 's0'))
    if wt > 0 and wu > 0:
        return 'corner g0->0,s0->0'
    return 'g0->0' if wt > 0 else 's0->0'


t0 = time.time()
alive = np.ones(len(W), dtype=bool)
killer = -np.ones(len(W), dtype=np.int32)
CH = 4000
for k in order:
    idx = np.nonzero(alive)[0]
    if len(idx) == 0:
        break
    Ek = E[k]
    for s in range(0, len(idx), CH):
        sub = idx[s:s + CH]
        M = Ek @ W[sub].T                    # terms x weights
        mn = M.min(axis=0)
        cnt = (M == mn).sum(axis=0)
        mono = cnt == 1
        alive[sub[mono]] = False
        killer[sub[mono]] = k
    print('poly %d (%d terms): alive %d (%.1fs)' % (k, len(Ek), alive.sum(), time.time() - t0), flush=True)

reg_all = {}
for w, a in zip(W, alive):
    r = region(w)
    reg_all.setdefault(r, [0, 0])
    reg_all[r][0] += 1
    reg_all[r][1] += int(a)
print('\nregion: weights scanned, survivors (no monomial initial form)')
for r in sorted(reg_all):
    print('  %-34s %7d %7d' % (r, reg_all[r][0], reg_all[r][1]))
surv = W[alive]
os.makedirs(outdir, exist_ok=True)
np.save(os.path.join(outdir, 'survivors.npy'), surv)

# sample survivors per region (seeded), plus named rays given on the command line as name=w1,...,w7
from qslib.msolve import write_input, run_msolve
rs = np.random.RandomState(87)
per = int(os.environ.get('PER_REGION', '4'))
pick = []
byreg = {}
for w in surv:
    byreg.setdefault(region(w), []).append(w)
only = os.environ.get('ONLY_REGION', '')
for r in sorted(byreg):
    if only and r != only:
        continue
    L = byreg[r]
    for j in rs.choice(len(L), size=min(per, len(L)), replace=False):
        pick.append(('grid', L[j]))
for spec in os.environ.get('RAYS', '').split(';'):
    if spec.strip():
        nm, ws = spec.split('=')
        pick.append((nm, np.array([int(v) for v in ws.split(',')], dtype=np.int32)))
print('torus tests:', len(pick), flush=True)
res = []
for nm, w in pick:
    w = np.array(w)
    polys = []
    for f, Ek in zip(D['polys'], E):
        m = Ek @ w
        sel = m == m.min()
        keys = [tuple(int(x) for x in e) for e in Ek[sel]]
        polys.append({e: f[e] for e in keys})
    # set one variable with non-zero weight to 1 (torus action), product of the others as Rabinowitsch target
    j1 = it if w[it] != 0 else (iu if w[iu] != 0 else int(np.nonzero(w)[0][0]))
    keep = [i for i in range(nv) if i != j1]
    P2 = []
    for f in polys:
        g = {}
        for e, c in f.items():
            e2 = tuple(e[i] for i in keep)
            g[e2] = (g.get(e2, 0) + c) % p
        g = {e: c for e, c in g.items() if c}
        if g:
            P2.append(g)
    vars2 = [names[i] for i in keep]
    target = {tuple(1 for _ in keep): 1}
    tag = 'w_' + '_'.join(str(int(v)) for v in w).replace('-', 'm')
    fin = os.path.join(outdir, tag + '.ms')
    write_input(fin, P2, p, vars2, target=target)
    run = run_msolve(fin, timeout=int(os.environ.get('MS_TIMEOUT', '90')), mode='g2', threads=4, cores='4-7')
    st = run.answer.status if run.answer is not None else 'none'
    line = dict(name=nm, w=dict(zip(names, [int(v) for v in w])), region=region(w), set1=names[j1], status=str(st),
                ok=bool(run.answer.ok) if run.answer is not None else False, seconds=round(run.seconds, 1),
                nterms=[len(f) for f in P2])
    res.append(line)
    print('TORUS', json.dumps(line), flush=True)
json.dump(dict(regions=reg_all, torus=res), open(os.path.join(outdir, 'scan.json'), 'w'))
print('done %.1fs' % (time.time() - t0))
