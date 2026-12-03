"""M138: the AFFINE elimination ideal (kappa = 1, no homogenisation) of a core60 pickle on an affine line
params = P0 + m V, by msolve -e (#unknowns) -g 2 -l 2 --elim-drl 0.  Kummer substitution of the unknowns (v -> v^w,
flat: same elimination ideal) is optional (--w; default none).  Reads I cap K[m] and factors its generator.
usage: affline.py CORE.pkl OUTDIR P0 V [--w ...] [--threads 4] [--timeout 600] [--maxgb 1.8]
  P0, V: colon lists over the core's params (e.g. 1:2:3 4:-1:5 for (t,u,v) = (1+4m, 2-m, 3+5m))"""
import sys, os, pickle, argparse, time, json
from pathlib import Path
from flint import nmod_mpoly_ctx, nmod_poly
from qslib import msolve
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('outdir'); ap.add_argument('P0'); ap.add_argument('V')
ap.add_argument('--w', default=None); ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--timeout', type=float, default=600); ap.add_argument('--maxgb', type=float, default=1.8)
ap.add_argument('--elim-drl', type=int, default=0)
a = ap.parse_args()
C = pickle.load(open(a.core, 'rb')); P = C['p']; names = list(C['names']); params = list(C['params'])
unk = [x for x in names if x not in params]
P0 = [int(x) for x in a.P0.split(':')]; V = [int(x) for x in a.V.split(':')]
assert len(P0) == len(params) == len(V)
W = dict((kv.split('=')[0], int(kv.split('=')[1])) for kv in a.w.split(',')) if a.w else {}
R1 = nmod_mpoly_ctx.get(names, P, 'degrevlex'); new = unk + ['m']; R2 = nmod_mpoly_ctx.get(new, P, 'degrevlex')
g = dict(zip(new, R2.gens()))
img = [g[x] ** W.get(x, 1) if x in unk else P0[params.index(x)] + V[params.index(x)] * g['m'] for x in names]
polys = []
for d in C['polys']:
    f = R1.from_dict({tuple(e): c % P for e, c in d.items()}).compose(*img, ctx=R2)
    if f != 0:
        polys.append({tuple(e): int(c) for e, c in f.to_dict().items()})
out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
tag = '%s_aff_%s_%s%s' % (Path(a.core).stem, a.P0.replace(':', '.').replace('-', 'm'), a.V.replace(':', '.').replace('-', 'm'), '_w' if W else '')
info = msolve.write_input(str(out / (tag + '.ms')), polys, P, variables=new, keep_unused=True)
print('input %s: %d polys in %s, sha256 %s' % (tag, info.n_polys, new, info.sha256), flush=True)
run = msolve.run_msolve(info.path, timeout=a.timeout, mode='g2', threads=a.threads, elim=len(unk), elim_drl=a.elim_drl,
                        linalg=2, max_rss_gb=a.maxgb)
print(run.summary(), flush=True)
ans = run.answer
if not ans.ok:
    print('NO ANSWER: %s' % ans.reason); sys.exit(3)
if ans.is_unit:
    print('RESULT unit ideal: the line misses the image'); sys.exit(0)
E = ans.elimination_ideal()
print('RESULT elimination ideal: %d elements' % len(E))
for s in E:
    # univariate in m: parse coefficients
    s2 = s.replace(' ', '')
    import re
    coef = {}
    for t in re.findall(r'[+-]?[^+-]+', s2):
        sg = -1 if t.startswith('-') else 1; t = t.lstrip('+-')
        c, e = 1, 0
        for p_ in t.split('*'):
            if re.fullmatch(r'\d+', p_): c *= int(p_)
            else:
                v, _, ex = p_.partition('^'); e += int(ex) if ex else 1
        coef[e] = (coef.get(e, 0) + sg * c) % P
    f = nmod_poly([coef.get(i, 0) for i in range(max(coef) + 1)], P)
    fac = f.factor()
    print('  degree %d; factors: %s' % (f.degree(), [(str(q), e) for q, e in fac[1]]))
    # where the params vanish along the line
    for i, x in enumerate(params):
        if V[i] % P:
            r = (-P0[i] * pow(V[i], -1, P)) % P
            print('    %s = 0 at m = %d: multiplicity %d' % (x, r, sum(e for q, e in fac[1] if q.degree() == 1 and (-int(q.coeffs()[0]) * pow(int(q.coeffs()[1]), -1, P)) % P == r)))
json.dump({'tag': tag, 'sha256': info.sha256, 'summary': run.summary(), 'basis': list(E)}, open(out / (tag + '.json'), 'w'))
