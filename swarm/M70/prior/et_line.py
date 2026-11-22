"""M70 prior-art check: E_T on a LINE (h, g, s) = P0 + t d, mod p: the system of et_plane.py with one parameter t.
A generic line misses the curve E_T (expected: empty); a line through a known E_T point must contain it (control
for the formulation). Derived from et_plane.py (same odd core, kernel equations, reduction, guards g s).
usage: et_line.py p h0 g0 s0 dh dg ds [timeout]
(et_plane.py's description follows.)

E_T on the plane h = h1 as a zero-dimensional system, mod p.

Unknowns: the even core of M40's model (constant and parameter pivots, M40's reduce_ff), g and s, and the kernel vector
w = (w0..w3) of the odd core. Equations: the invariant stage-9 conditions and the six kernel equations
    sum_j N[i][j] w_j + v_P N[i][4] + v_u N[i][5] = 0        (i = 1..6),
N the 6 x 6 odd core (columns o3_0, o3_2, o3_3, o4_2, Pp, q11; odd_core.py), v = (q + 4hs, -q + (g - 4h)s). So a
solution is a jet with v in Pi(y), i.e. a point of E_T (and its w); w is unique where rank C' = 4.
Guards: g s and every parameter pivot (Rabinowitsch); a positive-dimensional answer would mean a component with
rank C' < 4 or a free direction left in the system.
Output: the number of solutions (= number of E_T jets over the plane, off the guards), the univariate polynomial of g
over them (squarefree part, factor degrees) and the F_p-rational (g, s).
usage: et_plane.py p h1 [timeout]
"""
import sys, os, time, json
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
sys.path.insert(0, ROOT)
from m40_engine import Model
import m40_red, m40_point as mp
from flint import fmpz_mod_poly_ctx, fmpz_mod_ctx

PIVCOLS = ['o3_1', 'o4_1', 'o4_3', 'o4_0', 'o5_1', 'o5_2', 'o5_4', 'o5_0', 'o6_1', 'o6_4', 'o6_2', 'o5_3', 'o6_0', 'o7_3',
           'o6_3', 'o7_5', 'o7_1', 'o7_2', 'o7_0', 'o8_3', 'o8_2', 'o8_1']
CORE = ['o3_0', 'o3_2', 'o3_3', 'o4_2', 'Pp', 'q11']
p = int(sys.argv[1]); P0 = [int(x) for x in sys.argv[2:5]]; DD = [int(x) for x in sys.argv[5:8]]
tmo = int(sys.argv[8]) if len(sys.argv) > 8 else 600
h1 = P0[0]
t0 = time.time()
M = Model(p, 9, verbose=False)
W = ['w0', 'w1', 'w2', 'w3', 'w4', 'w5']       # as many as the odd core has C columns (4 at good primes)
B = M.build(*P0, params={'tt': tuple(DD)}, verbose=False, extra_vars=W + ['zg'])
assert M.validate(B, verbose=False)
ctx, names, gens = B['ctx'], B['names'], B['gens']
par_idx = [names.index('tt')]
jet_idx = [i for i, n in enumerate(names) if i not in par_idx]
cols = M.onames_all
ZERO = ctx.from_dict({})
A = [[d.get(c, ZERO) for c in cols] for (st, mon, d) in B['odd']]


