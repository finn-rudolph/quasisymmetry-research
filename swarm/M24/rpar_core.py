"""M24: R*(9) parametric core over Q: build (rpar_build.build), pseudo-eliminate kernel variables that occur linearly
with parameter-only coefficients (M22's pseudo_eliminate; pivots recorded), print the core."""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, 'swarm/M24'); sys.path.insert(0, 'swarm/M22')
from rpar_build import build
from core_param import pseudo_eliminate

ap = argparse.ArgumentParser()
ap.add_argument('--stage', type=int, default=9)
ap.add_argument('--pars', default='1,1,1,1,1')
ap.add_argument('--free', default='h,s,omega')
ap.add_argument('--prime', type=int, default=0)
ap.add_argument('--tag', default='core')
ap.add_argument('--keep', default='')
ap.add_argument('--relations', default='')
args = ap.parse_args()
pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]
relations = dict(item.split('=', 1) for item in args.relations.split(';') if item)
ts = time.time()
M = build(args.stage, pars, free, args.prime, relations, verbose=False)
C = M.ctx; names = list(M.names)
eqs = [e for e in M.eqs if e]
par_idx = [names.index(n) for n in M.free_parameters] + [j for ab in M.pairs for j in ab]
keep_idx = {names.index(n) for n in args.keep.split(',') if n}
print('BUILT', len(eqs), 'equations,', sum(len(e) for e in eqs), 'terms,', round(time.time() - ts, 1), 's')
print('chi_xxy =', M.chi_xxy); print('chi_xxz =', M.chi_xxz)
eqs, pivots = pseudo_eliminate(eqs, None, C, names, par_idx, keep_idx, verbose=True)
active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
print('CORE: equations', len(eqs), 'active', [names[j] for j in active], 'terms', sum(len(e) for e in eqs),
      'degrees', sorted(int(e.total_degree()) for e in eqs))
facs = {}
for v, P in pivots:
    print('PIVOT', v, ':', P.factor())
    for g, k in P.factor()[1]:
        facs[str(g)] = g
print('pivot factors:', sorted(facs))
out = dict(names=names, free_parameters=M.free_parameters, physical_low_map=M.physical_low_map,
           pivots=[(v, str(P)) for v, P in pivots], pivot_factors=sorted(facs),
           active=[names[j] for j in active], equations=[str(e) for e in eqs],
           chi_xxy=str(M.chi_xxy), chi_xxz=str(M.chi_xxz))
Path(f'swarm/M24/runs/{args.tag}_p{args.prime}_L{args.stage}.json').write_text(json.dumps(out))
