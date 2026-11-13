"""Orders 2-4 with symbolic eccentricity: A1 = a (symbol), A2 = 1 (WLOG by scaling lengths).
Reports resonances (values of a where A_n loses rank) and the order-4 conditions' w^2 and w' coefficients.
Run: SW_TIMEOUT=3000 swarm/sw run C1 swarm/C1/run4sym.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
import sympy as sp, pickle, time, itertools
from nae import *
t0 = time.time()
a = sp.Symbol("a", positive=True)
NUM = {A1: a, A2: 1}
K1, K2 = sp.symbols("K1 K2", real=True)
kc = {k1: K1, k2: K2}
nae = NAE(4)
nae.X[1] = nae.X[1].subs(NUM)
nae.Lam0 = nae.Lam0.subs(NUM)

def build(n, subs):
    s = order_system(nae, n)
    s["rhs"] = s["rhs"].subs(kc).doit().subs(subs).applyfunc(sp.expand)
    s["A"] = s["A"].subs(kc).doit().applyfunc(sp.factor)
    A = s["A"]
    rank = A.rank()
    # resonance polynomial: gcd of a sample of maximal minors
    g = None
    rows = list(range(A.shape[0]))
    import random
    random.seed(1)
    tried = 0
    while tried < 12:
        sel = sorted(random.sample(rows, A.shape[1]))
        d = sp.factor(A[sel, :].det())
        if d == 0:
            continue
        tried += 1
        g = d if g is None else sp.gcd(sp.numer(sp.together(g)), sp.numer(sp.together(d)))
    print(f"order {n}: unknowns {A.shape[1]}, eqs {A.shape[0]}, generic rank {rank}; resonance polynomial (gcd of minors):", sp.factor(g))
    LN = A.T.nullspace()
    conds = [sp.factor(sp.expand((v.T * s['rhs'])[0])) for v in LN]
    conds = [c for c in conds if c != 0]
    return s, conds

subs = {}
s2, c2 = build(2, subs)
E = {str(c): c for c in s2["consts"]}
sc = sp.solve(c2, [E["E3c1"], E["E3s1"]], dict=True)[0]; subs.update(sc)
sol2 = sp.solve(list(s2["A"] * sp.Matrix(s2["unk"]) - s2["rhs"].subs(sc)), s2["unk"], dict=True)[0]
nae.X[2] = s2["Xn"].subs(sol2).applyfunc(sp.factor)
s3, c3 = build(3, subs)
E.update({str(c): c for c in s3["consts"]})
sc3 = sp.solve(c3, [E["E4c0"], E["E4c2"]], dict=True)[0]; subs.update(sc3)
sol3 = sp.solve(list(s3["A"] * sp.Matrix(s3["unk"]) - s3["rhs"].subs(sc3)), s3["unk"], dict=True)[0]
nae.X[3] = s3["Xn"].subs(sol3).applyfunc(sp.factor)
print("orders 2,3 done", time.time() - t0, flush=True)
s4, c4 = build(4, subs)
W, Wp = sp.Symbol("W"), sp.Symbol("Wp")
rows = []
for c in c4:
    e = sp.expand(sp.numer(sp.together(c)).subs({sp.Derivative(w, ze): Wp, w: W}))
    cw2, cwp = sp.factor(e.coeff(W, 2).coeff(Wp, 0)), sp.factor(e.coeff(Wp, 1).coeff(W, 0))
    other = sp.expand(e - sp.expand(e.coeff(W, 2).coeff(Wp, 0)) * W**2 - sp.expand(e.coeff(Wp, 1).coeff(W, 0)) * Wp)
    print("cond4: w^2 coeff:", cw2, "| w' coeff:", cwp, "| rest has w:", other.has(W) or other.has(Wp))
    rows.append((cw2, cwp))
pickle.dump(dict(rows=rows, c4=c4, subs=subs), open(HERE + "order4sym.pkl", "wb"))
print("time", time.time() - t0)
