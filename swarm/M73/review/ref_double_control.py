"""Referee of M73: positive control for ref_double_point.py's Jacobian test. At (29, 33, 50) mod 71 CORE10's stage-9
fibre has a double F_71-rational point (ref_mismatch.txt) that is not the triple jet. Find it: the repeated linear
factor (T - t0)^2 of the characteristic polynomial of multiplication by a random linear form T on k[x]/I (Singular
matrix, flint charpoly), then the points of I + (T - t0) (msolve via m40_point.solve_points); the Jacobian of core[0..4]
must have rank < 5 there (and 5 at the other points with that T-value, if any).
usage (from the root of a scratch copy): ref_double_control.py p h g s
Last updated 2026-11-22 16:17 by the referee of M73 (Claude Opus 5.5)"""
import sys, os, subprocess, random
ROOT = os.getcwd()
for d in ('M46', 'M40'):
    sys.path.insert(0, os.path.join(ROOT, 'swarm', d))
sys.path.insert(0, ROOT)
import m46lib
import m40_point as mp
from flint import nmod_mpoly_ctx, nmod_mat, nmod_poly, Ordering

TMP = os.environ.get('M73_TMP', '/tmp')
core = m46lib.load_core('stage10')
X = list(m46lib.X)
p, h, g, s = [int(x) for x in sys.argv[1:5]]
C = nmod_mpoly_ctx.get(tuple(X), p, Ordering.degrevlex)
G = dict(zip(X, C.gens()))


def at(f):
    d = {}
    for e, v in f.items():
        c = sum(cc * pow(h, kk[0], p) * pow(g, kk[1], p) * pow(s, kk[2], p) for kk, cc in v.items()) % p
        if c:
            d[tuple(e)] = c
    return C.from_dict(d)


F = [at(core[j]) for j in range(5)]
rnd = random.Random(1)
lin = [rnd.randrange(1, p) for _ in X]
Ls = ['ring r = %d, (%s), dp;' % (p, ','.join(X)), 'option(redSB);']
for i, f in enumerate(F):
    Ls.append('poly f%d = %s;' % (i, str(f).replace('**', '^')))
Ls += ['ideal G = std(ideal(f0,f1,f2,f3,f4));', 'ideal K = kbase(G);',
       'poly T = %s;' % ' + '.join('%d*%s' % (c, x) for c, x in zip(lin, X)), 'matrix MT = coeffs(reduce(T*K, G), K);',
       'int i; int j; string s;',
       'for (j = 1; j <= ncols(MT); j++) { s = ""; for (i = 1; i <= nrows(MT); i++) { s = s + string(MT[i, j]) + " "; } print("MT " + s); }',
       'quit;']
out = subprocess.run(['Singular', '-q'], input='\n'.join(Ls), capture_output=True, text=True, timeout=1200).stdout
mt = [[int(x) % p for x in l.split()[1:]] for l in out.splitlines() if l.startswith('MT')]
n = len(mt)
cp = nmod_poly(nmod_mat(n, n, [mt[j][i] for i in range(n) for j in range(n)], p).charpoly().coeffs(), p)
rep = [(f, e) for f, e in cp.factor()[1] if e > 1]
print('(%d,%d,%d) mod %d: charpoly degree %d, repeated factors %s' % (h, g, s, p, cp.degree(),
                                                                    [(f.degree(), e) for f, e in rep]))
for f, e in rep:
    if f.degree() != 1:
        continue
    t0 = (-int(f.coeffs()[0]) * pow(int(f.coeffs()[1]), -1, p)) % p
    Tp = sum(c * G[x] for c, x in zip(lin, X)) - t0
    st, obs = mp.solve_points(F + [Tp], X, p, os.path.join(TMP, 'refdc_%d.ms' % os.getpid()), threads=1)
    for ob in obs:
        J = [[int(str(mp.eval_poly(q.derivative(i), X, ob.coords, ob.K))) for i in range(5)] for q in F]
        rk = nmod_mat(5, 5, [c % p for row in J for c in row], p).rank() if ob.deg == 1 else None
        print('  T = %d: point %s (orbit degree %d): Jacobian rank %s' % (
            t0, {x: str(ob.coords[x]) for x in X}, ob.deg, rk))
