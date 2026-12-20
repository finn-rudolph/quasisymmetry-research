"""M328 brief. Jacobian rank of an elimpar residual at fixed (T, n), at random points mod p; and its monomials.

usage: rank.py pickle Tnum/Tden n"""
import sys, os, pickle, random
sys.path.insert(0, ".")
from flint import nmod_mpoly_ctx, nmod_mat
P = int(os.environ.get("QP", "65537"))
d = pickle.load(open(sys.argv[1], "rb"))
a, b = map(int, sys.argv[2].split("/")); Tv = a * pow(b, -1, P) % P; nv = int(sys.argv[3])
pv = d["pv"]
R = nmod_mpoly_ctx.get(pv, modulus=P)
G = dict(zip(pv, R.gens()))
polys = [eval(s.replace("^", "**"), {}, G) for _, s in d["res"]]
sub = {"T": R.constant(Tv), "n": R.constant(nv), "h": R.constant(pow(nv, -1, P))}
fix = [p.compose(*[sub.get(v, G[v]) for v in pv]) for p in polys]
used = [v for v in pv if any(p.degrees()[pv.index(v)] for p in fix)]
for (l, _), p in zip(d["res"], fix):
    mons = sorted({tuple(m[pv.index(v)] for v in used) for m in p.to_dict()})
    print(l, used, "monomials:", mons)
random.seed(1)
for trial in range(3):
    pt = [R.constant(random.randrange(P)) for _ in pv]
    J = [[int(p.derivative(v).compose(*pt).to_dict().get(tuple([0]*len(pv)), 0)) if p.derivative(v) != 0 else 0
          for v in used] for p in fix]
    M = nmod_mat(len(J), len(used), [x for row in J for x in row], P)
    print("Jacobian rank at a random point:", M.rank())
# kernel of the Jacobian at random points (is it constant, i.e. a linear change of the unknowns?)
for trial in range(3):
    pt = [R.constant(random.randrange(P)) for _ in pv]
    J = [[int(p.derivative(v).compose(*pt).to_dict().get(tuple([0]*len(pv)), 0)) if p.derivative(v) != 0 else 0
          for v in used] for p in fix]
    M = nmod_mat(len(J), len(used), [x for row in J for x in row], P)
    K, rr = M.nullspace()
    vecs = [[int(K[i, c]) for i in range(len(used))] for c in range(rr)]
    print("kernel basis (columns, unknowns %s):" % used, vecs)
