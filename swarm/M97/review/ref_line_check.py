"""Referee of M97: the F1F2 [1] on an h-line without prior/z0lib.py's core, to check its reduction (monomial pivots in
h, s; then e5_1, e6_2 by pivots monomial x kappa_6, powers of kappa_6 divided out).  From prior/z0_build.py's pickle
(19 constant-pivot equations, F1..F4 o esub, kappa_6), at h = H:
  form 19: the 19 equations + F1 + F2, guards s and kappa_6 (no reduction at all beyond the constant pivots);
  form 8:  reduce_ff with unit s only (constant and s-monomial pivots), e5_1 and e6_2 kept as unknowns, guards s,
           kappa_6 (no division by kappa_6 anywhere);
msolve -g 1 -l 44 (a [1] is sound at p in (2^15, 2^16); exact -l 2 below 2^15 and for the control); control: the same
form without the functionals must not be [1]; --funs picks the functionals (default 12 = F1, F2).
usage: swarm/sw run M97 swarm/M97/review/ref_line_check.py z0_P.pkl H WORKDIR [forms] [--w2] [--noctrl | --ctrlonly] [--funs 12 | 3 | ...]
Last updated 2026-11-26 14:47 by the referee of M97 (Claude Opus 5.5)
"""
import os, sys, time, pickle
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from flint import nmod_mpoly_ctx, Ordering
import m40_red
from qslib import msolve

src, H, work = sys.argv[1], int(sys.argv[2]), sys.argv[3]
forms = sys.argv[4].split(',') if len(sys.argv) > 4 else ['8', '19']
FUNS = [int(c) - 1 for c in sys.argv[sys.argv.index('--funs') + 1]] if '--funs' in sys.argv else [0, 1]
KUM = '--w2' in sys.argv          # Kummer x2 on every unknown except s (K70; sound for [1])
RUN_F, RUN_C = '--ctrlonly' not in sys.argv, '--noctrl' not in sys.argv
os.makedirs(work, exist_ok=True)
D = pickle.load(open(src, 'rb'))
p, names = D['p'], D['names']
ctx = nmod_mpoly_ctx.get(tuple(names), p, Ordering.degrevlex)
mk = ctx.from_dict
G = dict(zip(names, ctx.gens()))
sub = list(ctx.gens()); sub[names.index('hh')] = mk({(0,) * len(names): H % p})
inv = [mk(d).compose(*sub) for d in D['inv']]
inv = [f for f in inv if not f.is_zero()]
F = [mk(d).compose(*sub) for d in D['F']]
kap = mk(D['kappa']).compose(*sub)
used = lambda fs: sorted({names[j] for f in fs for j, d in enumerate(f.degrees()) if d}, key=names.index)
print('p = %d, h = %d: %d equations; F1, F2 variables %s' % (p, H, len(inv), used(F[:2])), flush=True)
for form in forms:
    if form == '19':
        core, FF, kk = inv, [F[i] for i in FUNS], kap
    else:
        RR = m40_red.reduce_ff(inv, ctx, units=('ss',), params=(), param_pivots=False, verbose=True)
        core = list(RR['polys'])
        FF, kk = [F[i] for i in FUNS] + [kap], None

        def subst(f, i, num, cf):
            d = f.degrees()[i]
            if not d:
                return f
            cs = m40_red._coeffs_in(f, i, ctx)
            acc = mk({})
            for k, ck in cs.items():
                acc = acc + ck * num ** k * cf ** (d - k)
            return m40_red._strip_units(acc, [names.index('ss')], ctx)
        for var, num, cf in RR['elim']:
            FF = [subst(f, names.index(var), num, cf) for f in FF]
        FF, kk = FF[:-1], FF[-1]
    ftag = 'F' + 'F'.join(str(i + 1) for i in FUNS)
    for tag, polys in ((ftag, core + FF), ('ctrl', core)):
        if not (RUN_C if tag == 'ctrl' else RUN_F):
            continue
        guards = [G['ss'], kk]
        if KUM:
            imgs = [g ** (1 if n == 'ss' else 2) for n, g in zip(names, ctx.gens())]
            polys, guards = [f.compose(*imgs) for f in polys], [f.compose(*imgs) for f in guards]
        vs = used(polys + guards)
        path = os.path.join(work, 'line_%d_h%d_form%s_%s%s.ms' % (p, H, form, tag, '_w2' if KUM else ''))
        msolve.write_input(path, polys, p, variables=vs, guards=guards)
        t1 = time.time()
        if tag == 'ctrl' or p < 32768:
            r = msolve.run_msolve(path, path + '.out', timeout=400, mode='g1', threads=4)
        else:
            r = msolve.run_msolve(path, path + '.out', timeout=400, mode='g1', threads=4, linalg=44)
        a = r.answer
        res = ('NO ANSWER (%s)' % a.reason) if not a.ok else ('[1]' if a.is_unit else 'not unit; vdim %s' % a.vdim())
        print('form %s %s: %d equations in %d variables (2 guards): %s (%.1fs)'
              % (form, tag, len(polys), len(vs), res, time.time() - t1), flush=True)
