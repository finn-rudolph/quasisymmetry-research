"""M295: which closed constant-speed curves with three line-time harmonics can be lines of a type-(R) curve?

Along a type-(R) curve C of a class-K chart with harmonics <= 3, every line X(s, .) has |X_tau| constant, and the
derivative W = X_s along C is a trigonometric polynomial of degree <= 3 with
    (1) W . X_tau        constant in tau   (tangential equation of (1.1) on C),
    (2) W_tau . X_tau    constant in tau   (the neighbouring lines of C have constant speed too).
W = X_tau always solves (1), (2).  If it is the only solution, the line cannot lie on a type-(R) curve,
because X_s, X_tau would be dependent.

Closed constant-speed curves with d_3 != 0 (d_k = i k c_k), up to similarity, shift of tau and reflection, with
n+ = (1,-i,0), n- = (1,i,0), e3:   d_3 = n+,  d_2 = mu n+ + gam e3,  d_1 = A n+ + B n- + D e3  and
   B = -gam^2/4,  gam D = mu gam^2/2,  4 conj(A) + 4 A B + D^2 = 0,  2 conj(mu) + 2 mu conj(A) + gam conj(D) = 0.
Families (one real shape parameter each):
   F1 : gam = 0, mu = 0, D = i p, A = p^2/4
   F2 : gam = 0, mu = p, D = 2,  A = -1
   F3a: mu = 0, D = 0, A = 0, gam = p
   F3b: mu = 0, D = 0, gam = 2, A = p
   F3c: gam = p in (0,2), mu = m (real), A = -(1 + p^2/4), D = mu p/2, with m^2 p^2 = 16 - p^4
   F3d: gam = p in (0,2), mu = i m,      A = +(1 + p^2/4), D = mu p/2, with m^2 p^2 = 16 - p^4
For each family: check constant speed; build the 24 x 21 matrix of (1), (2); rank at rational parameter values;
a 20 x 20 minor as a polynomial in the parameter, whose roots contain every exceptional parameter value.
Exit status 0 iff all computations finished.
"""
import random
import sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix

t, p, m = sp.symbols("t p m")
I = sp.I
NP = sp.Matrix([1, -I, 0])
NM = sp.Matrix([1, I, 0])
E3 = sp.Matrix([0, 0, 1])


def conj_real_params(v):
    return v.subs(I, -I)


def dot(a, b):
    return sp.expand((a.T * b)[0])


def lcoef(expr, k, shift=8):
    return sp.Poly(sp.expand(expr * t**shift), t).coeff_monomial(t ** (shift + k))


def family(name):
    if name == "F1":
        d2, d1 = sp.zeros(3, 1), p**2 / 4 * NP + I * p * E3
    elif name == "F2":
        d2, d1 = p * NP, -NP + 2 * E3
    elif name == "F3a":
        d2, d1 = p * E3, -p**2 / 4 * NM
    elif name == "F3b":
        d2, d1 = 2 * E3, p * NP - NM
    elif name == "F3c":
        d2, d1 = m * NP + p * E3, -(1 + p**2 / 4) * NP - p**2 / 4 * NM + m * p / 2 * E3
    elif name == "F3d":
        d2, d1 = I * m * NP + p * E3, (1 + p**2 / 4) * NP - p**2 / 4 * NM + I * m * p / 2 * E3
    else:
        raise SystemExit("unknown family")
    return {3: NP, 2: d2, 1: d1}


def relation(expr, name):
    """reduce modulo m^2 p^2 = 16 - p^4 for the families with m (multiply through by p^2 first)"""
    if name in ("F3c", "F3d"):
        e = sp.expand(expr * p**4)
        return sp.expand(sp.rem(sp.Poly(e, m), sp.Poly(m**2 * p**2 - 16 + p**4, m), m).as_expr() if False else
                         sp.Poly(e, m).rem(sp.Poly(p**2 * m**2 - 16 + p**4, m)).as_expr())
    return sp.expand(expr)


