"""X45 prior-art check, test B (X44's suggested probe, adapted): the special fibre at g = 0 of the stage-9 cover at
one (h, s), mod P, with g symbolic, in the coordinates that I83's chart keeps.

Input: M70's even core EC9 over Z with (h, g, s) symbolic (176699ef; swarm/M70/evencore_q.py, the pickle that M79 and
M94 used: swarm/M79/scratch/tmp/evencore_q.pkl): five equations in the low coordinates (e3_1, e3_2, e3_3, e4_2, e4_4)
and a triangular substitution for the other 23 coordinates, each x = num / (integer h^a g^b s^c).  Off h g s = 0 the
core's zeros are the invariant stage-9 jets of M40's model (free coordinates 0), one for one.  At a fixed (h, s) with
h s != 0 every low coordinate except e5_1 is a polynomial in the five core unknowns (unit pivots); e5_1 has the pivot
-768 h^2 g s^2; e6_2 and e7_1 (pivots g^2, g^3) are the chain's coordinates.

Computed, at (h, s) = (H, S) mod P, g a variable (Singular, exact over F_P):
  d_gen  : the degree of the cover at a random g = g1 (number of stage-9 jets over (H, g1, S));
  d_core : vdim of sat(core, g) + (g): the branches (with multiplicity) along which the five core unknowns, hence
           every low coordinate except e5_1, stay bounded as g -> 0 (I83's chart with E5 = g e5_1 bounded);
  d_lo   : the same with the relation -768 H^2 S^2 g e5_1 = num(e5_1) added: the branches along which ALL 14 low
           coordinates (levels 3-5) stay bounded = the equal-characteristic image of X45's bounded stratum at (H, S);
  on the fibre of d_lo: vdim with kappa_6 = 0 added and with P5 = 0 added (13108f34's P5), to see whether the
  bounded limits avoid the exceptional sets {kappa_6 = 0}, {P5 = 0} at a generic (h, s).
d_gen - d_core: branches whose core unknowns escape (x-infinity x g-edge corner); d_core - d_lo: branches with e5_1
unbounded only (class 3 type, e5_1 ~ 1/g).

usage: swarm/sw run X45 swarm/X45/prior/chart_fibre.py [H S [P [TIMEOUT]]]   (H, S integers mod P)
Last updated 2026-11-26 22:21 by the prior-art checker of X45 (Claude Opus 5.5)
"""
import os, sys, pickle, time
from flint import nmod_mpoly_ctx, Ordering

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from qslib import singular as S_

H = int(sys.argv[1]) if len(sys.argv) > 1 else 3
Sv = int(sys.argv[2]) if len(sys.argv) > 2 else 7
P = int(sys.argv[3]) if len(sys.argv) > 3 else 65521
TMO = int(sys.argv[4]) if len(sys.argv) > 4 else 1500
G1 = 12345
t0 = time.time()
E = pickle.load(open(os.path.join(ROOT, 'swarm/M79/scratch/tmp/evencore_q.pkl'), 'rb'))
names = E['names']
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
assert E['core_vars'] == CORE
RV = ['e31', 'e32', 'e33', 'e42', 'e44', 'e51', 'g']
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

sc = [S_.ring(P, RV),
      S_.ideal(core, RV, P, name='C'),
      'poly rel = %s;' % S_.poly(rel51, RV, P),
      'poly kap = %s;' % S_.poly(kap, RV, P),
      'poly pp5 = %s;' % S_.poly(P5, RV, P),
      'option(redSB); int t0 = timer; LIB "primdec.lib";',
      'ideal Cg = std(C + ideal(g - %d) + ideal(e51));' % G1,
      S_.emit('d_gen', 'vdim(Cg)'), S_.emit('dim_gen', 'dim(Cg)'),
      'LIB "elim.lib";',
      'def SC = sat(C, g); ideal Jc; if (typeof(SC) == "list") { Jc = SC[1]; } else { Jc = SC; }',
      'ideal Jc0 = std(Jc + ideal(g) + ideal(e51));',
      S_.emit('d_core', 'vdim(Jc0)'), S_.emit('dim_core', 'dim(Jc0)'),
      S_.emit('d_core_kap', 'vdim(std(Jc0 + ideal(kap)))'),
      ] + ([] if os.environ.get('X45_MODE') == 'core' else [
      'ideal I = C + ideal(rel);',
      'def SI = sat(I, g); ideal J; if (typeof(SI) == "list") { J = SI[1]; } else { J = SI; }',
      'ideal J0 = std(J + ideal(g));',
      S_.emit('d_lo', 'vdim(J0)'), S_.emit('dim_lo', 'dim(J0)'),
      'ideal J0r = std(radical(J0));',
      S_.emit('d_lo_red', 'vdim(J0r)'),
      S_.emit('d_lo_kap', 'vdim(std(J0 + ideal(kap)))'),
      S_.emit('d_lo_p5', 'vdim(std(J0 + ideal(pp5)))'),
      ])
R = S_.run('\n'.join(sc), timeout=TMO, max_rss_gb=float(os.environ.get('X45_RSS', '5')),
          log_path=os.environ.get('X45_LOG'))
print('Singular ok: %s; %.1fs' % (R.ok, time.time() - t0))
for k in ('d_gen', 'dim_gen', 'd_core', 'dim_core', 'd_lo', 'dim_lo', 'd_lo_red', 'd_lo_kap', 'd_lo_p5', 'd_core_kap'):
    print('  %-10s %s' % (k, R.values.get(k)))
if not R.ok:
    print('NOT OK:', getattr(R, 'reason', ''), '\n'.join((getattr(R, 'stdout', '') or '').splitlines()[-15:]))
    sys.exit(3)
