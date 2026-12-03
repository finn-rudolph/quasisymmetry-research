"""M136: msolve inputs of the level-5 system in the chart of the sign group (gam, bet) -> (-gam, -bet).

Every polynomial of the system (N_2k, W_n, KC_i; from build_l5.py --dump) has monomials gam^a bet^b of one parity of
a + b (structure.py: the only common sign symmetry). On bet != 0 (guarded) put v = gam/bet, B = bet^2:
gam^a bet^b = v^a bet^(a+b) = v^a B^((a+b)/2) (a + b even), or bet * v^a B^((a+b-1)/2) (odd: the factor bet is
a unit and is dropped). (v, B) with B != 0 is the quotient of {bet != 0} by the sign: nothing is lost or added.
Guard gam bet != 0 <-> v B != 0. Target: sum c_i KC_i' with the KC_i in the same chart.

Usage: quot.py PICKLE OUTDIR [--Kxi 6] [--nmax 7] [--kinds rab,ctl,kill] [--run SEC] [--threads 4] [--linalg 44]
"""
import argparse, pickle, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('pickle'); ap.add_argument('out')
ap.add_argument('--Kxi', type=int, default=6); ap.add_argument('--nmax', type=int, default=7)
ap.add_argument('--kinds', default='rab,ctl,kill'); ap.add_argument('--run', type=int, default=0)
ap.add_argument('--threads', type=int, default=4); ap.add_argument('--linalg', type=int, default=None)
ap.add_argument('--gw', type=int, default=4); ap.add_argument('--maxgb', type=float, default=2.6)
ap.add_argument('--order', default=None, help='comma list of variable names in msolve order')
args = ap.parse_args()
dd = pickle.load(open(args.pickle, 'rb'))
p = dd['p']; names = list(dd['names']); assert names[:2] == ['gam', 'bet']
qn = ['v', 'B'] + names[2:]


def q(f):
    par = {(e[0] + e[1]) % 2 for e in f}
    assert len(par) == 1, 'mixed parity'
    s = par.pop()
    out = {}
    for e, c in f.items():
        a, b = e[0], e[1]
        k = (a + b - s) // 2
        ne = (a, k) + tuple(e[2:])
        out[ne] = (out.get(ne, 0) + c) % p
    out = {e: c for e, c in out.items() if c}
    # strip monomial content in v, B (units on the guard)
    m0 = [min(e[j] for e in out) for j in range(2)]
    if any(m0):
        out = {(e[0] - m0[0], e[1] - m0[1]) + e[2:]: c for e, c in out.items()}
    return out


def tdeg(f):
    return max(sum(e) for e in f)


eqs = [q(dd['N'][k]) for k in range(2, args.Kxi + 1, 2)] + [q(dd['W'][k]) for k in range(2, args.nmax + 1)]
KC = [q(f) for f in dd['KC']]
for i, f in enumerate(eqs):
    print('eq %d: %d terms, total degree %d' % (i, len(f), tdeg(f)), flush=True)
T = {}
for c, f in zip(dd['ci'], KC):
    for e, x in f.items():
        T[e] = (T.get(e, 0) + c * x) % p
T = {e: x for e, x in T.items() if x}
order = args.order.split(',') if args.order else qn
perm = [qn.index(v) for v in order]


def reorder(f):
    return {tuple(e[j] for j in perm): c for e, c in f.items()}


out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
tag = Path(args.pickle).stem + '_quot_X%d_W%d_g%d' % (args.Kxi, args.nmax, args.gw) + ('_o' + ''.join(v[0] for v in order) if args.order else '')
guard = {tuple(1 if v in ('v', 'B') else 0 for v in order): 1}
files = []
for kind in args.kinds.split(','):
    pl = {'main': eqs, 'rab': eqs, 'ctl': eqs + KC, 'kill': KC}[kind]
    path = out / ('%s_%s.ms' % (tag, kind))
    w = msolve.write_input(str(path), [reorder(f) for f in pl], p, order, guards=[guard],
                           target=reorder(T) if kind == 'rab' else None, guard_weight=args.gw,
                           target_weight=args.gw, keep_unused=True, aux_last=True)
    print('%s: %d polys, sha256 %s, lint %s' % (path.name, w.n_polys, w.sha256[:16],
                                                msolve.lint_file(str(path)).summary()), flush=True)
    files.append(path)
if args.run:
    for path in files:
        try:
            r = msolve.run_msolve(str(path), timeout=args.run, mode='g1', threads=args.threads, linalg=args.linalg,
                                  max_rss_gb=args.maxgb)
            print('RUN %s: %s' % (path.name, r.summary()), flush=True)
        except Exception as e:  # noqa: BLE001
            print('RUN %s: no answer (%s: %s)' % (path.name, type(e).__name__, e), flush=True)
