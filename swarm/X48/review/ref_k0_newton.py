# Last updated 2026-11-27 13:52 by the referee of X48 (Claude Opus 5.5)
"""Referee's independent check of X48's twice-normalized Jacobian at the 16 K0QF centres (I105, last locus).

Independent of the lane's i105_k0_cubic.py: no projection, no polarization, no lane series evaluator.  For each
Galois orbit of the 16 centres (lane's i105_K0Q_centres.ms solution, F_q = F_p[x]/(orbit factor)):
  * base point (h, s = hS, a = hA, b, c) with b, c from G = 0, R = 0 (lane's exact R, G, n*); checked here:
    S0 = 0 on the graph point, rank J = 25 and rank [J | S1] = 25 (relative rank 25, i.e. a point of K0), and the
    pencil direction (V0, 1) = (d_b n* + t d_c n*, t R_c) / (t R_c) is in ker [J | S1];
  * own choice of the 26 solved unknowns (25 of the V_i and c, by Gaussian elimination on the order-two
    coefficient matrix) and of the 26 solved rows; the free variables are h, s, a, b, zeta = V_ell, g;
  * for each free direction d, the curve g = eps, free = w0 + eps d, solved u = u0 + eps u1 + eps^2 u2 with
    u1, u2 from the chosen rows (Newton, two steps), x(eps) = F(base(eps)) + eps V(eps), all 34 rows of S expanded
    to order eps^3 by an own monomial evaluator; [eps^2] S must vanish in all rows (E = 0 at the boundary point),
    and [eps^3] S on the 8 other rows is dE . (e_g + d).
Prints the rank of the 8 x 6 matrix dE (6 = the lane's claim).
Usage (from the repository root, lane copy with the lane's scratch caches):
  swarm/sw run X48 ref_k0_newton.py <lane copy dir> [orbit indices]"""
import sys, pickle
from pathlib import Path

lane = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(lane)]
from flint import fmpz_mod_poly_ctx, fq_default_ctx
from qslib import msolve
from i105_exact import P, FREE, Laurent, SCRATCH, data
from i105_k0_chart import chart
from i105_order2 import load_normal

which = [int(a) for a in sys.argv[2:]] or None
N = 3  # series order

# ---------------------------------------------------------------- own arithmetic
def nz(x):
    return not (x == 0 if isinstance(x, int) else x.is_zero())

def smul(a, b, F0):
    return [sum((a[i] * b[k - i] for i in range(k + 1)), F0) for k in range(N + 1)]

def sinv(a, F0):
    b0 = a[0] ** -1
    b = [b0]
    for k in range(1, N + 1):
        b.append(-b0 * sum((a[j] * b[k - j] for j in range(1, k + 1)), F0))
    return b

def terms_of(poly, nvars):
    out = []
    for e, c in poly.to_dict().items():
        ci = int(c.p) * pow(int(c.q), -1, P) % P if hasattr(c, 'p') else int(c) % P
        if ci:
            out.append((ci, tuple((i, k) for i, k in enumerate(e) if k)))
    return out

def evaluate(termlists, vals, F0):
    """vals: one series (list of N+1 field elements) per variable."""
    cache = {}
    def power(i, k):
        key = (i, k)
        if key not in cache:
            cache[key] = vals[i] if k == 1 else smul(power(i, k - 1), vals[i], F0)
        return cache[key]
    out = []
    for terms in termlists:
        acc = [F0] * (N + 1)
        for c, mon in terms:
            t = None
            for i, k in mon:
                p = power(i, k)
                t = p if t is None else smul(t, p, F0)
            if t is None:
                acc[0] += c
            else:
                for j in range(N + 1):
                    if nz(t[j]):
                        acc[j] += c * t[j]
        out.append(acc)
    return out

def rank_and_pivots(rows, ncols, F0):
    rows = [r[:] for r in rows]
    piv_rows, piv_cols = [], []
    used = set()
    for col in range(ncols):
        r = next((i for i in range(len(rows)) if i not in used and nz(rows[i][col])), None)
        if r is None:
            continue
        used.add(r)
        piv_rows.append(r); piv_cols.append(col)
        inv = rows[r][col] ** -1
        rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and nz(rows[i][col]):
                f = rows[i][col]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
    return len(piv_rows), piv_rows, piv_cols

