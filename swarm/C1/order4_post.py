"""Post-process order-4 conditions of run4.py for a numeric ellipse A1:A2: the conditions are
a_i w^2 + b_i w' = c_i; print the rank of the linear map (K1,K2,E3c3,E3s3) -> (a_1..a_4,b_1..b_4).
Rank 4 means: a non-constant periodic torsion w needs K1=K2=E3c3=E3s3=0 (straight axis).
Run: swarm/sw run C1 swarm/C1/order4_post.py 3 2"""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
import sympy as sp
from nae import w, ze
a1, a2 = sys.argv[1], sys.argv[2]
d = pickle.load(open(HERE + f"order4_{a1}_{a2}.pkl", "rb"))
W, Wp = sp.symbols("W Wp")
K1, K2 = sp.symbols("K1 K2", real=True)
E3c3, E3s3 = sp.Symbol("E3c3", real=True), sp.Symbol("E3s3", real=True)
v = [K1, K2, E3c3, E3s3]
rows = []
for c in d["c4"]:
    e = sp.expand(sp.numer(sp.together(c)).subs({sp.Derivative(w, ze): Wp, w: W}))
    P = sp.Poly(e, W, Wp)
    bad = [m for m in P.monoms() if m not in ((2, 0), (0, 1), (0, 0))]
    assert not bad, bad
    for mon in (W**2, Wp):
        co = sp.expand(P.coeff_monomial(mon))
        rows.append([co.coeff(x) for x in v])
        assert sp.expand(co - sum(r * x for r, x in zip(rows[-1], v))) == 0, "coefficient not linear"
M = sp.Matrix(rows)
print(f"A1:A2 = {a1}:{a2}: {len(d['c4'])} conditions, 8x4 coefficient matrix rank = {M.rank()}")
