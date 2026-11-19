"""M44 corner: explicit Nullstellensatz certificate over Q for an extremum system, by linear algebra, with an exact
check that does not depend on any Groebner engine.

System: the parity-split extremum polynomials E_i of sing_split.py (case A: y != 0, variables Y = y^2, P1, mu, kappa,
a2, c2, P2; case B: y = 0).  Homogenise with h.  Find homogeneous c_i with  sum_i c_i E_i^h = h^D  (then, at h = 1,
sum_i c_i(1, .) E_i = 1: the ideal is the unit ideal over Q).
Method: Macaulay matrix in degree D; pivot columns and rows modulo a 62-bit prime; exact solve of the square
subsystem (python-flint fmpz_mat.solve); exact verification with fmpq_mpoly; the certificate is written to
runs/cert_<mode>_<case>_K<K>_D<D>.pkl (cofactors as {exponents: "num/den"}) and re-verified from the file.
usage: cert_la.py min|max A|B K D
"""
import sys, pickle, time, itertools, os
sys.set_int_max_str_digits(0)
import sympy as sp
from flint import fmpz_mpoly_ctx, fmpq_mpoly_ctx, Ordering, nmod_mat, fmpz_mat, fmpq, fmpz

mode, case, K, D = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
t0 = time.time()
d = pickle.load(open('swarm/M44/corner/gy.pkl', 'rb'))
Rt = sp.sympify(d['Rt'])
names = ['g', 'g1', 'g2', 'y', 'P1', 'mu', 'kappa', 'a2', 'c2', 'P2']
ctx = fmpz_mpoly_ctx.get(names, Ordering.degrevlex)
gens = dict(zip(names, ctx.gens()))
P = sp.Poly(sp.expand(Rt), *[sp.Symbol(n) for n in names])
R = ctx.from_dict({tuple(m): int(c) for m, c in zip(P.monoms(), P.coeffs())})
g, g1, g2, y, P1, mu, kap = [gens[n] for n in names[:7]]
comp = [4 * g ** 2 * g1, 4 * g ** 2 * g2, 4 * (-2 * g2 * y - g1 ** 3 + 2 * P1 * g ** 4 * g1 + 2 * mu * g1),
        g ** 2 * (2 * g * g2 + 6 * g1 ** 2 + P1 * g ** 4 - 4 * kap)]
E = [R]
for k in range(K):
    E.append(sum(E[-1].derivative(i) * comp[i] for i in range(4)))
