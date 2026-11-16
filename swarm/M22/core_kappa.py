"""M22: parametric base case with the Killing-potential coordinates SPECIALISED.
Build the parametric line model (free low parameters protected), substitute random field elements for the kernel
coordinates k3v0, k4v0, ..., k(L-2)v0 (the coordinates that are free on the Killing family), pseudo-eliminate with
parameter-only pivots, and run msolve on  core + <T*(alpha_y + c alpha_z) - 1> + guards.
Unit ideal: for ALL values of the free parameters (algebraic closure of F_p; guards non-zero) and the chosen values
of the Killing-potential coordinates, alpha = 0.  This detects exceptional parameter loci that do not depend on the
Killing-potential coordinates; the fixed-slice runs (those coordinates free) cover the complementary direction.
Usage: swarm/sw run M22 swarm/M22/core_kappa.py --stage 9 --pars 1,1,1,1,-1 --free h --prime 32003 --seed 1
"""
import argparse, json, sys, time, random
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from line_param import build, answer
from core_param import pseudo_eliminate
from line_model import u2_coords, poly_str, write_ms, run_msolve

ap = argparse.ArgumentParser()
ap.add_argument('--stage', type=int, default=9)
ap.add_argument('--pars', default='1,1,1,1,-1')
ap.add_argument('--free', default='h')
ap.add_argument('--prime', type=int, default=32003)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--seconds', type=int, default=300)
ap.add_argument('--tag', default='ck')
ap.add_argument('--freekappa', default='', help='Killing-potential coordinates left free, e.g. k3v0,k4v0')
args = ap.parse_args()
pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]; prime = args.prime
ts = time.time()
M = build(args.stage, pars, free, prime, (), False, False, verbose=False)
C = M.ctx; names = list(M.names)
u2 = u2_coords(M)
rng = random.Random(args.seed)
fk = [v for v in args.freekappa.split(',') if v]
kap = [j for j, n in enumerate(names) if n.startswith('k') and n.endswith('v0') and n not in fk]
vals = {j: rng.randrange(1, prime) for j in kap}
sub = list(C.gens())
for j, v in vals.items():
    sub[j] = C.constant(v)
eqs = [e.compose(*sub) for e in M.eqs if e]; eqs = [e for e in eqs if e]
cc = rng.randrange(2, prime)
target = (u2['ux_110'] + cc * u2['ux_101']).compose(*sub)
par_idx = [names.index(n) for n in M.free_parameters] + [j for ab in M.pairs for j in ab] + [names.index(n) for n in fk]
keep = {j for j, d in enumerate(target.degrees()) if d > 0}
print('BUILT', len(eqs), 'equations', round(time.time() - ts, 1), 's; kappa values', {names[j]: v for j, v in vals.items()},
      '; target', str(target)[:100], flush=True)
eqs, pivots = pseudo_eliminate(eqs, None, C, names, par_idx, keep, verbose=False)
facs = {}
for v, P in pivots:
    for g, k in P.factor()[1]:
        facs[str(g)] = g
active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
print('CORE', len(eqs), 'equations, active', [names[j] for j in active], 'terms', sum(len(e) for e in eqs),
      'degrees up to', max(int(e.total_degree()) for e in eqs), 'pivot factors', sorted(facs), flush=True)
p1 = str(prime - 1)
es = [poly_str(e, names) for e in eqs] + [poly_str(C.gen(a) * C.gen(b) - 1, names) for a, b in M.pairs]
es.append(poly_str(target, names, prefix='T') + '+' + p1)
vs = ['T']
for i, (sn, g) in enumerate(sorted(facs.items())):
    es.append(poly_str(g, names, prefix=f'G{i}') + '+' + p1); vs.append(f'G{i}')
used = set(active) | set(par_idx) | keep
vs += [names[j] for j in sorted(used)][::-1]
src = f'swarm/M22/runs/{args.tag}_{"".join(free)}_{"".join(fk)}_{prime}_{args.seed}.ms'
write_ms(src, vs, prime, es)
rc, sec, txt = run_msolve(src, src + '.out', args.seconds)
a = answer(txt)
res = dict(stage=args.stage, pars=pars, free=free, freekappa=fk, prime=prime, seed=args.seed, rc=rc, seconds=round(sec, 1),
           unit=(a in ('[1]:', '[1]')), leading=a[:400], variables=vs, pivot_factors=sorted(facs))
print('TEST', json.dumps(res)[:900], flush=True)
Path(src).unlink(missing_ok=True); Path(src + '.out').unlink(missing_ok=True)
with open('swarm/M22/runs/core_kappa.jsonl', 'a') as fh:
    fh.write(json.dumps(res) + '\n')
