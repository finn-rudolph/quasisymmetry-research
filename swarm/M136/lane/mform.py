"""M136: the level-5 system with the cubic m kept as unknowns (no determinants, no pivots, no strata).

Unknowns: those of the dump (gam, bet, rho and the constants or the plane parameters) and mFFF, mFGG. Equations:
N_2..N_Kxi (X^j Xi_4 at Fix) and the rows r_n(m) = R_FFF,n mFFF + R_FGG,n mFGG + R_0,n = 0, n = 0..nmax (L5_W12 at
Fix and its derivatives along the orbit; build_l5.py --dump; common monomial content in gam, bet removed). Their
common zeros with gam bet != 0 are exactly the points of V5 (truncated at nmax), with an m for which the rows hold:
this is the linear system in m along the orbit, which needs no guard (BRIEF, Known 1). Guard gam bet; target sum
c_i KC_i (the same c_i as build_l5.py). At Killing points m is not unique (the coefficient rank is 1), so the Killing
component has dimension one more than in the determinant form.

Usage: mform.py PICKLE OUTDIR [--Kxi 6] [--nmax 7] [--gw 4] [--kinds rab,main] [--run SEC --threads 4 --linalg 44]
       [--mfirst] (m variables first in the msolve order)
"""
import argparse, pickle, sys
from pathlib import Path
from flint import nmod_mpoly_ctx
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('pickle'); ap.add_argument('out')
ap.add_argument('--Kxi', type=int, default=6); ap.add_argument('--nmax', type=int, default=7)
ap.add_argument('--gw', type=int, default=4); ap.add_argument('--kinds', default='rab')
ap.add_argument('--run', type=int, default=0); ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--linalg', type=int, default=None); ap.add_argument('--maxgb', type=float, default=2.6)
ap.add_argument('--mfirst', action='store_true'); ap.add_argument('--tag', default='')
args = ap.parse_args()
dd = pickle.load(open(args.pickle, 'rb'))
names = tuple(dd['names']); p = dd['p']
nn = names + ('mFFF', 'mFGG')
ctx = nmod_mpoly_ctx.get(nn, modulus=p)
G = ctx.gens()
nv0 = len(names)


def lift(dct):
    return ctx.from_dict({tuple(e) + (0, 0): c for e, c in dct.items()})


def strip(f):
    d = f.to_dict()
    m0 = [min(e[i] for e in d) for i in range(2)]
    return ctx.from_dict({(e[0] - m0[0], e[1] - m0[1]) + e[2:]: c for e, c in d.items()})


eqs, labels = [], []
for k in range(2, args.Kxi + 1, 2):
    eqs.append(strip(lift(dd['N'][k]))); labels.append('N%d' % k)
for n in range(args.nmax + 1):
    a, b, c = (lift(x) for x in dd['rows'][n])
    eqs.append(strip(a * G[nv0] + b * G[nv0 + 1] + c)); labels.append('r%d' % n)
for lb, f in zip(labels, eqs):
    print('  %s: %d terms, total degree %d' % (lb, len(f), f.total_degree()), flush=True)
KC = [lift(f) for f in dd['KC']]
T = sum((f * (c % p) for f, c in zip(KC, dd['ci'])), ctx.constant(0))
order = (('mFFF', 'mFGG') + names) if args.mfirst else nn
perm = [nn.index(v) for v in order]


def proj(f):
    return {tuple(e[i] for i in perm): c for e, c in f.to_dict().items()}


guard = {tuple(1 if v in ('gam', 'bet') else 0 for v in order): 1}
out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
tag = Path(args.pickle).stem + '_mform_X%d_R%d_g%d%s%s' % (args.Kxi, args.nmax, args.gw, '_mfirst' if args.mfirst else '', args.tag)
files = []
for kind in args.kinds.split(','):
    pl = {'rab': eqs, 'main': eqs, 'ctl': eqs + KC, 'kill': KC}[kind]
    path = out / ('%s_%s.ms' % (tag, kind))
    w = msolve.write_input(str(path), [proj(f) for f in pl], p, order, guards=[guard],
                           target=proj(T) if kind == 'rab' else None, guard_weight=args.gw, target_weight=args.gw,
                           keep_unused=True, aux_last=True)
    print('%s: %d polys, sha256 %s, lint %s' % (path.name, w.n_polys, w.sha256[:16], msolve.lint_file(str(path)).summary()),
          flush=True)
    files.append(path)
if args.run:
    for path in files:
        try:
            r = msolve.run_msolve(str(path), timeout=args.run, mode='g1', threads=args.threads, linalg=args.linalg,
                                  max_rss_gb=args.maxgb)
            print('RUN %s: %s' % (path.name, r.summary()), flush=True)
        except Exception as e:  # noqa: BLE001
            print('RUN %s: no answer (%s: %s)' % (path.name, type(e).__name__, e), flush=True)