sg = 1 if mode == 'min' else -1
keep = (['Y'] if case == 'A' else []) + names[4:]
nv = len(keep) + 1                                  # with h (first variable)
polys = []                                          # homogenised: {exponents incl. h: int}
for k, e in enumerate(E):
    dd = {}
    for m, c in e.to_dict().items():
        m = [int(x) for x in m]
        if m[1] != 0:
            continue
        val = int(c) * sg ** m[2]
        ey = m[3]
        if case == 'B':
            if ey != 0:
                continue
            key = tuple(m[4:])
        else:
            key = (ey // 2,) + tuple(m[4:])
        dd[key] = dd.get(key, 0) + val
    dd = {k_: v for k_, v in dd.items() if v != 0}
    if not dd:
        continue
    deg = max(sum(k_) for k_ in dd)
    polys.append((deg, {(deg - sum(k_),) + k_: v for k_, v in dd.items()}))
print(f'{mode} case {case} K={K}: {len(polys)} generators, degrees {[p[0] for p in polys]}; D = {D}', flush=True)


def monomials(nvars, deg):
    out = []
    for cuts in itertools.combinations(range(deg + nvars - 1), nvars - 1):
        prev = -1; ex = []
        for c in cuts:
            ex.append(c - prev - 1); prev = c
        ex.append(deg + nvars - 2 - prev)
        out.append(tuple(ex))
    return out


rows = {m: i for i, m in enumerate(monomials(nv, D))}
cols = []
for i, (deg, pd) in enumerate(polys):
    if deg <= D:
        for m in monomials(nv, D - deg):
            cols.append((i, m))
print(f'Macaulay matrix: {len(rows)} rows x {len(cols)} columns', flush=True)
entries = {}                                        # column -> {row: value}
for j, (i, m) in enumerate(cols):
    col = {}
    for km, v in polys[i][1].items():
        r_ = rows[tuple(a + b for a, b in zip(km, m))]
        col[r_] = col.get(r_, 0) + v
    entries[j] = col
p = 4611686018427387847                              # prime < 2^62
target = rows[(D,) + (0,) * (nv - 1)]
# pivot columns: rref of A^T has pivots at independent ROWS of A^T = columns of A ... do it in two steps
At = nmod_mat(len(cols), len(rows), p)
for j, col in entries.items():
    for r_, v in col.items():
        At[j, r_] = v % p
Rr, rank = At.rref()
print(f'rank mod p = {rank}, t={time.time() - t0:.0f}s', flush=True)
# pivot positions of rref(A^T) = independent rows of A (row indices of A)
prow = []
for i in range(rank):
    for c in range(len(rows)):
        if Rr[i, c] != 0:
            prow.append(c); break
# independent columns of A: rref of A restricted to prow rows
Asub = nmod_mat(len(prow), len(cols), p)
pr_index = {r_: i for i, r_ in enumerate(prow)}
for j, col in entries.items():
    for r_, v in col.items():
        if r_ in pr_index:
            Asub[pr_index[r_], j] = v % p
R2, rank2 = Asub.rref()
assert rank2 == rank
pcol = []
for i in range(rank):
    for c in range(len(cols)):
        if R2[i, c] != 0:
            pcol.append(c); break
print(f'square subsystem {rank} x {rank}; target row h^{D} is a pivot row: {target in pr_index}', flush=True)
# exact solve of A[prow, pcol] c = e[prow]; then full verification of all rows
pc_index = {c: i for i, c in enumerate(pcol)}
S = fmpz_mat(rank, rank)
for c in pcol:
    for r_, v in entries[c].items():
        if r_ in pr_index:
            S[pr_index[r_], pc_index[c]] = v
b = fmpz_mat(rank, 1)
if target in pr_index:
    b[pr_index[target], 0] = 1
X = S.solve(b)                                       # fmpq_mat (exact)
print(f'exact solve done, t={time.time() - t0:.0f}s', flush=True)
names_h = ['h'] + keep
qctx = fmpq_mpoly_ctx.get(names_h, Ordering.degrevlex)
cof = [dict() for _ in polys]
for c in pcol:
    val = X[pc_index[c], 0]
    if val != 0:
        i, m = cols[c]
        cof[i][m] = val


def verify(cof_dicts):
    tot = qctx.from_dict({})
    for (deg, pd), cd in zip(polys, cof_dicts):
        if cd:
            tot += qctx.from_dict({k_: fmpq(v) for k_, v in pd.items()}) * qctx.from_dict(cd)
    return tot == qctx.from_dict({(D,) + (0,) * (nv - 1): fmpq(1)})


ok = verify(cof)
nterms = sum(len(c) for c in cof)
height = max((max(len(str(v.p)), len(str(v.q))) for c in cof for v in c.values()), default=0)
print(f'certificate: sum c_i E_i^h = h^{D}: {ok}; {nterms} cofactor terms, largest numerator/denominator {height} digits', flush=True)
os.makedirs('swarm/M44/corner/runs', exist_ok=True)
out = f'swarm/M44/corner/runs/cert_{mode}_{case}_K{K}_D{D}.pkl'
pickle.dump(dict(mode=mode, case=case, K=K, D=D, variables=names_h,
                 cofactors=[{k_: f'{v.p}/{v.q}' for k_, v in c.items()} for c in cof]), open(out, 'wb'))
dd = pickle.load(open(out, 'rb'))
cof2 = [{k_: fmpq(fmpz(int(s.split('/')[0])), fmpz(int(s.split('/')[1]))) for k_, s in c.items()} for c in dd['cofactors']]
print('re-verified from file', out, ':', verify(cof2), f'({os.path.getsize(out) / 1e6:.2f} MB), t={time.time() - t0:.0f}s')
