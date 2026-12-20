"""M297 referee. Is the expanded end system weighted homogeneous with n of nonzero weight (so n=1 is no restriction)?

usage: weights.py N rows mode    mode: 21 (no pairs) or all (all pairs as in two25.py 'all')
Collects exponent differences within every coefficient equation (Riccati and rows), with n*h-1 reduced, and prints
the space of weight vectors w with w.(m-m') = 0 for all monomials m,m' of one equation, with w(j)=w(T)=0 imposed."""
import sys
sys.path.insert(0, "swarm/M297/code")
from local import expand, PROF
from flint import fmpq_mpoly_ctx, fmpq_mat, fmpq

N = int(sys.argv[1]); ROWS = sys.argv[2]; mode = sys.argv[3]
AMPS = ["lam", "O", "be", "ga", "al", "alo", "F3", "F3o"] if mode == "all" else []
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"] + AMPS
vars_ = ["j", "T", "n", "h"] + PROF + unk
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
j, n = G["j"], G["n"]
z = R.constant(0)
pairs = {}
if mode == "all":
    be, ga, al, alo, F3, F3o = [G[v] for v in AMPS[2:]]
    pairs = {"a": (1, [j * n * G["lam"], z, j * n * G["O"]]), "b": (1, [-n * G["lam"], z, n * G["O"]]),
             "c": (2, [j * be, z, z, z, j * ga]), "d": (2, [-be, z, z, z, ga]),
             "a3": (1, [j * al, z, j * alo]), "b3": (1, [-al, z, alo]),
             "c3": (3, [j * F3, z, z, z, z, z, j * F3o]), "d3": (3, [-F3, z, z, z, z, z, F3o])}
S, eqs = expand(R, G, N, rows=ROWS, pairs=pairs, verbose=False)
nv = len(vars_)
# constraints: w(j)=0, w(T)=0, w(h)=-w(n)
rows = []
def unitrow(i, c=1):
    r = [0] * nv; r[i] = c; return r
rows.append(unitrow(0))
if len(sys.argv) <= 4: rows.append(unitrow(1))
r = [0] * nv; r[2] = 1; r[3] = 1; rows.append(r)
basis = fmpq_mat(rows)
count = 0
for name, ser in eqs.items():
    for m, c in enumerate(ser):
        if not c:
            continue
        exps = [list(map(int, e)) for e in c.to_dict().keys()]
        e0 = exps[0]
        new = [[a - b for a, b in zip(e, e0)] for e in exps[1:]]
        # reduce: append and rref, keep nonzero rows
        for k in range(0, len(new), 200):
            M = fmpq_mat(basis.tolist() + new[k:k + 200])
            Rr, rank = M.rref()
            basis = fmpq_mat([Rr.tolist()[i] for i in range(rank)])
        count += 1
rank = basis.nrows()
print("equations", count, "variables", nv, "rank of constraints", rank, "weight space dim", nv - rank)
# nullspace
import sympy as sp
ns = sp.Matrix([[sp.Rational(str(x)) for x in row] for row in basis.tolist()]).nullspace()
vecs = [list(v) for v in ns]
for v in vecs:
    print({vars_[i]: str(v[i]) for i in range(nv) if v[i] != 0})
print("n has nonzero weight in some vector:", any(v[2] != 0 for v in vecs))
