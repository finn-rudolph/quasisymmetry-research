"""Order 4 at the eccentricity a^2 = 5 (A1 = sqrt 5, A2 = 1), where run4sym.py's elimination of E3c1 degenerates:
here E3c3 (and E3s1) are eliminated at order 2 instead. Prints the rank of the map
(K1,K2,E3c1,E3s3) -> coefficients of w^2 and w' in the four order-4 conditions.
Run: swarm/sw run C1 swarm/C1/run4_r5.py"""
import sympy as sp, time
from nae import *
t0 = time.time()
NUM = {A1: sp.sqrt(5), A2: 1}
K1, K2 = sp.symbols("K1 K2", real=True)
kc = {k1: K1, k2: K2}
nae = NAE(4)
nae.X[1] = nae.X[1].subs(NUM)
nae.Lam0 = nae.Lam0.subs(NUM)
rs = lambda e: sp.radsimp(sp.expand(e))

def build(n, subs):
    s = order_system(nae, n)
    b = s["rhs"].subs(kc).doit().subs(subs).applyfunc(rs)
    A = s["A"].subs(kc).doit().applyfunc(rs)
    rank = A.rank(simplify=True)
    LN = A.T.nullspace(simplify=True)
    conds = [rs((v.T * b)[0]) for v in LN]
    conds = [c for c in conds if sp.simplify(c) != 0]
    print(f"order {n}: unknowns {A.shape[1]}, eqs {A.shape[0]}, rank {rank}, conditions {len(conds)} [{time.time()-t0:.0f}s]", flush=True)
    return s, A, b, conds

subs = {}
s2, A, b, c2 = build(2, subs)
print("  order-2 conditions:", [sp.factor(c) for c in c2])
E = {str(c): c for c in s2["consts"]}
sc = sp.solve(c2, [E["E3c3"], E["E3s1"]], dict=True)[0]; subs.update(sc)
print("  eliminated:", sc)
sol = sp.solve(list(A * sp.Matrix(s2["unk"]) - b.subs(sc)), s2["unk"], dict=True)[0]
nae.X[2] = s2["Xn"].subs(sol).applyfunc(rs)
s3, A, b, c3 = build(3, subs)
E.update({str(c): c for c in s3["consts"]})
sc3 = sp.solve(c3, [E["E4c0"], E["E4c2"]], dict=True)[0]; subs.update(sc3)
sol = sp.solve(list(A * sp.Matrix(s3["unk"]) - b.subs(sc3)), s3["unk"], dict=True)[0]
nae.X[3] = s3["Xn"].subs(sol).applyfunc(rs)
s4, A, b, c4 = build(4, subs)
W, Wp = sp.symbols("W Wp")
v = [K1, K2, E["E3c1"], E["E3s3"]]
rows = []
for c in c4:
    e = sp.expand(c.subs({sp.Derivative(w, ze): Wp, w: W}))
    P = sp.Poly(e, W, Wp)
    assert all(m in ((2, 0), (0, 1), (0, 0)) for m in P.monoms())
    for mon in (W**2, Wp):
        co = sp.expand(P.coeff_monomial(mon))
        rows.append([sp.radsimp(co.coeff(x)) for x in v])
        assert sp.simplify(co - sum(q * x for q, x in zip(rows[-1], v))) == 0
        print("   coeff of", mon, ":", sp.factor(sp.radsimp(co)))
M = sp.Matrix(rows)
print("a^2 = 5: rank of 8x4 coefficient matrix:", M.rank(simplify=True), " time", round(time.time() - t0))
