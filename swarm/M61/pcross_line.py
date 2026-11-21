"""M61: the first target of (ii-a) at stage 10 on a coordinate line through M35's pcross (qslib.engines.axis), an
exporter and linear elimination independent of M31's qexp and of M52's core (knowledge K57), with an optional Kummer
substitution (weighted F4, K70). No split on L: the target is nr2 (pcross's stage-10 line system, as
swarm/M52/engine_line.py builds it, without its L row).
System: pcross's stage-10 conditions with (h0, g0) = (sym, G) or (H, sym), mode iia (s0 = 0), parameter pivots allowed
(their factors are recorded as guards); inverse zt * nr2 * h0 * g0 * (8h0 + g0) * (pcross guards) - 1 (constant factors
drop out). A [1] says: on the line, no stage-10 jet with s0 = 0 and nr2 != 0 off the guards (mod p).
Last updated 2026-11-21 10:12 by M61 (Claude Opus 5.5)
usage: swarm/sw run M61 swarm/M61/pcross_line.py --g0 6 [--p 65521] [--kummer a2=2,...] [--wsearch 3] [--out NAME]
  --wsearch B : print the best weight vectors in 1..B for the unknowns (every unknown in some weighted top form; the
                logic of swarm/M61/prior/w61.py), parameters and zt weight 1; nothing is written
Writes <M61_SCR or the lane's scratch dir>/<NAME>.ms (qslib.msolve.write_input) and prints one JSON line PCROSS."""
import argparse, itertools, json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from qslib import msolve
from qslib.engines import axis

ap = argparse.ArgumentParser()
ap.add_argument('--g0', default='')
ap.add_argument('--h0', default='')
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--kummer', default='')
ap.add_argument('--wsearch', type=int, default=0)
ap.add_argument('--out', default='')
A = ap.parse_args()
assert bool(A.g0) != bool(A.h0), 'fix exactly one of --g0, --h0'
p = A.p
t0 = time.time()
par = dict(h0='sym', g0=A.g0) if A.g0 else dict(h0=A.h0, g0='sym')
S = axis.axis_system(L=A.L, par=par, p=p, vac=True, mode='iia', parameter_pivots=True)
names = list(S.names)
ctx = S.polys[0].context()
gen = dict(zip(names, ctx.gens()))
h0 = gen['h0'] if A.g0 else int(A.h0) % p
g0 = int(A.g0) % p if A.g0 else gen['g0']
guard = gen['nr2'] * h0 * g0 * (8 * h0 + g0)
for g in S.guards:
    guard = guard * g
polys = list(S.polys)
used = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in polys + [guard])]
param = 'h0' if A.g0 else 'g0'
unk = [n for n in used if n != param]
res = dict(par=par, p=p, L=A.L, n_raw=S.n_raw, n=len(polys), used=used, guards=[str(g) for g in S.guards],
           gen_seconds=round(time.time() - t0, 1), max_terms=max(len(f) for f in polys),
           degrees=sorted(int(f.total_degree()) for f in polys))
if A.wsearch:
    import numpy as np
    xi = [names.index(n) for n in unk]
    pi = [names.index(param)]
    E = [np.array([[m[i] for i in xi + pi] for m in f.monoms()], dtype=np.int64) for f in polys]
    W = np.array([list(a) + [1] for a in itertools.product(range(1, A.wsearch + 1), repeat=len(xi))])
    maxd = np.zeros(len(W), int); sumd = np.zeros(len(W), int); cover = np.zeros((len(W), len(xi)), bool)
    for M in E:
        Mx = (M[:, :len(xi)] > 0).astype(np.int32)
        wd = W @ M.T
        top = wd.max(axis=1)
        maxd = np.maximum(maxd, top); sumd += top
        cover |= ((wd == top[:, None]).astype(np.int32) @ Mx) > 0
    ok = np.where(cover.all(axis=1))[0]
    print('%d of %d weight vectors cover every unknown %s' % (len(ok), len(W), unk))
    for k in sorted(ok, key=lambda k: (maxd[k], sumd[k]))[:10]:
        print('w=%s maxdeg %d sumdeg %d' % (','.join('%s=%d' % (unk[j], W[k][j]) for j in range(len(xi))), maxd[k], sumd[k]))
    k1 = int(np.where((W == 1).all(axis=1))[0][0])
    print('standard: maxdeg %d sumdeg %d cover %s' % (maxd[k1], sumd[k1], dict(zip(unk, cover[k1].tolist()))))
    print('PCROSS', json.dumps(res), flush=True)
    sys.exit(0)
if A.kummer:
    img = list(ctx.gens())
    for item in A.kummer.split(','):
        v, k = item.split('=')
        img[names.index(v)] = gen[v] ** int(k)
    polys = [f.compose(*img) for f in polys]
    guard = guard.compose(*img)
    res.update(kummer=A.kummer)
scr = os.environ.get('M61_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m61L')
os.makedirs(scr, exist_ok=True)
tag = A.out or 'pcross_%s_L%d_p%d%s' % ('g%s' % A.g0 if A.g0 else 'h%s' % A.h0, A.L, p, '_k' + A.kummer.replace('=', '').replace(',', '') if A.kummer else '')
path = os.path.join(scr, tag + '.ms')
info = msolve.write_input(path, polys, p, used, target=guard, aux_last=True)
res.update(path=path, variables=info.variables, bytes=info.nbytes, sha256=info.sha256, guard=str(guard)[:200],
           degrees_written=sorted(int(f.total_degree()) for f in polys))
print('PCROSS', json.dumps(res), flush=True)
