"""Resonant vacuum quasisymmetry: classify chi with  Laplace(chi) = 0  and  grad(chi).grad|grad(chi)|^2 = 0
(harmonic and infinity-harmonic, "perfectly harmonic") on a domain of R^3, at points where the level set is
not planar (k != 0).

Moving frame (e1, e2, e3 = n = grad chi/|grad chi|), e1, e2 principal directions of the level set (minimal:
principal curvatures k, -k).  Connection forms (nabla_X e_a = w_a^b(X) e_b):
    w_3^1 = k th1 + b1 th3,   w_3^2 = -k th2 + b2 th3,   w_1^2 = p th1 + q th2 + r th3,
with (b1, b2, 0) = grad ln|grad chi| (it is tangent to the level set and equals the curvature vector of the
field lines).  Commutators:
    [e2,e3] = r e1 - k e2 + b2 e3,  [e3,e1] = -k e1 + r e2 - b1 e3,  [e1,e2] = -p e1 - q e2.
Flatness (d w = w ^ w) gives the derivative table below (derived by hand in NOTES.md, re-derived here from the
commutator identities where possible).  The script prolongs the system: unknown derivatives are new symbols,
commutator identities [e_a, e_b] f = c_ab^c e_c f applied to every function give linear equations for them and
algebraic compatibility conditions.

Run: swarm/sw run C7 swarm/C7/ph_frame.py
"""
import sympy as sp

k, b1, b2, p, q, r, s = sp.symbols("k b1 b2 p q r s")
a, c, r1, r2, r3 = sp.symbols("a c r1 r2 r3")
s1, s2, s3 = sp.symbols("s1 s2 s3")

D = {}
D[k] = [-2 * k * q, 2 * k * p, s]
D[b1] = [s + k**2 + b1**2 + b2 * p, 2 * k * r + b1 * b2 + b2 * q, r * b2 - k * b1]
D[b2] = [2 * k * r + b1 * b2 - b1 * p, -s + k**2 + b2**2 - b1 * q, k * b2 - r * b1]
D[p] = [a, c + p**2 + q**2 - k**2, r1 - p * k + q * r - r * b1 + k * b2]
D[q] = [c, -a, r2 - p * r + q * k - r * b2 + k * b1]
D[r] = [r1, r2, r3]
D[s] = [s1, s2, s3]


def d(expr, i):
    expr = sp.sympify(expr)
    out = 0
    for sym in expr.free_symbols:
        if sym not in D:
            raise KeyError(f"no derivative table for {sym}")
        out += sp.diff(expr, sym) * D[sym][i]
    return sp.expand(out)


def comm(f):
    f1, f2, f3 = D[f]
    return [sp.expand(d(f3, 1) - d(f2, 2) - (r * f1 - k * f2 + b2 * f3)),      # [e2,e3]
            sp.expand(d(f1, 2) - d(f3, 0) - (-k * f1 + r * f2 - b1 * f3)),     # [e3,e1]
            sp.expand(d(f2, 0) - d(f1, 1) - (-p * f1 - q * f2))]               # [e1,e2]


def fresh(sym):
    """give a symbol a table of fresh derivative symbols."""
    D[sym] = list(sp.symbols(f"{sym}_1 {sym}_2 {sym}_3"))
    return D[sym]


if __name__ == "__main__":
    # ---- stage A: commutators on k, b1, b2.  (b1,[e3,e1]) and (b2,[e2,e3]) both give s3; their difference is
    #      8 k s = 2 k (b1^2 - b2^2), i.e. (C2):  s = e3(k) = (b1^2 - b2^2)/4   for k != 0.
    eqs = comm(k) + comm(b1) + comm(b2)
    print("stage A: (b1,II) - (b2,I) =", sp.factor(eqs[4] - eqs[6]))
    sC2 = (b1**2 - b2**2) / 4
    D[k][2] = sC2
    for f in (b1, b2):
        D[f] = [sp.expand(e.subs(s, sC2)) for e in D[f]]
    del D[s]
    eqs = [sp.expand(e) for e in comm(k) + comm(b1) + comm(b2)]
    sol = sp.solve([eqs[0], eqs[1], eqs[3]], [r1, r2, r3], dict=True)[0]
    for kk in (r1, r2, r3):
        print("  ", kk, "=", sp.factor(sol[kk]))
    left = sorted({sp.factor(sp.numer(sp.together(e.subs(sol)))) for e in eqs} - {0}, key=str)
    print("  algebraic conditions after stage A:", left)
    D[r] = [sp.together(sol[r1]), sp.together(sol[r2]), sp.together(sol[r3])]
    D[p] = [sp.together(e.subs(sol)) for e in D[p]]
    D[q] = [sp.together(e.subs(sol)) for e in D[q]]
    C3 = left
    # ---- stage B: commutators on r (table complete) and on p, q (fresh derivatives of a, c)
    condB = [sp.factor(sp.numer(sp.together(e))) for e in comm(r)]
    print("stage B: r-commutators:")
    for e in condB:
        print("   ", e)
    import pickle
    pickle.dump(dict(D={str(kk): [str(x) for x in vv] for kk, vv in D.items()}, C3=[str(x) for x in C3],
                     condB=[str(x) for x in condB]), open("swarm/C7/ph_frame_stageB.pkl", "wb"))
