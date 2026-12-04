"""M138 referee (own code): strict transform of the three-parameter core on a line through the origin,
(h0, g0, s0) = x (A, B, C): restrict, divide each generator by its x-adic order x^e, homogenise with kappa (Kummer weights,
x and kappa weight 1), Kummer image, msolve -e 5 (-l 2, --elim-drl 0).  The strict-transform ideal contains the
restricted ideal, so an elimination ideal 0 here gives 0 for the restricted ideal too.
usage: ref_strict.py CORE_ALL.pkl OUTDIR A:B:C [--threads 4] [--maxgb 3.6]"""
import sys, pickle, argparse, time
from pathlib import Path
from collections import Counter
from flint import nmod_mpoly_ctx
from qslib import msolve
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('outdir'); ap.add_argument('L')
ap.add_argument('--threads', type=int, default=4); ap.add_argument('--maxgb', type=float, default=3.6)
a = ap.parse_args(); t0 = time.time()
C = pickle.load(open(a.core, 'rb')); P, names, params = C['p'], list(C['names']), list(C['params'])
assert params == ['t', 'u', 'v']
KW = {'s1v': 3, 'nr2': 2, 'nr3': 4, 'ni2': 3, 'ni3': 5}
unk = [x for x in names if x not in params]
L = [int(x) for x in a.L.split(':')]
R1 = nmod_mpoly_ctx.get(names, P, 'degrevlex'); R2 = nmod_mpoly_ctx.get(unk + ['x'], P, 'degrevlex')
g = dict(zip(unk + ['x'], R2.gens()))
img = [g[x] if x in unk else L[params.index(x)] * g['x'] for x in names]
polys, es = [], []
for poly in C['polys']:
    f = R1.from_dict({tuple(e): c % P for e, c in poly.items() if c % P}).compose(*img, ctx=R2)
    if f == 0: continue
    d = f.to_dict()
    e = min(ex[-1] for ex in d); es.append(e)
    d = {ex[:-1] + (ex[-1] - e,): c for ex, c in d.items()}
    wd = {ex: sum(ex[i] * KW[unk[i]] for i in range(len(unk))) + ex[-1] for ex in d}
    top = max(wd.values())
    polys.append({tuple(ex[i] * KW[unk[i]] for i in range(len(unk))) + (ex[-1], top - wd[ex]): int(c) for ex, c in d.items()})
print('line %s, p %d: %d polys; divided by x^e, e = %s (sum %d)' % (a.L, P, len(polys), es, sum(es)))
out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
tag = 'ref_strict_%s_p%d' % (a.L.replace(':', '.').replace('-', 'm'), P)
info = msolve.write_input(str(out / (tag + '.ms')), polys, P, variables=unk + ['x', 'k'], keep_unused=True)
run = msolve.run_msolve(info.path, timeout=1800, mode='g2', threads=a.threads, elim=len(unk), elim_drl=0, linalg=2, max_rss_gb=a.maxgb)
print(run.summary(), flush=True)
ans = run.answer
if not ans.ok: print('NO ANSWER: %s' % ans.reason); sys.exit(3)
if ans.is_unit: print('unit ideal'); sys.exit(0)
E = list(ans.elimination_ideal())
print('RESULT %s: elimination ideal has %d basis elements%s' % (tag, len(E), (': ' + '; '.join(s[:80] for s in E[:12])) if E else ' (zero ideal)'))
print('[%.0f s] done' % (time.time() - t0))
