"""M97: second engine for the curve.  (AX0)'s stage-9 jets over an h-line in M48's model J (X29's exporter, M34's normal
form, g_1 promoted to a parameter; cache core9_sym_p65521.out: 5 equations in k3v1, k3v3, k4v4, h, s, g1, guards g1 h s)
against M40's model at g = 0 (2311 points on h = 3 with guards s kappa_6; runs/calib_line_h3.txt).  kappa_6 = 30 g'(x0)
(68342c39) and g_1 = g'(x0) up to M34's normalisation, so the guards correspond.  msolve solve mode: number of points,
and (if M40's answer for the same line is in scratch/line) whether the two eliminants in s (the s-coordinates of all
points with multiplicity one) coincide: then both models give the same s-projection of the curve's points on the line.
usage: swarm/sw run M97 swarm/M97/modelJ_line.py H [H ...]
Last updated 2026-11-26 12:22 by M97 (Claude Opus 5.5)
"""
import os, sys, pickle, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve

D = pickle.load(open(os.path.join(HERE, '..', 'M48', 'cache', 'core9_sym_p65521.out'), 'rb'))
p, order = D['p'], list(D['order'])
ctx = nmod_mpoly_ctx.get(tuple(order), p, Ordering.degrevlex)
polys = [ctx.from_dict(d) for d in D['polys']]
G = dict(zip(order, ctx.gens()))
os.makedirs(os.path.join(HERE, 'scratch', 'mj'), exist_ok=True)
for H in sys.argv[1:]:
    sub = list(ctx.gens()); sub[order.index('h')] = ctx.from_dict({(0,) * len(order): int(H) % p})
    P = [f.compose(*sub) for f in polys]
    vs = [n for n in order if n not in ('h', 's')] + ['s']          # s last: msolve's eliminant is then in s
    path = os.path.join(HERE, 'scratch', 'mj', 'mj_%d_h%s.ms' % (p, H))
    msolve.write_input(path, P, p, variables=vs, guards=[G['s'] * G['g1']])
    t = time.time()
    r = msolve.run_msolve(path, path + '.out', timeout=800, mode='solve', threads=4)
    a = r.answer
    print('model J, h = %s, p = %d: %s (%.1fs)' % (H, p, ('dimension %s, %s points (with multiplicity)' % (a.dimension,
          a.degree)) if a.ok and not a.is_unit else (a.reason if not a.ok else 'no solution'), time.time() - t), flush=True)
    if a.ok and not a.is_unit and a.parametrization() is not None:
        par = a.parametrization()
        print('   distinct points: %d; added variable: %s' % (par.n_points, par.added_variable), flush=True)
        if len(sys.argv) > 1 and '--m40' in os.environ.get('MJ_CMP', '--m40'):
            m40 = os.path.join(HERE, 'scratch', 'line', 'z0_%d_A_h%s.ms.answer' % (p, H))
            if os.path.exists(m40) and not par.added_variable:
                from flint import nmod_poly
                q = msolve.parse_answer(open(m40).read(), mode='solve').parametrization()
                w1 = nmod_poly(list(par.eliminant), p); w2 = nmod_poly(list(q.eliminant), p)
                mon = lambda w: w * pow(int(w[w.degree()]), -1, p)
                print('   M40 (scratch/line, %s; eliminant in %s): eliminants in s equal (monic): %s'
                      % (os.path.basename(m40), q.variables[-1], mon(w1) == mon(w2)), flush=True)
