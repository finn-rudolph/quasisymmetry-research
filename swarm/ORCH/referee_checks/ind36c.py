"""Part C: is the function G (and its Jacobian DG) coded in cert9.py exactly (i) the rows R_n of guide Def. 4.1 and
(ii) the coefficients of [Phi]_d, d <= 5, with DG its true derivative?  Exact rational test at random points against the
referee's FLINT implementation (ind36.py).  cert9.py is executed only up to its float stage (row bases, functions).
usage: ind36c.py <path to cert9.py> <jet.json> [ncols]"""
import sys, random, os
from flint import fmpq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ind36 as R

cert, jet = sys.argv[1], sys.argv[2]
ncols = int(sys.argv[3]) if len(sys.argv) > 3 else 0
src = open(cert).read()
src = src[:src.index('# ---------------------------------------------------------------- float stage')]
ns = {'__name__': 'cert9_part'}
sys.argv = [cert, jet]
sys.path.insert(0, os.path.dirname(os.path.abspath(cert)))
exec(compile(src, cert, 'exec'), ns)
S, free, prow, PHI_MON, G_and_DG, NB = ns['S'], ns['free'], ns['prow'], ns['PHI_MON'], ns['G_and_DG'], ns['NB']
print('cert9 setup: %d unknowns, %d free, %d row-basis equations + %d Phi coefficients' % (S.n, len(free), NB, len(PHI_MON)))
random.seed(7)


def rand_q():
    return fmpq(random.randint(-10**9, 10**9), random.randint(1, 10**6))


def mine(X):
    """referee's values of every jetsys row label and of the Phi coefficients, at the coefficient vector X"""
    chi = R.poly({m: X[i] for m, i in S.ic.items()})
    u = [R.poly({m: X[i] for m, i in S.iu[c].items()}) for c in range(3)]
    lap, div, br, dot = R.system(chi, u, 9)
    polys = {'lap': lap, 'div': div, 'br0': br[0], 'br1': br[1], 'br2': br[2], 'dot': dot}
    dd = {k: p.to_dict() for k, p in polys.items()}
    rows = [dd[r[0]].get(r[1], fmpq(0)) for r in S.rows]
    ph = R.phi(chi, u, 5).to_dict()
    return rows, [ph.get(m, fmpq(0)) for m in PHI_MON]


for trial in range(2):
    X = [rand_q() for _ in range(S.n)]
    # (0) jetsys rows against the referee's implementation, all 765 rows
    js = S.residual_exact(X)
    rows, ph = mine(X)
    bad = [j for j in range(S.m) if js[j] != rows[j]]
    print('trial %d: jetsys residual_exact vs referee, all %d rows: %d mismatches' % (trial, S.m, len(bad)))
    # (i), (ii): G of cert9
    cols = list(free) if not ncols else sorted(random.sample(list(free), ncols))
    g, dg = G_and_DG(X, cols, fmpq(0))
    want = [rows[int(e)] for e in prow] + ph
    bad = [j for j in range(len(g)) if g[j] != want[j]]
    print('  G of cert9 (%d entries) vs referee rows R_n + Phi: %d mismatches' % (len(g), len(bad)))
    # (iii) DG . V against the exact directional derivative of the REFEREE's function along V (cubic in t)
    V = {int(c): rand_q() for c in cols}

    def f(t):
        Y = list(X)
        for c, v in V.items():
            Y[c] = Y[c] + t * v
        r_, p_ = mine(Y)
        return [r_[int(e)] for e in prow] + p_
    fp = [f(fmpq(k)) for k in (2, 1, -1, -2)]
    dirder = [(-fp[0][j] + 8 * fp[1][j] - 8 * fp[2][j] + fp[3][j]) / 12 for j in range(len(g))]
    DV = [fmpq(0)] * len(g)
    colpos = {int(c): j for j, c in enumerate(cols)}
    for (r, cp), v in dg.items():
        DV[r] = DV[r] + v * V[int(cols[cp])]
    bad = [j for j in range(len(g)) if DV[j] != dirder[j]]
    print('  DG of cert9 . V (%d columns) vs exact derivative of the referee function: %d mismatches' % (len(cols), len(bad)))