def mono_content(row):
    nz = [f for f in row if not f.is_zero()]
    if not nz:
        return row
    mins = None
    for f in nz:
        for exps in f.to_dict():
            e = [exps[k] for k in par_idx]
            mins = e if mins is None else [min(a, b) for a, b in zip(mins, e)]
    if not any(mins):
        return row
    ex = [0] * len(names)
    for k, e in zip(par_idx, mins):
        ex[k] = e
    mon = ctx.from_dict({tuple(ex): 1})
    return [f if f.is_zero() else f // mon for f in row]


Ccols = [j for j, c in enumerate(cols) if c not in ('Pp', 'q11')]
used = set(); usedc = set(); piv_log = []
while True:          # greedy, as in odd_core.py: pivots that are a constant times a monomial in the parameters
    best = None
    for i in range(len(A)):
        if i in used:
            continue
        for j in Ccols:
            f = A[i][j]
            if j in usedc or f.is_zero() or len(f) != 1 or any(f.degrees()[k] for k in jet_idx):
                continue
            score = (sum(len(x) for x in A[i]), sum(f.degrees()))
            if best is None or score < best[0]:
                best = (score, i, j)
    if best is None:
        break
    _, i, j = best
    used.add(i); usedc.add(j); piv = A[i][j]; piv_log.append((cols[j], str(piv)))
    for k in range(len(A)):
        if k != i and not A[k][j].is_zero():
            a = A[k][j]
            A[k] = mono_content([piv * A[k][t] - a * A[i][t] for t in range(len(cols))])
left = [i for i in range(len(A)) if i not in used]
lc = [cols[j] for j in Ccols if j not in usedc and any(not A[i][j].is_zero() for i in left)]
CORE = lc + ['Pp', 'q11']      # 4 C columns at good primes (22 monomial pivots); more where a pivot vanishes mod p
nw = len(lc)
N = [[A[i][cols.index(c)] for c in CORE] for i in left]
print('odd core: %d pivots %s; rows %s; columns %s; entry terms %s (%.1fs)' % (len(piv_log), piv_log, left, CORE, [[len(f) for f in r] for r in N], time.time() - t0), flush=True)
one = ctx.from_dict({(0,) * len(names): 1})
hh, gg, ss = [P0[k] * one + DD[k] * gens['tt'] for k in range(3)]
q = 2 * B['extras']['u2_200']
vP = q + 4 * hh * ss
vu = -q + (gg - 4 * hh) * ss
kern = []
for r in N:
    f = vP * r[nw] + vu * r[nw + 1]
    for j in range(nw):
        f = f + r[j] * gens[W[j]]
    kern.append(f)
inv = [f for st, mon, f in B['inv'] if not f.is_zero()]
R = m40_red.reduce_ff(inv + kern, ctx, params=['tt'], protect=W + ['zg'])
guards = [str(gd) for gd in R['guards']]
print('guards:', guards, flush=True)
gprod = gg * ss
for gd in R['guards']:
    gprod = gprod * gd
polys = list(R['polys']) + [gens['zg'] * gprod - 1]
vs = ['zg'] + [n for n in R['used'] if n not in ('tt', 'zg')] + ['tt']
tmp = os.environ.get('M70_TMP', '/tmp')
print('system: %d polynomials in %s; terms %s; degrees %s' % (len(polys), vs, [len(f) for f in polys], [int(f.total_degree()) for f in polys]), flush=True)
if os.environ.get('M70_NOSOLVE'):
    sys.exit(0)
t1 = time.time()
st, orbits = mp.solve_points(polys, vs, p, os.path.join(tmp, 'etline_%d_p%d.ms' % (os.getpid(), p)), timeout=tmo, threads=int(os.environ.get('M70_THREADS', '1')))
npts = sum(o.deg * o.mult for o in orbits)
print('solve: %s; %d solutions in %d orbits; orbit degrees %s (%.1fs)' % (st, npts, len(orbits), sorted(o.deg for o in orbits), time.time() - t1), flush=True)
out = dict(p=p, P0=P0, d=DD, status=st, npts=npts, orbit_degrees=sorted(o.deg for o in orbits), guards=guards,
           variables=vs, terms=[len(f) for f in polys], degrees=[int(f.total_degree()) for f in polys])
if orbits:
    Rp = fmpz_mod_poly_ctx(fmpz_mod_ctx(p))
    tot = Rp([1]); rat = []
    for ob in orbits:
        if ob.coords is None:
            print('   orbit with a multiple root: not evaluated'); continue
        tot = tot * mp.charpoly_of(ob.coords['tt'], ob.K, p)
        if ob.deg == 1:
            rat.append(str(ob.coords['tt']))
    sq = tot // tot.gcd(tot.derivative())
    fac = sorted(f.degree() for f, e in sq.factor()[1])
    print('polynomial of t over the solutions: degree %d, squarefree part %d, factor degrees %s' % (tot.degree(), sq.degree(), fac))
    print('F_p-rational solutions t:', rat)
    out.update(g_poly_degree=tot.degree(), g_sqfree_degree=sq.degree(), g_factor_degrees=fac, rational=rat)
print(json.dumps(out))
print('total %.1fs' % (time.time() - t0))
