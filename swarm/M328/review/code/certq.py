"""M328 referee. Digits of the degree-D Macaulay certificate of the five jet-chart curves at rational g0, exactly over Q.
Same row set S and column set C as certdeg.py (chosen mod p at a random g).  Solves x^T A_{S,C}(g0) = e_const^T over Q,
checks the identity sum x_s m_s f_s(g0) = 1 exactly, and prints the size of x (max digits of numerators/denominators).
usage: certq.py bJ_pickle labels D g0(a/b) [g0 ...]"""
import sys, pickle, itertools, random
from flint import nmod_mat, fmpq_mat, fmpq
d = pickle.load(open(sys.argv[1], "rb")); labs = sys.argv[2].split(","); D = int(sys.argv[3]); P = 65537
names = d["vars"]
curves = []
for lab, qd in d["res"]:
    if lab not in labs:
        continue
    co = {}
    for m, (c1, c2) in qd.items():
        e = dict(zip(names, m))
        co.setdefault((e["mu"], e["b"], e["J"]), []).append((e["g"], fmpq(c1, c2)))
    curves.append((lab, co))
monos = [k for k in itertools.product(range(D + 1), repeat=3) if sum(k) <= D]
idx = {k: i for i, k in enumerate(monos)}
rowspec = [(ci, m) for ci, (lab, f) in enumerate(curves) for m in monos if sum(m) + max(sum(k) for k in f) <= D]


def vals_at(g0, mod=None):
    out = []
    for _, f in curves:
        if mod:
            out.append({k: sum(int(c.p) * pow(int(c.q), -1, mod) * pow(g0, e, mod) for e, c in v) % mod for k, v in f.items()})
        else:
            out.append({k: sum((c * g0 ** e for e, c in v), fmpq(0)) for k, v in f.items()})
    return out


def build(vals, rows, cols, mat):
    cpos = {c: j for j, c in enumerate(cols)}
    M = mat(len(rows), len(cols), *([P] if mat is nmod_mat else []))
    for i, r in enumerate(rows):
        ci, m = rowspec[r]
        for k, v in vals[ci].items():
            j = cpos.get(idx[tuple(x + y for x, y in zip(k, m))])
            if j is not None and v:
                M[i, j] = v
    return M


gr = random.Random(5).randrange(2, P)
A = build(vals_at(gr, P), range(len(rowspec)), list(range(len(monos))), nmod_mat)
At = A.transpose(); R_, rk = At.rref()
S = [next(j for j in range(At.ncols()) if int(R_[i, j])) for i in range(rk)]
AS = build(vals_at(gr, P), S, list(range(len(monos))), nmod_mat)
R2, rk2 = AS.rref()
C = [next(j for j in range(AS.ncols()) if int(R2[i, j])) for i in range(rk2)]
const = idx[(0, 0, 0)]
print(f"D={D}: |S|={len(S)}, |C|={len(C)}, constant in C: {const in C}")
for gs in sys.argv[4:]:
    a, b = map(int, gs.split("/")); g0 = fmpq(a, b)
    vals = vals_at(g0)
    M = build(vals, S, C, fmpq_mat)
    e = fmpq_mat(len(C), 1, [1 if c == const else 0 for c in C])
    x = M.transpose().solve(e)
    xs = [x[i, 0] for i in range(len(S))]
    # exact check of the identity on all columns
    Mfull = build(vals, S, list(range(len(monos))), fmpq_mat)
    ok = all(sum((xs[i] * Mfull[i, j] for i in range(len(S))), fmpq(0)) == (1 if j == const else 0) for j in range(len(monos)))
    nd = max(len(str(abs(int(v.p)))) for v in xs if v != 0); dd = max(len(str(int(v.q))) for v in xs)
    print(f"g0={gs}: identity exact: {ok}; max digits numerator {nd}, denominator {dd}")
