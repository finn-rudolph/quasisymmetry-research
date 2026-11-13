"""Circular leading cross-section A1 = A2 = 1: orders 2-4.  Run: swarm/sw run C1 swarm/C1/run_circ.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
import sympy as sp, pickle, time
from nae import *
t0 = time.time()
NUM = {A1: 1, A2: 1}
K1, K2 = sp.symbols("K1 K2", real=True)
kc = {k1: K1, k2: K2}
nae = NAE(4)
nae.X[1] = nae.X[1].subs(NUM)
nae.Lam0 = nae.Lam0.subs(NUM)

def build(n, subs):
    s = order_system(nae, n)
    s["rhs"] = s["rhs"].subs(kc).doit().subs(subs).applyfunc(sp.expand)
    s["A"] = s["A"].subs(kc).doit()
    rank, LN, conds = analyse(s)
    return s, conds

def gensol(s, extra, tag):
    """general solution of A x = rhs: particular + kernel with new free functions."""
    A, b = s["A"], s["rhs"].subs(extra)
    x = sp.Matrix(s["unk"])
    sol = sp.solve(list(A * x - b), s["unk"], dict=True)[0]
    free = [u for u in s["unk"] if u not in sol]
    return sol, free

subs = {}
s2, c2 = build(2, subs)
print("order-2 unknowns:", s2["unk"])
print("order-2 conds:", c2)
E = {str(c): c for c in s2["consts"]}
sc = sp.solve(c2, [E["E3c1"], E["E3s1"]], dict=True)[0]; subs.update(sc)
sol2, free2 = gensol(s2, sc, "f2")
print("order-2 free functions:", free2)
nae.X[2] = s2["Xn"].subs(sol2).applyfunc(sp.expand)
print("X2 =", nae.X[2].T)
s3, c3 = build(3, subs)
for c in c3:
    print("  cond3:", sp.factor(c))
pickle.dump(dict(s2=s2, sol2=sol2, free2=free2, s3=s3, c3=c3, X=nae.X, subs=subs), open(HERE + "circ3.pkl", "wb"))
print("time", time.time() - t0)

E.update({str(c): c for c in s3["consts"]})
sc3 = sp.solve(c3, [E["E4c0"], E["E4c2"], E["E4s2"]], dict=True)[0]; subs.update(sc3)
sol3, free3 = gensol(s3, sc3, "f3")
print("order-3 free functions:", free3)
nae.X[3] = s3["Xn"].subs(sol3).applyfunc(sp.expand)
print("X3 =", nae.X[3].T)
s4, c4 = build(4, subs)
for c in c4:
    print("  cond4:", sp.factor(c))
pickle.dump(dict(s4=s4, c4=c4, X=nae.X, subs=subs, free3=free3), open(HERE + "circ4.pkl", "wb"))
print("time", time.time() - t0)
