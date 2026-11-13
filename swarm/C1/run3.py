"""Order 2 and 3 of the zero-field-axis weak-QS near-axis expansion. Run: swarm/sw run C1 swarm/C1/run3.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
import sympy as sp, pickle, time
from nae import *
t0 = time.time()
K1, K2 = sp.symbols("K1 K2", real=True)
nae = NAE(3)
s2 = order_system(nae, 2)
rank, LN, conds = analyse(s2)
print("order 2 conditions:", conds)
# impose k1 = K1, k2 = K2 constants: solve conditions for two of the E3 constants
E3 = {str(c): c for c in s2["consts"]}
sol_c = sp.solve([c.subs({k1: K1, k2: K2}) for c in conds], [E3["E3c1"], E3["E3s1"]], dict=True)[0]
print("E3c1, E3s1 =", sol_c)
kc = {k1: K1, k2: K2}
A = s2["A"]; b = s2["rhs"].subs(kc).doit().subs(sol_c)
sol2 = sp.solve(list(A * sp.Matrix(s2["unk"]) - b), s2["unk"], dict=True)[0]
X2 = s2["Xn"].subs(sol2).applyfunc(sp.simplify)
print("X2 =", X2.T)
nae.X[2] = X2
# order 3
nae_k = nae
import nae as naemod
# make D use constants: substitute after building
s3 = order_system(nae, 3)
s3["rhs"] = s3["rhs"].subs(kc).doit().subs(sol_c).applyfunc(sp.expand)
s3["A"] = s3["A"].subs(kc).doit()
print("labels 3:", s3["labels"])
rank, LN, conds3 = analyse(s3)
for c in conds3:
    print("  cond3:", sp.factor(c))
pickle.dump(dict(s2=s2, sol2=sol2, sol_c=sol_c, X2=X2, s3=s3, conds3=conds3), open(HERE + "order3.pkl", "wb"))
print("time", time.time() - t0)
