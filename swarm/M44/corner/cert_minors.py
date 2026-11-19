"""M44 corner: exact emptiness over Q of an extremum system through the 4x4 minors of its coefficient matrix.

The parity-split extremum system (sing_split.py; case A: y != 0, variables Y = y^2, P1, mu, kappa; case B: y = 0,
variables P1, mu, kappa) is AFFINE in o = (a2, c2, P2):  E_j = M_j0(p) + M_j1 a2 + M_j2 c2 + M_j3 P2,  j = 1..n.
A common zero (p, o) puts (1, o) in the kernel of the n x 4 matrix M(p), so every 4x4 minor of M vanishes at p.
This script finds homogeneous cofactors c_S over Q with   sum_S c_S D_S^h = h^D   (D_S the minors, homogenised
with h): the minors have no common zero over Q-bar, hence the system has none.  The identity is verified exactly
with fmpq_mpoly (no Groebner engine involved) and again after reloading the stored certificate.
usage: cert_minors.py min|max A|B K [Dmax] [number of minors used, lexicographic order of row sets]
"""
import sys, pickle, time, itertools, os
sys.set_int_max_str_digits(0)
import sympy as sp
from flint import fmpz_mpoly_ctx, fmpq_mpoly_ctx, Ordering, nmod_mat, fmpz_mat, fmpq, fmpz

mode, case, K = sys.argv[1], sys.argv[2], int(sys.argv[3])
Dmax = int(sys.argv[4]) if len(sys.argv) > 4 else 30
NMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9          # use only the first NMIN minors (lexicographic)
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
pv = (['Y'] if case == 'A' else []) + ['P1', 'mu', 'kappa']
pctx = fmpz_mpoly_ctx.get(pv, Ordering.degrevlex)
rowsM = []                                           # each: 4 polynomials in pv (constant part, a2, c2, P2)
for k, e in enumerate(E):
    parts = [dict(), dict(), dict(), dict()]
    for m, c in e.to_dict().items():
        m = [int(x) for x in m]
        if m[1] != 0:
            continue
        val = int(c) * sg ** m[2]
        ey = m[3]
        assert ey % 2 == k % 2
        if case == 'B' and ey != 0:
            continue
        lin = m[7:]
        assert sum(lin) <= 1
        j = 0 if sum(lin) == 0 else 1 + lin.index(1)
        key = ((ey // 2,) if case == 'A' else ()) + tuple(m[4:7])
        parts[j][key] = parts[j].get(key, 0) + val
    if not any(any(v != 0 for v in p_.values()) for p_ in parts):
        continue
    rowsM.append([pctx.from_dict({k_: v for k_, v in p_.items() if v != 0}) for p_ in parts])
n = len(rowsM)
print(f'{mode} case {case} K={K}: matrix {n} x 4 in {pv}', flush=True)


def det4(rs):
    A = [rowsM[i] for i in rs]

    def det3(r, c):
        a = [[A[i][j] for j in c] for i in r]
        return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
                + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    tot = pctx.from_dict({})
    for j in range(4):
        cs = [c for c in range(4) if c != j]
        tot += (-1) ** j * A[0][j] * det3([1, 2, 3], cs)
    return tot


minors = []
for rs in itertools.combinations(range(n), 4):
    Dm = det4(rs)
    if len(Dm) > 0:
        minors.append((rs, Dm))
    if len(minors) >= NMIN:
        break
nv = len(pv) + 1
polys = []
for rs, Dm in minors:
    dd = {tuple(int(x) for x in m): int(c) for m, c in Dm.to_dict().items()}
    deg = max(sum(k_) for k_ in dd)
    polys.append((deg, {(deg - sum(k_),) + k_: v for k_, v in dd.items()}))
print(f'{len(polys)} non-zero 4x4 minors, degrees {min(p_[0] for p_ in polys)}..{max(p_[0] for p_ in polys)}, t={time.time() - t0:.0f}s',
      flush=True)


def monomials(nvars, deg):
    out = []
    for cuts in itertools.combinations(range(deg + nvars - 1), nvars - 1):
        prev = -1; ex = []
        for c in cuts:
            ex.append(c - prev - 1); prev = c
        ex.append(deg + nvars - 2 - prev)
        out.append(tuple(ex))
    return out


p = 4611686018427387847


def attempt(D):
    rows = {m: i for i, m in enumerate(monomials(nv, D))}
    cols = []
    for i, (deg, pd) in enumerate(polys):
        if deg <= D:
            for m in monomials(nv, D - deg):
                cols.append((i, m))
    entries = {}
    for j, (i, m) in enumerate(cols):
        col = {}
        for km, v in polys[i][1].items():
            r_ = rows[tuple(a + b for a, b in zip(km, m))]
            col[r_] = col.get(r_, 0) + v
        entries[j] = col
    target = rows[(D,) + (0,) * (nv - 1)]
    At = nmod_mat(len(cols), len(rows), p)
    for j, col in entries.items():
        for r_, v in col.items():
            At[j, r_] = v % p
    Rr, rank = At.rref()
    prow = []
    hit = False
    for i in range(rank):
        for c in range(len(rows)):
            if Rr[i, c] != 0:
                prow.append(c)
                if c == target:
                    hit = all(Rr[i, c2] == 0 for c2 in range(len(rows)) if c2 != c)
                break
    return hit, rows, cols, entries, target, prow, rank


for D in range(min(p_[0] for p_ in polys), Dmax + 1):
    hit, rows, cols, entries, target, prow, rank = attempt(D)
    print(f'  D={D}: {len(rows)} rows x {len(cols)} columns, rank {rank}, h^D in the span mod p: {hit}', flush=True)
    if hit:
        break
else:
    print('no certificate up to Dmax'); sys.exit(1)
pr_index = {r_: i for i, r_ in enumerate(prow)}
Asub = nmod_mat(len(prow), len(cols), p)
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
pc_index = {c: i for i, c in enumerate(pcol)}
S = fmpz_mat(rank, rank)
for c in pcol:
    for r_, v in entries[c].items():
        if r_ in pr_index:
            S[pr_index[r_], pc_index[c]] = v
b = fmpz_mat(rank, 1)
b[pr_index[target], 0] = 1
X = S.solve(b)
print(f'exact solve ({rank} x {rank}) done, t={time.time() - t0:.0f}s', flush=True)
names_h = ['h'] + pv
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
print(f'CERTIFICATE over Q: sum_S c_S D_S^h = h^{D}: {ok}; {sum(1 for c in cof if c)} minors used, {nterms} cofactor terms, '
      f'largest numerator/denominator {height} digits', flush=True)
out = f'swarm/M44/corner/runs/certminors_{mode}_{case}_K{K}_D{D}.pkl'
pickle.dump(dict(mode=mode, case=case, K=K, D=D, variables=names_h, minors=[rs for rs, _ in minors],
                 cofactors=[{k_: f'{v.p}/{v.q}' for k_, v in c.items()} for c in cof]), open(out, 'wb'))
dd = pickle.load(open(out, 'rb'))
cof2 = [{k_: fmpq(fmpz(int(s.split('/')[0])), fmpz(int(s.split('/')[1]))) for k_, s in c.items()} for c in dd['cofactors']]
print('re-verified from file', out, ':', verify(cof2), f'({os.path.getsize(out) / 1e6:.2f} MB), t={time.time() - t0:.0f}s')
