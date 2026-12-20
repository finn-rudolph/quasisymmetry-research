"""M295: second step for three line-time harmonics (continues k3_lines.py).

For the families F1 and F3a of closed constant-speed curves, k3_lines.py finds a second solution W2 of the
tangential conditions (1), (2) besides X_tau.  Here: with X_s = W2 (the general X_s is W2 + c X_tau up to scale,
and c drops out of the determinant), find all trigonometric polynomials X_n of degree <= 3 with
    (a) X_n . X_tau constant in tau,
    (b) det(X_s, X_n, X_tau) constant in tau,
and report whether the constant in (b), which is mu |X_tau|^2, can be nonzero.  X_n = X_s and X_n = X_tau always
solve (a), (b) with constant 0.  If the solution space is spanned by them, no class-K chart with harmonics <= 3
has such a line on a type-(R) curve.
Usage: k3_normal.py F1|F3a.   Exit status 0 iff the computation finished.
"""
import sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix

sys.argv_saved = sys.argv[:]
src = open(__file__.replace("k3_normal.py", "k3_lines.py")).read().replace("\nmain()\n", "\n")
ns = {}
exec(compile(src, "k3_lines", "exec"), ns)
t, p, I = ns["t"], ns["p"], sp.I
build, lcoef, dot, conj = ns["build"], ns["lcoef"], ns["dot"], ns["conj_real_params"]


def vec_to_laurent(v):
    W = sp.zeros(3, 1)
    for k in range(-3, 4):
        W += sp.Matrix(v[3 * (k + 3):3 * (k + 3) + 3]) * t**k
    return W


def real_second_solution(M, xt):
    K = M.nullspace()
    assert len(K) == 2, len(K)
    lam = sp.symbols("x1 y1 x2 y2", real=True)
    v = (lam[0] + I * lam[1]) * K[0] + (lam[2] + I * lam[3]) * K[1]
    eqs = []
    for k in range(0, 4):
        for j in range(3):
            d = sp.expand(v[3 * (k + 3) + j] - sp.conjugate(v[3 * (3 - k) + j]))
            eqs += [sp.re(d), sp.im(d)]
    sol = sp.linsolve([sp.simplify(e) for e in eqs], lam)
    (s0,) = sol
    free = sorted(set().union(*[sp.sympify(c).free_symbols for c in s0]) & set(lam), key=str)
    assert len(free) == 2, (s0, free)
    cands = []
    for choice in ((1, 0), (0, 1)):
        w = sp.simplify(v.subs(dict(zip(lam, s0))).subs(dict(zip(free, choice))))
        cands.append(w)
    # pick the candidate that is not a multiple of X_tau
    for w in cands:
        if sp.Matrix.hstack(w, xt).rank() == 2:
            return w
    raise SystemExit("no second real solution found")


def main():
    name = sys.argv[1]
    M, xt, bad, P = build(name)
    assert not bad
    pvals = [sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(5, 3), sp.Rational(9, 7), sp.Rational(2), sp.Rational(1)]
    for pv in pvals:
        Mv, xtv = M.subs(p, pv), xt.subs(p, pv)
        w2 = real_second_solution(Mv, xtv)
        Xs, Xtau = vec_to_laurent(w2), vec_to_laurent(xtv)
        chk = all(lcoef(dot(Xs, Xtau), k) == 0 for k in list(range(1, 7)) + list(range(-6, 0)))
        unknowns, Xn = [], sp.zeros(3, 1)
        for k in range(-3, 4):
            b = sp.Matrix(sp.symbols(f"b{k + 3}_1:4"))
            unknowns += list(b)
            Xn += b * t**k
        e_a = dot(Xn, Xtau)
        e_b = sp.expand(sp.Matrix.hstack(Xs, Xn, Xtau).det())
        rows = []
        for k in list(range(1, 7)) + list(range(-6, 0)):
            c = lcoef(e_a, k)
            rows.append([c.coeff(u) for u in unknowns])
        for k in list(range(1, 10)) + list(range(-9, 0)):
            c = lcoef(e_b, k, shift=10)
            rows.append([c.coeff(u) for u in unknowns])
        A = sp.Matrix(rows)
        dA = DomainMatrix.from_Matrix(A, extension=True).to_field()
        rk = len(dA.rref()[1])
        kern = A.nullspace()
        mean = lcoef(e_b, 0, shift=10)
        means = [sp.simplify(mean.subs(dict(zip(unknowns, kv)))) for kv in kern]
        print(f"[{name}] p = {pv}: X_s = W2 solves (1): {chk}; system for X_n: rank {rk} of 21, kernel dimension {len(kern)};"
              f" mean of det on a kernel basis: {means}")
    print("DONE")


main()
