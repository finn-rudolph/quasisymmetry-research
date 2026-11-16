"""M24: B(9) with one or two low parameters free (M22's line_param.build + pseudo_eliminate), msolve on cores 16-19,
output only under swarm/M24/runs.  Tests: T*alpha_y - 1 (ux_110), T*alpha_z - 1 (ux_101); with --g 2 the reduced
Groebner basis is kept (to read off the exceptional parameter values).
Usage: swarm/sw run M24 swarm/M24/bline_probe.py --pars 0,44909,1,1,-1 --free omega --prime 65521 --tag a0_hI
"""
import argparse, json, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, 'swarm/M22'); sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13')
from line_param import answer
from parametric_model import ParametricModel
from line_model import line_condition
from line_model import u2_coords, poly_str, write_ms
from core_param import pseudo_eliminate

ap = argparse.ArgumentParser()
ap.add_argument('--stage', type=int, default=9)
ap.add_argument('--pars', default='0,1,1,1,-1')
ap.add_argument('--free', default='omega')
ap.add_argument('--prime', type=int, default=65521)
ap.add_argument('--tag', default='bprobe')
ap.add_argument('--seconds', type=int, default=600)
ap.add_argument('--tests', default='ux_110,ux_101')
ap.add_argument('--g', type=int, default=1)
ap.add_argument('--nopseudo', action='store_true')
ap.add_argument('--noguards', action='store_true')
ap.add_argument('--relations', default='', help='affine relations, e.g. omega=5*h')
args = ap.parse_args()
pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]
ts = time.time()
relations = dict(item.split('=', 1) for item in args.relations.split(';') if item)
M = ParametricModel(args.stage, pars, free, args.prime, [], rank=False, relations=relations)
M.span = False
for lev in (1, 2):
    assert not any(M.residual(lev))
assert not line_condition(M, 2), 'zero strain required: t = -r'
for lev in range(3, args.stage + 1):
    last = (lev == args.stage and lev >= 4)
    M.step(lev, last)
    if not last:
        M.eqs.append(line_condition(M, lev))
        M.eliminate(lev)
C = M.ctx; names = list(M.names)
u2 = u2_coords(M)
par_idx = [names.index(n) for n in M.free_parameters] + [j for ab in M.pairs for j in ab]
keep_idx = {j for k in ('ux_110', 'ux_101') for j, d in enumerate(u2[k].degrees()) if d > 0}
eqs = [e for e in M.eqs if e]
print('BUILT', len(eqs), 'equations', round(time.time() - ts, 1), 's; alpha_y ~', u2['ux_110'], '; alpha_z ~', u2['ux_101'], flush=True)
pivots = []
if not args.nopseudo:
    eqs, pivots = pseudo_eliminate(eqs, None, C, names, par_idx, keep_idx, verbose=False)
facs = {}
for v, P in pivots:
    for g, k in P.factor()[1]:
        facs[str(g)] = g
active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
print('CORE', len(eqs), 'equations; active', [names[j] for j in active], '; terms', sum(len(e) for e in eqs),
      '; pivot factors', sorted(facs), flush=True)
base = [poly_str(e, names) for e in eqs] + [poly_str(C.gen(a) * C.gen(b) - 1, names) for a, b in M.pairs]
guards = [] if args.noguards else [(f'G{i}', poly_str(g, names, prefix=f'G{i}') + '+' + str(args.prime - 1))
                                    for i, (s, g) in enumerate(sorted(facs.items()))]
Path('swarm/M24/runs').mkdir(exist_ok=True)
for k in [t for t in args.tests.split(',') if t]:
    g = u2[k]
    es = list(base) + [poly_str(g, names, prefix='T') + '+' + str(args.prime - 1)] + [q for _, q in guards]
    used = set(active) | set(par_idx) | {j for j, d in enumerate(g.degrees()) if d > 0}
    vs = ['T'] + [n for n, _ in guards] + [names[j] for j in sorted(used)][::-1]
    src = f'swarm/M24/runs/{args.tag}_{k}.ms'; out = f'swarm/M24/runs/{args.tag}_{k}.ans'
    write_ms(src, vs, args.prime, es)
    t0 = time.time()
    r = subprocess.run(['taskset', '-c', '16-19', 'timeout', str(args.seconds), 'msolve', '-f', src, '-o', out,
                        '-t', '4', '-g', str(args.g)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    txt = Path(out).read_text() if Path(out).exists() else ''
    a = answer(txt)
    print('TEST', k, 'rc', r.returncode, 'sec', round(time.time() - t0, 1), 'vars', vs, 'unit', a in ('[1]:', '[1]'),
          'answer', a[:1500], flush=True)
    Path(src).unlink(missing_ok=True)
