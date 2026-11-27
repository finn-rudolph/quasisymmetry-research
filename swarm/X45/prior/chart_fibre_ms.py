# Last updated 2026-11-26 22:27 by X45
"""
X45 prior-art check, test B by msolve (the same quantities as chart_fibre.py; that script's Singular `sat` did
not finish in 25 min).  sat(C, g) is computed as the elimination ideal (C + (z g - 1)) cap F_P[g, x] with msolve master
`-e 1` (z the first variable), then Singular gives vdim of (sat + (g)) and its intersections with kappa_6 = 0 and
P5 = 0.  MODE=core: the five core unknowns; MODE=lo: plus e5_1 with its relation (all 14 low coordinates).
usage: swarm/sw run X45 swarm/X45/prior/chart_fibre_ms.py H S P MODE TIMEOUT
Last updated 2026-11-26 22:21 by the prior-art checker of X45 (Claude Opus 5.5)
"""
import os, sys, pickle, time
from flint import nmod_mpoly_ctx, Ordering

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from qslib import singular as S_
from qslib import msolve as M_

H = int(sys.argv[1]) if len(sys.argv) > 1 else 3
Sv = int(sys.argv[2]) if len(sys.argv) > 2 else 7
P = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
MODE = sys.argv[4] if len(sys.argv) > 4 else 'core'
TMO = int(sys.argv[5]) if len(sys.argv) > 5 else 1200
G1 = 12345
t0 = time.time()
E = pickle.load(open(os.environ.get('X45_EC9', os.path.join(ROOT, 'swarm/M79/scratch/tmp/evencore_q.pkl')), 'rb'))
names = E['names']
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
assert E['core_vars'] == CORE
RV = ['zz', 'g', 'e31', 'e32', 'e33', 'e42', 'e44', 'e51']
ctx = nmod_mpoly_ctx.get(tuple(RV), P, Ordering.degrevlex)
gen = dict(zip(RV, ctx.gens()))
ih, ig, is_ = names.index('ph'), names.index('pg'), names.index('ps')
val = {n: gen[n.replace('_', '')] for n in CORE}
val['pg'] = gen['g']
one = ctx.from_dict({(0,) * len(RV): 1})


def ev(d):
    """a {exponents over names: integer} polynomial at (h, s) = (H, Sv), the other variables by val"""
    acc = ctx.from_dict({})
    cache = {}
    for m, c in d.items():
        cc = int(c) % P * pow(H, m[ih], P) * pow(Sv, m[is_], P) % P
        if not cc:
            continue
        t = one * cc
        for i, e in enumerate(m):
            if e and i not in (ih, is_):
                key = (i, e)
                if key not in cache:
                    cache[key] = val[names[i]] ** e
                t = t * cache[key]
        acc = acc + t
    return acc


def unit_of(cf):
    (m, c), = cf.items()
    assert m[ig] == 0, 'not a unit pivot at fixed (h, s)'
    u = int(c) % P * pow(H, m[ih], P) * pow(Sv, m[is_], P) % P
    assert u, 'pivot vanishes at (H, S)'
    return pow(u, -1, P)


elim = {v: (num, cf) for v, num, cf in E['elim']}
for v in ('e3_0', 'e4_3', 'e4_0', 'e5_3', 'e4_1'):          # unit pivots at (H, S); dependencies come first
    num, cf = elim[v]
    val[v] = ev(num) * unit_of(cf)
core = [ev(f) for f in E['core']]
num51, cf51 = elim['e5_1']
(m51, c51), = cf51.items()
assert (m51[ih], m51[ig], m51[is_]) == (2, 1, 2)
rel51 = (int(c51) % P) * H * H % P * Sv * Sv % P * gen['g'] * gen['e51'] - ev(num51)
h_, s_ = H % P, Sv % P
L = 2 * val['e3_3'] + h_ * h_
kap = -120 * (3 * val['e3_0'] - val['e3_2'] + 2 * (h_ - s_) * val['e3_3'] + h_ * h_ * (h_ - s_))
P5 = (h_ - s_) * L * L + 2 * (3 * val['e3_0'] - val['e3_2']) * L - h_ * L - val['e4_0'] + val['e4_1']
print('(H, S) = (%d, %d) mod %d; core terms %s, rel51 %d terms, kappa_6 %d, P5 %d terms (%.1fs)'
      % (H, Sv, P, [len(f) for f in core], len(rel51), len(kap), len(P5), time.time() - t0), flush=True)


gens_ = list(core) + ([rel51] if MODE == 'lo' else []) + [gen['zz'] * gen['g'] - 1]
used = RV if MODE == 'lo' else RV[:-1]
os.makedirs(os.path.join(ROOT, 'swarm/X45/scratch'), exist_ok=True)
inp = os.path.join(ROOT, 'swarm/X45/scratch/sat_%s_h%d_s%d_%d.ms' % (MODE, H, Sv, P))
W = M_.write_input(inp, gens_, P, used)
if os.environ.get('X45_EXPORT'):
    import json
    base = os.environ['X45_EXPORT']
    M_.write_input(base + '.ms', gens_, P, used)
    with open(base + '.json', 'w') as meta:
        json.dump({'kap': S_.poly(kap, RV, P), 'pp5': S_.poly(P5, RV, P)}, meta)
    sys.exit(0)
r = M_.run_msolve(inp, timeout=TMO, mode='g2', threads=int(os.environ.get('X45_THREADS', '2')), elim=1, elim_drl=2,
                  max_rss_gb=float(os.environ.get('X45_RSS', '2.6')),
                  log_path=inp + '.log')
print('msolve -e 1: %s; %.1f s; sha256 %s' % (r.answer.status, r.seconds if hasattr(r, 'seconds') else -1,
      getattr(r, 'input_sha256', '?')[:16]), flush=True)
if r.answer.status != M_.BASIS:
    print('NO ANSWER:', r.answer.reason if hasattr(r.answer, 'reason') else '')
    sys.exit(3)
EI = r.answer.elimination_ideal()
print('elimination ideal: %d elements' % len(EI), flush=True)
V2 = used[1:]
sc = [S_.ring(P, V2),
      'ideal J = %s;' % ',\n'.join(S_.poly(f, V2) for f in EI),
      'poly kap = %s;' % S_.poly(kap, RV, P).replace('zz', 'zz'),
      'poly pp5 = %s;' % S_.poly(P5, RV, P),
      'option(redSB); LIB "primdec.lib";',
      'ideal J0 = std(J + ideal(g));',
      S_.emit('d_fib', 'vdim(J0)'), S_.emit('dim_fib', 'dim(J0)'),
      S_.emit('d_fib_red', 'vdim(std(radical(J0)))'),
      S_.emit('d_fib_kap', 'vdim(std(J0 + ideal(kap)))'),
      S_.emit('d_fib_p5', 'vdim(std(J0 + ideal(pp5)))'),
      S_.emit('d_gen', 'vdim(std(J + ideal(g - %d)))' % G1)]
R = S_.run('\n'.join(sc), timeout=900, max_rss_gb=float(os.environ.get('X45_RSS', '2.6')))
print('Singular ok: %s; %.1fs' % (R.ok, time.time() - t0))
for k in ('d_gen', 'd_fib', 'dim_fib', 'd_fib_red', 'd_fib_kap', 'd_fib_p5'):
    print('  %-10s %s' % (k, R.values.get(k)))
if not R.ok:
    sys.exit(3)
