"""M100 prior-art check (U38): per level, stage and sector counts of M40's model and their generic ranks, against
closed formulas.

At an axis-type point in M40's normal form (swarm/M40/theorem.md Sec. 0) over a second jet of symmetric type (h, g, s),
the model has, per level n = 3..LTOP-1, even and odd kernel coordinates (e<n>_i, o<n>_i), and per stage L = 4..LTOP
the even conditions (polynomials in the even coordinates) and the linear parts of the odd conditions (in the odd
coordinates and dP = 'Pp', du11 = 'q11').  This script prints

  * the counts per level and per stage, next to the closed formulas
        K_e(n) = floor(n/2) + 3,  K_o(n) = floor((n+1)/2) + 2           (kernel of level n, n + 5 in all)
        C_e(L) = k(k+1), k = floor((L-3)/2);  C_o(L) = m^2, m = floor((L-2)/2)
          (the coefficients of Phi_(L-4) at x^a y^b z^c with b + c odd / even);
  * for every stage L' <= LTOP, at one random point of the coordinate space (not on the variety): the rank of the even
    Jacobian (conditions of stages <= L' against the even coordinates of levels <= L'-1; params fixed, and with the
    params of the slice added when the slice has symbolic params), rank C and rank M = [C | c_P | c_u] of the odd
    linear system, and the predictions of the count model (free directions: 5 even, 4 odd).

usage: counts.py p LTOP h g s [params]      params: comma list of ph, pg, ps (symbolic directions along h, g, s) or
                                            name=dh:dg:ds (another direction); the point is (h, g, s) + random
                                            values of them
Exact mod p; one engine (M40's, pinned); one random point per call: a CLAIM-level measurement.
"""
import sys, os, time, random
from fractions import Fraction
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import lanes  # noqa: E402

m40 = lanes.load(os.path.join(ROOT, 'swarm', 'M40', 'm40_engine.py'), sha256='fe4278818798cece')
Model, rref = m40.Model, m40.rref


def Ke(n): return n // 2 + 3
def Ko(n): return (n + 1) // 2 + 2
def Ce(L): k = (L - 3) // 2; return k * (k + 1)
def Co(L): m = (L - 2) // 2; return m * m


p = int(sys.argv[1]); LTOP = int(sys.argv[2])
h, g, s = [Fraction(a) for a in sys.argv[3:6]]
PDIR = {'ph': (1, 0, 0), 'pg': (0, 1, 0), 'ps': (0, 0, 1)}
params = {}
for a in (sys.argv[6].split(',') if len(sys.argv) > 6 and sys.argv[6] else []):
    if '=' in a:                                   # name=dh:dg:ds, a direction of a stratum
        nm, d = a.split('='); params[nm] = tuple(int(x) for x in d.split(':'))
    else:
        params[a] = PDIR[a]
pnames = list(params)
print('M100 counts: p = %d, LTOP = %d, base (h, g, s) = (%s, %s, %s), symbolic params %s' % (p, LTOP, h, g, s, pnames or '-'))
t0 = time.time()
M = Model(p, LTOP, verbose=False)
B = M.build(h, g, s, params=params, verbose=False)
print('built in %.1fs' % (time.time() - t0), flush=True)
names = B['names']
enames = [n for n in names if n[0] == 'e']
onames = M.onames                         # odd kernel coordinates (without Pp, q11)
lev = lambda n: int(n[1:].split('_')[0])

# ---- counts per level
print('\nlevel | even (formula) | odd (formula)')
ok_k = True
for n in range(3, LTOP):
    ne = sum(1 for x in enames if lev(x) == n); no = sum(1 for x in onames if lev(x) == n)
    ok_k &= (ne == Ke(n) and no == Ko(n))
    print('%5d | %2d (%2d) | %2d (%2d)' % (n, ne, Ke(n), no, Ko(n)))
print('stage | even rows (formula) | odd rows (formula)')
ok_c = True
for L in range(4, LTOP + 1):
    ce = sum(1 for e in B['inv'] if e[0] == L); co = sum(1 for e in B['odd'] if e[0] == L)
    ok_c &= (ce == Ce(L) and co == Co(L))
    print('%5d | %2d (%2d) | %2d (%2d)' % (L, ce, Ce(L), co, Co(L)))
print('kernel counts match the formulas: %s; condition counts match: %s' % (ok_k, ok_c))

# ---- one random point
rng = random.Random(1000 + LTOP)
vals = {n: rng.randrange(1, p) for n in names}
vlist = [vals[n] for n in names]


def ev(f):
    return 0 if f.is_zero() else int(f(*vlist)) % p


t1 = time.time()
cols_e = enames + pnames
JE = np.zeros((len(B['inv']), len(cols_e)), dtype=np.int64)
for i, (st, mon, f) in enumerate(B['inv']):
    degs = f.degrees()
    for j, nm in enumerate(cols_e):
        if degs[names.index(nm)] > 0:
            JE[i, j] = ev(f.derivative(nm))
ocols = onames + ['Pp', 'q11']
JO = np.zeros((len(B['odd']), len(ocols)), dtype=np.int64)
for i, (st, mon, d) in enumerate(B['odd']):
    for nm, f in d.items():
        JO[i, ocols.index(nm)] = ev(f)
print('Jacobians evaluated in %.1fs' % (time.time() - t1), flush=True)
rk = lambda X: len(rref(X % p, p)[1]) if X.size else 0

print('\nstage L | even: coords S_e, rows R_e, rank (pred), rank with params | odd: coords S_o, rows R_o, rank C (pred), '
      'rank M (pred) | dim Pi = 2 - (rk M - rk C)')
st_e = np.array([e[0] for e in B['inv']]); st_o = np.array([e[0] for e in B['odd']])
for L in range(4, LTOP + 1):
    re_ = np.nonzero(st_e <= L)[0]; ce_ = [j for j, nm in enumerate(enames) if lev(nm) <= L - 1]
    cp_ = ce_ + [len(enames) + k for k in range(len(pnames))]
    ro_ = np.nonzero(st_o <= L)[0]; co_ = [j for j, nm in enumerate(onames) if lev(nm) <= L - 1]
    cm_ = co_ + [len(onames), len(onames) + 1]
    rE = rk(JE[np.ix_(re_, ce_)]) if len(re_) else 0
    rEp = rk(JE[np.ix_(re_, cp_)]) if len(re_) and pnames else None
    rC = rk(JO[np.ix_(ro_, co_)]) if len(ro_) else 0
    rM = rk(JO[np.ix_(ro_, cm_)]) if len(ro_) else 0
    Se, Re, So, Ro = len(ce_), len(re_), len(co_), len(ro_)
    pe = min(Re, Se - 5); pc = min(Ro, So - 4); pm = min(Ro, So + 2 - 4)
    print('%7d | %2d %2d %2d (%2d) %s | %2d %2d %2d (%2d) %2d (%2d) | %d'
          % (L, Se, Re, rE, pe, ('%2d' % rEp) if rEp is not None else ' -', So, Ro, rC, pc, rM, pm, 2 - (rM - rC)))
print('\ntotal %.1fs' % (time.time() - t0))