def build(name):
    d = family(name)
    Xtau = sp.zeros(3, 1)
    for k in (1, 2, 3):
        Xtau += d[k] * t**k + conj_real_params(d[k]) * t ** (-k)
    P = dot(Xtau, Xtau)
    bad = [k for k in range(1, 7) if sp.simplify(relation(lcoef(P, k), name)) != 0]
    unknowns = []
    W = sp.zeros(3, 1)
    Wtau = sp.zeros(3, 1)
    for k in range(-3, 4):
        a = sp.Matrix(sp.symbols(f"a{k + 3}_1:4"))
        unknowns += list(a)
        W += a * t**k
        Wtau += I * k * a * t**k
    e1, e2 = dot(W, Xtau), dot(Wtau, Xtau)
    rows = []
    for e in (e1, e2):
        for k in list(range(1, 7)) + list(range(-6, 0)):
            c = lcoef(e, k)
            rows.append([sp.expand(c.coeff(u)) for u in unknowns])
    # coordinates of X_tau itself in the unknowns, to confirm it is in the kernel
    xt = []
    for k in range(-3, 4):
        v = sp.zeros(3, 1) if k == 0 else (d[k] if k > 0 else conj_real_params(d[-k]))
        xt += list(v)
    return sp.Matrix(rows), sp.Matrix(xt), bad, P


def at(M, name, pv):
    """substitute a rational parameter value; for F3c, F3d m = sqrt(16 - p^4)/p stays algebraic"""
    sub = {p: pv}
    if name in ("F3c", "F3d"):
        sub[m] = sp.sqrt(16 - pv**4) / pv
    return M.subs(sub).applyfunc(sp.nsimplify)


def main():
    name = sys.argv[1]
    random.seed(11)
    M, xt, bad, P = build(name)
    print(f"[{name}] constant speed: harmonics 1..6 of |X_tau|^2 vanish: {not bad};  |X_tau|^2 = {relation(lcoef(P, 0), name)}"
          + ("" if name not in ("F3c", "F3d") else " / p^4  (after reduction)"))
    if bad:
        print("  NOT a constant-speed family; stop")
        sys.exit(3)
    print(f"  X_tau solves (1),(2): {all(sp.simplify(relation(e, name)) == 0 for e in (M * xt))}")
    vals = [sp.Rational(1, 2), sp.Rational(3, 4), sp.Rational(5, 3) if name not in ("F3c", "F3d") else sp.Rational(7, 5),
            sp.Rational(-2, 3) if name in ("F2", "F3b") else sp.Rational(9, 7)]
    pivots = None
    for pv in vals:
        Mv = at(M, name, pv)
        dM = DomainMatrix.from_Matrix(Mv, extension=True).to_field()
        rref, piv = dM.rref()
        print(f"  p = {pv}: rank {len(piv)} of 21 unknowns -> kernel dimension {21 - len(piv)}")
        if pivots is None and len(piv) == 20:
            # independent rows at this value: pivot columns of the transpose
            _, rpiv = DomainMatrix.from_Matrix(Mv.T, extension=True).to_field().rref()
            pivots = (list(rpiv), list(piv))
    if pivots is None:
        print("  rank below 20 at the first test values: kernel larger than X_tau generically; see nullspace")
        Mv = at(M, name, vals[0])
        ns = Mv.nullspace()
        print(f"  kernel dimension at p = {vals[0]}: {len(ns)}")
        sys.exit(0)
    if name in ("F3c", "F3d"):
        print("  exceptional set not computed symbolically for this family (parameter on an elliptic curve);"
              " ranks at the listed rational p only")
        sys.exit(0)
    rws, cls = pivots
    sub = M.extract(rws, cls)
    dsub = DomainMatrix.from_Matrix(sub, extension=True)
    minor = sp.factor(dsub.det().as_expr() if hasattr(dsub.det(), "as_expr") else dsub.domain.to_sympy(dsub.det()))
    print(f"  a 20 x 20 minor (rows/columns chosen at p = {vals[0]}), factored: {minor}")
    roots = sp.Poly(sp.numer(sp.together(minor)), p).real_roots() if minor.has(p) else []
    print(f"  its real roots (the only possible exceptional parameter values): {sorted(set(roots), key=lambda r: float(r))}")
    for r0 in sorted(set(roots), key=lambda r: float(r)):
        Mv = M.subs(p, r0)
        try:
            dM = DomainMatrix.from_Matrix(Mv, extension=True).to_field()
            rk = len(dM.rref()[1])
        except Exception:
            rk = Mv.applyfunc(sp.simplify).rank()
        print(f"    p = {r0}: rank {rk}, kernel dimension {21 - rk}")
    print("DONE")


main()
