"""Referee of M97: the guard locus that z0_h0.py's chart e3_3 = 1/24 leaves open.  With --promote e3_3 --fix
e3_3=1/24, reduce_ff pivots on s^2 + 1/24 (a parameter pivot, hence a guard), so that chart is decided only off
s^2 = -1/24.  Here: the 19 constant-pivot equations of prior/z0_build.py's pickle at h = 0, e3_3 = 1/24, plus the
equation s^2 + 1/24 = 0 (s then lies in F_p or F_p^2; msolve works over the closure), guard kappa_6 (s != 0 is
implied); reduce_ff with constant and unit pivots only (no parameter pivots), then msolve -g 1 exact (-l 2).  Also the
plain form without any reduction (msolve on all equations) as a second formulation.
usage: swarm/sw run M97 swarm/M97/review/ref_h0_gap.py z0_P.pkl WORKDIR
Last updated 2026-11-26 14:47 by the referee of M97 (Claude Opus 5.5)
"""
import os, sys, time, pickle
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from flint import nmod_mpoly_ctx, Ordering
import m40_red
from qslib import msolve

src, work = sys.argv[1], sys.argv[2]
os.makedirs(work, exist_ok=True)
D = pickle.load(open(src, 'rb'))
p, names = D['p'], D['names']
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
mk = ctx.from_dict
G = dict(zip(names, ctx.gens()))
c = lambda v: mk({(0,) * len(names): v % p})
sub = list(ctx.gens())
sub[names.index('hh')] = c(0)
sub[names.index('e3_3')] = c(pow(24, -1, p))
inv = [mk(d).compose(*sub) for d in D['inv']]
inv = [f for f in inv if not f.is_zero()]
kap = mk(D['kappa']).compose(*sub)
quad = G['ss'] ** 2 + c(pow(24, -1, p))
print('p = %d; -1/24 is a square mod p: %s' % (p, pow((-pow(24, -1, p)) % p, (p - 1) // 2, p) == 1), flush=True)
print('h = 0, e3_3 = 1/24: %d equations; kappa_6 = %s' % (len(inv), kap), flush=True)
used = lambda fs: sorted({names[j] for f in fs for j, d in enumerate(f.degrees()) if d}, key=names.index)
for label, polys0 in (('plain', inv + [quad]), ('reduced', None)):
    if polys0 is None:
        RR = m40_red.reduce_ff(inv + [quad], ctx, units=('ss',), params=(), param_pivots=False, verbose=True)
        polys = list(RR['polys'])
        k2 = kap
        for var, num, cf in RR['elim']:
            i = names.index(var)
            d = k2.degrees()[i]
            if d:
                cs = m40_red._coeffs_in(k2, i, ctx)
                acc = mk({})
                for kk, ck in cs.items():
                    acc = acc + ck * num ** kk * cf ** (d - kk)
                k2 = m40_red._strip_units(acc, [names.index('ss')], ctx)
        guards = [G['ss'], k2] if not k2.is_constant() else [G['ss']]
        if k2.is_constant():
            print('kappa_6 after the reduction is the non-zero constant %s' % k2, flush=True)
    else:
        polys, guards = polys0, [G['ss'], kap]
    vs = used(polys + guards)
    path = os.path.join(work, 'h0gap_%d_%s.ms' % (p, label))
    msolve.write_input(path, polys, p, variables=vs, guards=guards)
    t1 = time.time()
    r = msolve.run_msolve(path, path + '.out', timeout=600, mode='g1', threads=4)
    a = r.answer
    res = ('NO ANSWER (%s)' % a.reason) if not a.ok else ('[1]' if a.is_unit else 'not unit; vdim %s' % a.vdim())
    print('%s: %d equations in %d variables (%d guards), exact -l 2: %s (%.1fs)'
          % (label, len(polys), len(vs), len(guards), res, time.time() - t1), flush=True)