def solve(A, b, F0):
    """A square invertible (list of rows), b vector."""
    n = len(A)
    M = [A[i][:] + [b[i]] for i in range(n)]
    for col in range(n):
        r = next(i for i in range(col, n) if nz(M[i][col]))
        M[col], M[r] = M[r], M[col]
        inv = M[col][col] ** -1
        M[col] = [x * inv for x in M[col]]
        for i in range(n):
            if i != col and nz(M[i][col]):
                f = M[i][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[col])]
    return [M[i][n] for i in range(n)]

# ---------------------------------------------------------------- data from the lane (exact objects)
src, _, rows, *_ = data()
X = list(src.names())
row_terms = [terms_of(f, len(X)) for f in rows]
root, R, n, normal, cols, top, den, fs, G = chart(P)
names, graph, *_ = load_normal(root)
assert list(names) == X
LN = list(root.names)          # ph ps ih is e3_1 e5_1 e6_4
graph_terms = [terms_of(f, len(LN)) for f in graph]
jb, jc = LN.index('e5_1'), LN.index('e6_4')
path = SCRATCH / 'i105_K0Q_centres.ms'
answer = msolve.read_answer(path.with_suffix('.ms.out'), mode='solve')
parsed = msolve.parse_input(path.read_text())
orbits = msolve.galois_orbits(answer.parametrization(), check=parsed.polys, variables=parsed.variables)
print('orbits', [o.degree for o in orbits], flush=True)
ix = {nm: i for i, nm in enumerate(X)}
nidx = [ix[nm] for nm in normal]
gi = ix['pg']

