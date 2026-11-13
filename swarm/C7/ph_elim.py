"""Perfectly harmonic functions in R^3: elimination along the e3-chain (see ph_frame.py, ph_chain.py).

Invariants y = (k, b1, b2, p, q, r), k != 0, beta = b1 + i b2 != 0.  Put  conj(beta) (p + i q) = P + i Q.
C3 is linear in Q, C4 = e3(C3) is then linear in P, and C5, C6, C7 become rational functions of (k, b1, b2, r)
alone.  All are homogeneous (dilation), so k = 1 can be taken.  The script computes the common zeros.

Run: swarm/sw run C7 swarm/C7/ph_elim.py
"""
import pickle
import sympy as sp

k, b1, b2, p, q, r, P, Q = sp.symbols("k b1 b2 p q r P Q")
Y = (k, b1, b2, p, q, r)
chain = [sp.sympify(c, locals=dict(k=k, b1=b1, b2=b2, p=p, q=q, r=r)) for c in pickle.load(open("swarm/C7/ph_chain.pkl", "rb"))]
N = b1**2 + b2**2
sub_pq = {p: (b1 * P - b2 * Q) / N, q: (b2 * P + b1 * Q) / N}


def num(e):
    return sp.factor(sp.numer(sp.together(e)))


if __name__ == "__main__":
    c3 = sp.together(chain[0].subs(sub_pq))
    Qsol = sp.solve(c3, Q)
    assert len(Qsol) == 1
    Qsol = sp.factor(Qsol[0])
    print("Q =", Qsol)
    c4 = sp.together(chain[1].subs(sub_pq).subs(Q, Qsol))
    n4 = sp.expand(sp.numer(c4))
    print("C4 numerator: degree in P =", sp.degree(n4, P))
    coefP = sp.factor(n4.coeff(P, 1))
    rest = sp.factor(n4.coeff(P, 0))
    print("  coefficient of P:", coefP)
    Psol = sp.factor(-rest / coefP)
    print("P =", Psol)
    red = []
    for j in (2, 3, 4):
        e = chain[j].subs(sub_pq).subs(Q, Qsol).subs(P, Psol)
        e = num(e)
        red.append(e)
        print(f"C{j + 3} reduced:", sp.factor_list(e)[1].__len__(), "factors; degrees",
              [(sp.Poly(f, k, b1, b2, r).total_degree(), m) for f, m in sp.factor_list(e)[1]], flush=True)
    pickle.dump(dict(Q=str(Qsol), P=str(Psol), coefP=str(coefP), red=[str(e) for e in red]),
                open("swarm/C7/ph_elim.pkl", "wb"))
    for j, e in enumerate(red):
        print(f"--- C{j + 5} factors:")
        for f, m in sp.factor_list(e)[1]:
            s = str(f)
            print("   mult", m, ":", s if len(s) < 400 else s[:400] + " ...")
