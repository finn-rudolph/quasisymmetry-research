"""M138 referee (own exporter, not the lane's elim.py): elimination ideal of the kappa-homogenised plane core restricted
to a 2-dimensional subspace W of (t, u, kappa)-space, by msolve -e 5 (exact linear algebra -l 2, --elim-drl 0).
Construction: homogenise each generator with kappa (Kummer weights s1v 3, nr2 2, nr3 4, ni2 3, ni3 5; t, u, kappa 1) in
the ring (unknowns, t, u, k); compose t, u, k -> linear forms in m, l; then the Kummer image v -> v^w of the unknowns
(standard-homogeneous; same elimination ideal by flatness, qslib/README 'Weighted inputs').
usage: ref_affw.py CORE_PLANE.pkl OUTDIR a1:b1:a2:b2:a3:b3 [--threads 4] [--maxgb 3.6] [--write-only]"""
import sys, pickle, argparse, time, json
from pathlib import Path
from collections import Counter
from flint import nmod_mpoly_ctx
from qslib import msolve
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('outdir'); ap.add_argument('W')
ap.add_argument('--threads', type=int, default=4); ap.add_argument('--maxgb', type=float, default=3.6)
ap.add_argument('--timeout', type=float, default=3000); ap.add_argument('--write-only', action='store_true')
a = ap.parse_args(); t0 = time.time()
C = pickle.load(open(a.core, 'rb'))
P, names, params = C['p'], list(C['names']), list(C['params'])
assert params == ['t', 'u'], params
KW = {'s1v': 3, 'nr2': 2, 'nr3': 4, 'ni2': 3, 'ni3': 5}
unk = [x for x in names if x not in params]
assert sorted(unk) == sorted(KW)
w = [KW.get(x, 1) for x in names]
R1 = nmod_mpoly_ctx.get(unk + ['t', 'u', 'k'], P, 'degrevlex')
R2 = nmod_mpoly_ctx.get(unk + ['m', 'l'], P, 'degrevlex')
S = [int(x) for x in a.W.split(':')]
g = dict(zip(unk + ['m', 'l'], R2.gens()))
img = [g[x] for x in unk] + [S[0] * g['m'] + S[1] * g['l'], S[2] * g['m'] + S[3] * g['l'], S[4] * g['m'] + S[5] * g['l']]
perm = [names.index(x) for x in unk + ['t', 'u']]
polys = []
for poly in C['polys']:
    d = {}
    wd = {e: sum(x * y for x, y in zip(e, w)) for e, c in poly.items() if c % P}
    top = max(wd.values())
    for e in wd:
        d[tuple(e[i] for i in perm) + (top - wd[e],)] = poly[e] % P
    f = R1.from_dict(d).compose(*img, ctx=R2)
    if f == 0:
        continue
    # Kummer image of the unknowns
    k = {tuple(e[i] * KW[unk[i]] for i in range(len(unk))) + tuple(e[len(unk):]): int(c) for e, c in f.to_dict().items()}
    polys.append(k)
degs = Counter()
for p in polys:
    ds = {sum(e) for e in p}
    assert len(ds) == 1, 'not homogeneous'
    degs[ds.pop()] += 1
out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
tag = 'ref_W%s_p%d' % (a.W.replace(':', '.').replace('-', 'm'), P)
info = msolve.write_input(str(out / (tag + '.ms')), polys, P, variables=unk + ['m', 'l'], keep_unused=True)
print('input %s: %d polys, degrees %s, sha256 %s' % (tag, info.n_polys, dict(sorted(degs.items())), info.sha256), flush=True)
if a.write_only:
    sys.exit(0)
run = msolve.run_msolve(info.path, timeout=a.timeout, mode='g2', threads=a.threads, elim=len(unk), elim_drl=0, linalg=2,
                        max_rss_gb=a.maxgb)
print(run.summary(), flush=True)
ans = run.answer
if not ans.ok:
    print('NO ANSWER: %s' % ans.reason); sys.exit(3)
if ans.is_unit:
    print('unit ideal'); sys.exit(0)
E = list(ans.elimination_ideal())
Rml = nmod_mpoly_ctx.get(['m', 'l'], P, 'degrevlex')
dl = []
for s in E:
    # own reading: total degree of each term; every element must be homogeneous
    terms = s.replace('-', '+-').split('+')
    tds = set()
    for t in terms:
        t = t.strip()
        if not t: continue
        td = 0
        for f in t.split('*'):
            f = f.strip().lstrip('-')
            if f in ('m', 'l'): td += 1
            elif f.startswith(('m^', 'l^')): td += int(f[2:])
        tds.add(td)
    assert len(tds) == 1, s[:200]
    dl.append(tds.pop())
print('RESULT %s: %d basis elements, degrees %s; PURE DEGREE %s' % (tag, len(dl), dict(sorted(Counter(dl).items())), min(dl) if dl else None))
json.dump({'tag': tag, 'sha256': info.sha256, 'degrees': dl, 'basis': E}, open(out / (tag + '.json'), 'w'))
print('[%.0f s] done' % (time.time() - t0))
