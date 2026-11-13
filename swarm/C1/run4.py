"""Orders 2-4 of the zero-field-axis weak-QS near-axis expansion with numeric A1, A2.
Run: swarm/sw run C1 swarm/C1/run4.py [A1 A2]"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
import sympy as sp, pickle, time, sys
import nae as M
from nae import *
t0 = time.time()
a1 = sp.Rational(sys.argv[1]) if len(sys.argv) > 1 else sp.Integer(2)
a2 = sp.Rational(sys.argv[2]) if len(sys.argv) > 2 else sp.Integer(1)
NUM = {A1: a1, A2: a2}
K1, K2 = sp.symbols("K1 K2", real=True)
kc = {k1: K1, k2: K2}
nae = NAE(4)
nae.X[1] = nae.X[1].subs(NUM)
nae.Lam0 = nae.Lam0.subs(NUM)

def solve_order(n, extra_subs):
    s = order_system(nae, n)
    s["rhs"] = s["rhs"].subs(kc).doit().subs(extra_subs).applyfunc(sp.expand)
    s["A"] = s["A"].subs(kc).doit()
    rank, LN, conds = analyse(s)
    return s, conds

subs_all = {}
s2, c2 = solve_order(2, subs_all)
E = {str(c): c for c in s2["consts"]}
sc = sp.solve(c2, [E["E3c1"], E["E3s1"]], dict=True)[0]
subs_all.update(sc)
sol2 = sp.solve(list(s2["A"] * sp.Matrix(s2["unk"]) - s2["rhs"].subs(sc)), s2["unk"], dict=True)[0]
nae.X[2] = s2["Xn"].subs(sol2).applyfunc(sp.expand)
print("X2 =", nae.X[2].T)

s3, c3 = solve_order(3, subs_all)
print("order-3 conditions:", [sp.factor(c) for c in c3])
E.update({str(c): c for c in s3["consts"]})
sc3 = sp.solve(c3, [E["E4c0"], E["E4c2"]], dict=True)[0]
subs_all.update(sc3)
sol3 = sp.solve(list(s3["A"] * sp.Matrix(s3["unk"]) - s3["rhs"].subs(sc3)), s3["unk"], dict=True)[0]
nae.X[3] = s3["Xn"].subs(sol3).applyfunc(sp.expand)
print("X3 tangential comp =", sp.factor(nae.X[3][2]))
print("X3 depends on w in-plane:", nae.X[3][0].has(w), nae.X[3][1].has(w), "| on w':", nae.X[3].has(sp.Derivative(w, ze)))
print("time", time.time() - t0)

s4, c4 = solve_order(4, subs_all)
print("labels 4:", s4["labels"])
for c in c4:
    print("  cond4:", sp.factor(c))
pickle.dump(dict(NUM=NUM, X=nae.X, subs_all=subs_all, c4=c4, s4=s4), open(HERE + f"order4_{a1}_{a2}.pkl".replace("/", "o"), "wb"))
print("time", time.time() - t0)
