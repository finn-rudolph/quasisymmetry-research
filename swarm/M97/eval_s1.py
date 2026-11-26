"""M97: evaluate F1..F4, e3_3 (= -(q + 4hs)/2) and kappa_6 on a finite subset of (AX0)'s stage-9 curve given by msolve's
rational parametrisation (solve mode, characteristic p), e.g. S1 = C n {F1 = 0} (Z0C's F1 jobs) or V = C n {e3_3 = 0}.

The second route to Z_0: Z_0 is contained in S1, so if F2 (or F3, F4) has no zero on S1, Z_0 is empty there.  With
w(theta) the eliminant (squarefree: msolve parametrises the radical) and x_i = num_i(theta) / den_i(theta), every
function f is evaluated as f(x(theta)) mod w; its zeros on the set are the roots of gcd(w, f(x(theta))).
Checks first that the parametrisation solves the system: every core equation, the target and the guard equations
(zg0 hh ss - 1, zg1 kappa_6 - 1) must vanish mod w (exit 3 otherwise: not this system, or msolve's output misread).
CLAIM mod p (one engine: msolve's parametrisation; F_i from M40's model as in prior/z0lib.py).
usage: swarm/sw run M97 swarm/M97/eval_s1.py --pkl z0_P.pkl --answer FILE.answer --target F1|V|A|... [--h0 H]
Last updated 2026-11-26 11:33 by M97 (Claude Opus 5.5)
"""
import argparse, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
sys.path.insert(0, os.path.join(HERE, 'prior'))
from flint import nmod_poly
import z0lib
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('--pkl', required=True)
ap.add_argument('--answer', required=True)
ap.add_argument('--target', required=True)
ap.add_argument('--h0', type=int, default=None)
A = ap.parse_args()
t0 = time.time()
C = z0lib.load(A.pkl, verbose=False)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
LAB = z0lib.LAB
if A.h0 is not None:
    sub = list(ctx.gens())
    sub[names.index('hh')] = ctx.from_dict({(0,) * len(names): A.h0 % p})
    core, FUN = [f.compose(*sub) for f in core], [f.compose(*sub) for f in FUN]
ans = msolve.parse_answer(open(A.answer).read(), mode='solve')
if not ans.ok:
    print('eval_s1: NO ANSWER in %s (%s)' % (A.answer, ans.reason))
    sys.exit(3)
if ans.is_unit:
    print('eval_s1: the system has no solution ([-1]): the set is empty')
    sys.exit(0)
par = ans.parametrization()
if par is None:
    print('eval_s1: no parametrisation (dimension %s)' % ans.dimension)
    sys.exit(3)
w = nmod_poly(list(par.eliminant), p)
N = w.degree()
print('eval_s1: p = %d, %d points over the closure (msolve degree with multiplicity %d), variables %s, added '
      'variable: %s' % (p, N, par.degree, par.variables, par.added_variable), flush=True)
print('eval_s1: eliminant squarefree: %s' % (w.gcd(w.derivative()).degree() == 0), flush=True)
X = {}
# x = num / den mod w (den is invertible mod w, else the parametrisation is degenerate)
for v, (num, den) in par.coordinates().items():
    d = nmod_poly(den, p) % w
    g, s, _ = d.xgcd(w)
    if g.degree() != 0:
        print('eval_s1: denominator of %s not invertible mod w' % v)
        sys.exit(3)
    X[v] = (nmod_poly(num, p) * s * pow(int(g[0]), -1, p)) % w
gens = list(ctx.names())
cache = {}


def power(i, k):
    if (i, k) not in cache:
        cache[(i, k)] = X[gens[i]] if k == 1 else (power(i, k - 1) * X[gens[i]]) % w
    return cache[(i, k)]


def ev(f):
    acc = nmod_poly([0], p)
    for mon, c in zip(f.monoms(), f.coeffs()):
        t = nmod_poly([int(c)], p)
        for i, k in enumerate(mon):
            if k:
                if gens[i] not in X:
                    raise KeyError('variable %s not in the parametrisation' % gens[i])
                t = (t * power(i, k)) % w
        acc += t
    return acc % w


T = {'V': [FUN[5]], 'A': []}
for i in range(4):
    T['F%d' % (i + 1)] = [FUN[i]]
G = dict(zip(gens, ctx.gens()))
target = T[A.target]
bad = [k for k, f in enumerate(core + target) if not ev(f).is_zero()]
zg = [x for x in ('zg0', 'zg1') if x in X]
gvals = [ev(G['ss'] if A.h0 is not None else G['hh'] * G['ss']), ev(FUN[4])]
gchk = []
for k, z in enumerate(zg):
    gchk.append(((X[z] * gvals[k]) % w - 1).is_zero())
print('eval_s1: core + target vanish on the parametrisation: %s%s; guard equations: %s (%.1fs)'
      % (not bad, '' if not bad else ' (failing: %s)' % bad, gchk, time.time() - t0), flush=True)
if bad or not all(gchk):
    sys.exit(3)
vals = {}
for lab, f in zip(LAB, FUN):
    vals[lab] = ev(f)
    g = w.gcd(vals[lab])
    print('  %-3s: zero at %d of the %d points (deg gcd(w, f))' % (lab, g.degree(), N), flush=True)
    vals[lab] = g
common = w
for lab in ('F1', 'F2', 'F3', 'F4'):
    common = common.gcd(vals[lab])
print('eval_s1: points with F1 = F2 = F3 = F4 = 0: %d; with two of F1..F4 zero: %s (%.1fs)'
      % (common.degree(), {a + b: vals[a].gcd(vals[b]).degree() for i, a in enumerate(LAB[:4]) for b in LAB[i + 1:4]},
         time.time() - t0), flush=True)
