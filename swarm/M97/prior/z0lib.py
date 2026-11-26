"""M97 prior-art check: the core of (AX0)'s stage-9 system in M40's engine at g = 0, with M63's F1..F4 carried along.

From z0_build.py's pickle (the 28 even stage-9 conditions at g = 0 reduced by constant pivots: 19 equations in 19
unknowns + hh, ss; F1..F4, kappa_6, e3_3 as polynomials in the same variables):
 1. m40_red.reduce_ff with pivots constants x monomials in (h, s) (units hh, ss: valid on h s != 0; M48 Lemma 2):
    8 equations in e3_1, e3_2, e3_3, e4_2, e4_4, e5_1, e6_2;
 2. on the chart kappa_6 != 0 ((AX0)'s simple zero, g_1 != 0; kappa_6 = 30 g'(x0), 68342c39): e5_1 and e6_2 each
    enter one pivot equation linearly with coefficient (monomial in h, s) x kappa_6 (checked below, not assumed), so
    they are eliminated fraction-free with that pivot; powers of h, s and kappa_6 are divided out (units on the chart).
    Result: 6 equations in e3_1, e3_2, e3_3, e4_2, e4_4 and h, s.
On {h s kappa_6 != 0} the zeros of the core are in bijection with the (AX0) stage-9 jets of M40's model modulo the
free coordinates (e7_1, e8_0, e8_2, e8_5, e8_6 at g = 0, on which F1..F4 do not depend: z0_build.py checks it).
Last updated 2026-11-26 by M97's prior-art check (Claude Opus 5.5)
"""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from flint import nmod_mpoly_ctx, Ordering
import m40_red

LAB = ['F1', 'F2', 'F3', 'F4', 'kap', 'e33']


def load(src, verbose=True):
    D = pickle.load(open(src, 'rb'))
    p = D['p']
    names = D['names']
    ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
    mk = ctx.from_dict
    unit_idx = [names.index('hh'), names.index('ss')]

    def strip(f, divs=()):
        f = m40_red._strip_units(f, unit_idx, ctx)
        for gdiv in divs:
            while not f.is_zero():
                q, r = divmod(f, gdiv)
                if r.is_zero():
                    f = q
                else:
                    break
        return f

    def subst(f, i, num, cf, divs=()):
        """cf^d f(x_i = num / cf)"""
        d = f.degrees()[i]
        if not d:
            return f
        cs = m40_red._coeffs_in(f, i, ctx)
        acc = ctx.from_dict({})
        for k, ck in cs.items():
            acc = acc + ck * num ** k * cf ** (d - k)
        return strip(acc, divs)

    RR = m40_red.reduce_ff([mk(d) for d in D['inv']], ctx, units=('hh', 'ss'), params=(), param_pivots=False,
                           verbose=verbose)
    core = list(RR['polys'])
    FUN = [mk(d) for d in D['F']] + [mk(D['kappa']), mk(D['e3']['e3_3'])]
    for var, num, cf in RR['elim']:
        FUN = [subst(f, names.index(var), num, cf) for f in FUN]
    kap = FUN[4]
    # kappa_6 normalised (leading coefficient 1) for exact division
    kapn = kap * pow(int(kap.leading_coefficient()), -1, p)
    elim2 = []
    for var in ('e5_1', 'e6_2'):
        i = names.index(var)
        best = None
        for k, f in enumerate(core):
            if f.degrees()[i] == 1:
                cf = f.derivative(i)
                q, npow = cf, 0
                while True:
                    q2, r = divmod(q, kapn)
                    if not r.is_zero():
                        break
                    q, npow = q2, npow + 1
                mono = m40_red._strip_units(q, unit_idx, ctx)
                if npow >= 1 and mono.is_constant():
                    if best is None or len(f) < len(core[best]):
                        best = k
        assert best is not None, 'no pivot (monomial x kappa_6) for %s' % var
        f = core.pop(best)
        cf = f.derivative(i)
        num = -(f - ctx.gens()[i] * cf)
        core = [subst(g, i, num, cf, divs=(kapn,)) for g in core]
        core = [g for g in core if not g.is_zero()]
        FUN = [subst(g, i, num, cf, divs=(kapn,)) for g in FUN]
        elim2.append((var, num, cf))
        if verbose:
            print('eliminated %s with pivot (monomial in h, s) x kappa_6^k: %d terms (from an equation of %d terms)'
                  % (var, len(cf), len(f)), flush=True)
    used = sorted({names[j] for f in core for j, d in enumerate(f.degrees()) if d}, key=names.index)
    if verbose:
        print('core on h s kappa_6 != 0: %d equations in %s; terms %s; degrees %s'
              % (len(core), used, [len(f) for f in core], [f.total_degree() for f in core]), flush=True)
        for k, f in enumerate(FUN):
            print('  %s: %d terms, degree %d, variables %s' % (LAB[k], len(f), f.total_degree(),
                  [names[j] for j, d in enumerate(f.degrees()) if d]), flush=True)
    return dict(p=p, ctx=ctx, names=names, core=core, FUN=FUN, kap=FUN[4], elim=RR['elim'], elim2=elim2, D=D)
