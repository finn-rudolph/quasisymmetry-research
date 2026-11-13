"""Orders 2-4, weak-QS closed-line class, symbolic eccentricity: A1 = a (symbol), A2 = 1 (WLOG by scaling).
Prints the coefficients of w^2 and w' in the four order-4 solvability conditions as functions of a.
Run: SW_TIMEOUT=3000 swarm/sw run C1 swarm/C1/run4sym.py > swarm/C1/run4sym.txt"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
import sympy as sp, pickle, time
from nae import *
t0 = time.time()
a = sp.Symbol("a", positive=True)
NUM = {A1: a, A2: 1}
K1, K2 = sp.symbols("K1 K2", real=True)
kc = {k1: K1, k2: K2}
nae = NAE(4)
nae.X[1] = nae.X[1].subs(NUM)
nae.Lam0 = nae.Lam0.subs(NUM)
canc = lambda e: sp.cancel(sp.together(e))


def build(n, subs):
    s = order_system(nae, n)
    A = s["A"].subs(kc).doit().applyfunc(canc)
    b = s["rhs"].subs(kc).doit().subs(subs).applyfunc(canc)
    keep = [i for i in range(A.shape[0]) if any(A[i, j] != 0 for j in range(A.shape[1])) or b[i] != 0]
    A, b = A[keep, :], b[keep, :]
    # independent rows from a numeric instance
    An = A.subs(a, sp.Rational(7, 3))
    sel = []
    for i in range(A.shape[0]):
        if An[sel + [i], :].rank() == len(sel) + 1:
            sel.append(i)
        if len(sel) == A.shape[1]:
            break
    assert len(sel) == A.shape[1], f"order {n}: generic rank {len(sel)} < {A.shape[1]} unknowns"
    rest = [i for i in range(A.shape[0]) if i not in sel]
    Ainv = A[sel, :].inv()
    detsel = sp.factor(A[sel, :].det())
    # solvability conditions: rows 'rest' must be consistent: A_rest Ainv b_sel - b_rest = 0
    conds = [sp.factor(canc((A[rest, :] * Ainv * b[sel, :] - b[rest, :])[i])) for i in range(len(rest))]
    conds = [c for c in conds if c != 0]
    print(f"order {n}: unknowns {A.shape[1]}, eqs {A.shape[0]}, rank {len(sel)}, det of selected block {detsel}, "
          f"conditions {len(conds)}  [{time.time() - t0:.0f}s]", flush=True)
    return dict(A=A, b=b, sel=sel, Ainv=Ainv, unk=s["unk"], Xn=s["Xn"], consts=s["consts"]), conds


def solve_with(s, extra):
    x = (s["Ainv"] * s["b"][s["sel"], :].subs(extra)).applyfunc(canc)
    return dict(zip(s["unk"], x))


subs = {}
s2, c2 = build(2, subs)
E = {str(c): c for c in s2["consts"]}
sc = sp.solve(c2, [E["E3c1"], E["E3s1"]], dict=True)[0]; subs.update(sc)
nae.X[2] = s2["Xn"].subs(solve_with(s2, sc))
s3, c3 = build(3, subs)
print("  order-3 conditions:", c3, flush=True)
E.update({str(c): c for c in s3["consts"]})
sc3 = sp.solve(c3, [E["E4c0"], E["E4c2"]], dict=True)[0]; subs.update(sc3)
nae.X[3] = s3["Xn"].subs(solve_with(s3, sc3))
s4, c4 = build(4, subs)
W, Wp = sp.Symbol("W"), sp.Symbol("Wp")
rows = []
for c in c4:
    e = sp.expand(sp.numer(sp.together(c)).subs({sp.Derivative(w, ze): Wp, w: W}))
    P = sp.Poly(e, W, Wp)
    cw2, cwp = sp.factor(P.coeff_monomial(W**2)), sp.factor(P.coeff_monomial(Wp))
    others = [m for m in P.monoms() if m not in ((2, 0), (0, 1), (0, 0))]
    print("cond4: w^2 coeff:", cw2, "| w' coeff:", cwp, "| other monomials in (w,w'):", others, flush=True)
    rows.append((cw2, cwp))
pickle.dump(dict(rows=rows, c4=c4, subs=subs), open(HERE + "order4sym.pkl", "wb"))
print("time", time.time() - t0)