for oi, orbit in enumerate(orbits):
    if which is not None and oi not in which:
        continue
    Fq = fq_default_ctx(modulus=fmpz_mod_poly_ctx(P)(list(orbit.factor)))
    F0, F1 = Fq(0), Fq(1)
    co = {k: Fq(list(v)) for k, v in orbit.coordinates.items()}
    h, S, A, t = co['hh'], co['ps'], co['e3_1'], co['e5_1']
    s, a = h * S, h * A
    def at(poly, vals):  # scalar evaluation of a Laurent poly
        return evaluate([terms_of(poly, len(LN))], [[v] + [F0] * N for v in vals], F0)[0][0]
    base = [h, s, h ** -1, s ** -1, a, F0, F0]
    base[jc] = at(top, base) * at(den, base) ** -1
    Gb = G.derivative(jb)
    b0 = base[:]; b0[jb] = F0
    base[jb] = -at(G, b0) * at(Gb, b0) ** -1
    assert not nz(at(R, base)) and not any(nz(at(f, base)) for f in n), 'not on K0'
    Rc = at(R.derivative(jc), base)
    nb = [at(f.derivative(jb), base) for f in n]
    nc = [at(f.derivative(jc), base) for f in n]
    V0 = [(x + t * y) * (t * Rc) ** -1 for x, y in zip(nb, nc)]
    # graph point and S0, J, S1
    def graph_at(bseries):
        return [v for v in evaluate(graph_terms, bseries, F0)]
    const = lambda v: [v] + [F0] * N
    X0 = [g[0] for g in graph_at([const(v) for v in base])]
    X0[gi] = F0
    s0 = evaluate(row_terms, [const(v) for v in X0], F0)
    assert not any(nz(r[0]) for r in s0), 'graph point not on S0'
    def first(i):
        vals = [const(v) for v in X0]
        vals[i] = [X0[i], F1] + [F0] * (N - 1)
        return [r[1] for r in evaluate(row_terms, vals, F0)]
    Jcols = [first(i) for i in nidx]
    S1 = first(gi)
    J = [[Jcols[j][r] for j in range(26)] for r in range(34)]
    C = [J[r] + [S1[r]] for r in range(34)]
    rJ = rank_and_pivots(J, 26, F0)[0]
    rC = rank_and_pivots(C, 27, F0)[0]
    kres = [sum((J[r][j] * V0[j] for j in range(26)), F0) + S1[r] for r in range(34)]
    print('orbit', oi, orbit.factor, 'rank J', rJ, 'rank [J|S1]', rC, '(V0,1) in kernel', not any(map(nz, kres)), flush=True)

    def curve(d, u1, u2, ell, order_rows=None):
        """d: dict over 'h','s','a','b','zeta'; u1,u2: dicts over normal index (not ell) and 'c'."""
        bser = []
        for k, v in enumerate(base[:2]):
            ser = [v, F1 if d.get('hs'[k]) else F0] + [F0] * (N - 1)
            bser.append(ser)
        bser += [sinv(bser[0], F0), sinv(bser[1], F0)]
        bser.append([base[4], F1 if d.get('a') else F0] + [F0] * (N - 1))
        bser.append([base[5], F1 if d.get('b') else F0] + [F0] * (N - 1))
        bser.append([base[6], u1.get('c', F0), u2.get('c', F0)] + [F0] * (N - 2))
        Fx = graph_at(bser)
        vals = [ser[:] for ser in Fx]
        for j, xi in enumerate(nidx):
            if j == ell:
                Vs = [V0[j], F1 if d.get('zeta') else F0, F0]
            else:
                Vs = [V0[j], u1.get(j, F0), u2.get(j, F0)]
            for k in range(3):          # x = F + eps V
                if k + 1 <= N:
                    vals[xi][k + 1] += Vs[k]
        vals[gi] = [F0, F1] + [F0] * (N - 1)
        return evaluate(row_terms, vals, F0)

    # order-two coefficient matrix B: columns V_j (= J_j) and c
    base_curve = curve({}, {}, {}, ell=-1)
    assert not any(nz(r[0]) or nz(r[1]) for r in base_curve)
    cc = curve({}, {'c': F1}, {}, ell=-1)
    ccol = [x[2] - y[2] for x, y in zip(cc, base_curve)]
    B = [[ccol[r]] + J[r] for r in range(34)]          # column 0 = c, then the 26 normal columns
    rB, prow, pcol = rank_and_pivots(B, 27, F0)
    assert rB == 26 and pcol[0] == 0, (rB, pcol[:3])
    ell = next(j for j in range(26) if j + 1 not in pcol)
    unknowns = ['c'] + [j for j in range(26) if j != ell]
    colidx = [0] + [j + 1 for j in range(26) if j != ell]
    chosen = sorted(prow)
    left = [r for r in range(34) if r not in chosen]
    Bc = [[B[r][k] for k in colidx] for r in chosen]
    print('  own chart: zeta = V_%s, solved rows' % normal[ell], chosen, 'left rows', left, flush=True)

    def dE(d):
        z1 = curve(d, {}, {}, ell)
        assert not any(nz(r[0]) or nz(r[1]) for r in z1)
        u1v = solve(Bc, [-z1[r][2] for r in chosen], F0)
        u1 = dict(zip(unknowns, u1v))
        z2 = curve(d, u1, {}, ell)
        assert not any(nz(r[2]) for r in z2), 'E does not vanish at the boundary point'
        u2v = solve(Bc, [-z2[r][3] for r in chosen], F0)
        u2 = dict(zip(unknowns, u2v))
        z3 = curve(d, u1, u2, ell)
        assert not any(nz(z3[r][3]) for r in chosen)
        return [z3[r][3] for r in left]

    eg = dE({})
    cols6 = [eg] + [[x - y for x, y in zip(dE({k: 1}), eg)] for k in ('h', 's', 'a', 'b', 'zeta')]
    M = [[cols6[j][i] for j in range(6)] for i in range(len(left))]
    r6, pr, _ = rank_and_pivots(M, 6, F0)
    print('  dE (8 x 6, columns g,h,s,a,b,zeta) rank', r6, 'rows', [left[i] for i in pr], flush=True)
