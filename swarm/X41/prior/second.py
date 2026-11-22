"""X41 prior-art test (I3): second-order check at points of Sigma_10 (stage 10), mod p.

At a point P = (h0, g0, a*) of Sigma (J(P) v = 0 with v_s0 = 1), a branch of stage-L jets leaving L through P with
x = t v + t^2 w + ..., a = a* + t alpha + ..., (h0, g0) = (h0, g0) + t beta + ... needs, at order t^2,
    J(P) w + (D_a J(P)[alpha]) v + (D_(h0,g0) J(P)[beta]) v + Q(P)(v, v) = 0,
Q the quadratic part of the conditions in x. Prints the ranks of M_fix = [J | D_a J v] and M_mov = [M_fix | D_hg J v]
with and without the column b = Q(v, v): if b is not in the span, no such branch (with these scalings) exists at P.
usage: second.py L h0 g0 p a2,a3,...   (a_n of the point; missing a_n random)
"""
import sys, os, time, random
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp
from flint import nmod_mpoly_ctx, nmod_mat, Ordering

L, h0, g0, p = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
apt = [int(x) % p for x in sys.argv[5].split(',')]
rnd = random.Random(7)
t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
occ = [n for n in names if any(f.degrees()[names.index(n)] for st, lab, f in E.conditions)]
xs = [n for n in occ if n == 's0' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')]
av = [n for n in occ if n.startswith('a') and n.endswith('v')]
print('built %.1fs; x %d, a %s' % (time.time() - t0, len(xs), av), flush=True)
ctx = nmod_mpoly_ctx.get(names, modulus=p, ordering=Ordering.degrevlex)


def modp(f):
    d = {}
    for m, c in f.to_dict().items():
        c = (int(c.p) * pow(int(c.q), -1, p)) % p
        if c:
            d[m] = c
    return ctx.from_dict(d)


F = [modp(f) for st, lab, f in E.conditions]
aval = {n: (apt[i] if i < len(apt) else rnd.randrange(p)) for i, n in enumerate(av)}
# a small context for evaluation: variables t (scaling of x), plus nothing else
c1 = nmod_mpoly_ctx.get(['t'], modulus=p, ordering=Ordering.degrevlex)
T = c1.gens()[0]


def subst(f, xval, tvar=True, hgshift=None):
    """f(h0, g0, a*, x = t * xval) as a polynomial in t (c1)"""
    imgs = []
    for n in names:
        if n == 'h0':
            imgs.append(c1.from_dict({(0,): h0 % p}) if hgshift is None else hgshift[0])
        elif n == 'g0':
            imgs.append(c1.from_dict({(0,): g0 % p}) if hgshift is None else hgshift[1])
        elif n in aval:
            imgs.append(c1.from_dict({(0,): aval[n]}))
        elif n in xval:
            imgs.append(T * xval[n])
        else:
            imgs.append(c1.from_dict({}))
    return f.compose(*imgs, ctx=c1)


def coeff(u, k):
    return int(u.to_dict().get((k,), 0))


# J(P): d/dt F(t e_j) at t = 0
J = [[coeff(subst(f, {x: 1}), 1) for x in xs] for f in F]
Jm = nmod_mat(len(F), len(xs), [c for row in J for c in row], p)
X, nul = Jm.nullspace()
print('rank J(P) = %d of %d columns; kernel dimension %d' % (Jm.rank(), len(xs), nul), flush=True)
if nul == 0:
    sys.exit(0)
v = [int(X[i, 0]) for i in range(len(xs))]
i0 = xs.index('s0')
if v[i0] == 0:
    print('kernel vector has v_s0 = 0'); sys.exit(0)
inv = pow(v[i0], -1, p)
v = [(c * inv) % p for c in v]
vd = {x: c for x, c in zip(xs, v) if c}
print('kernel vector (v_s0 = 1), support:', sorted(vd, key=xs.index), flush=True)
# b = Q(v, v): t^2 coefficient of F(t v)
b = [coeff(subst(f, vd), 2) for f in F]
# D_a J [e_k] v: d/da_k of (t^1 coefficient of F(a, t v)) -- by a symmetric difference in a_k is not exact mod p;
# use the polynomial: shift a_k -> a_k + T2 with a second variable
c2 = nmod_mpoly_ctx.get(['t', 'u'], modulus=p, ordering=Ordering.degrevlex)
T2, U2 = c2.gens()


def subst2(f, shift_name):
    imgs = []
    for n in names:
        if n == 'h0':
            base = c2.from_dict({(0, 0): h0 % p})
            imgs.append(base + U2 if shift_name == 'h0' else base)
        elif n == 'g0':
            base = c2.from_dict({(0, 0): g0 % p})
            imgs.append(base + U2 if shift_name == 'g0' else base)
        elif n in aval:
            base = c2.from_dict({(0, 0): aval[n]})
            imgs.append(base + U2 if shift_name == n else base)
        elif n in vd:
            imgs.append(T2 * vd[n])
        else:
            imgs.append(c2.from_dict({}))
    return f.compose(*imgs, ctx=c2)


cols_a, cols_hg = [], []
for nm in av + ['h0', 'g0']:
    col = [int(subst2(f, nm).to_dict().get((1, 1), 0)) for f in F]     # coefficient of t^1 u^1
    (cols_hg if nm in ('h0', 'g0') else cols_a).append(col)


def rank(cols):
    M = nmod_mat(len(F), len(cols), [cols[j][i] for i in range(len(F)) for j in range(len(cols))], p)
    return M.rank()


Jcols = [[J[i][j] for i in range(len(F))] for j in range(len(xs))]
r_fix = rank(Jcols + cols_a); r_fix_b = rank(Jcols + cols_a + [b])
r_mov = rank(Jcols + cols_a + cols_hg); r_mov_b = rank(Jcols + cols_a + cols_hg + [b])
r_J = rank(Jcols); r_J_b = rank(Jcols + [b])
print('ranks: [J] %d, [J|b] %d; [J|DaJ v] %d, with b %d; [J|DaJ v|DhgJ v] %d, with b %d' % (
    r_J, r_J_b, r_fix, r_fix_b, r_mov, r_mov_b))
print('second order: (h0,g0) fixed: %s; (h0,g0) moving: %s; %.1fs' % (
    'OBSTRUCTED' if r_fix_b > r_fix else 'solvable', 'OBSTRUCTED' if r_mov_b > r_mov else 'solvable',
    time.time() - t0))
