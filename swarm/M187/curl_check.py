"""M187: exact checks of the structural identities used in analytic.md.

(1) b_i = A(X_t) . X_i with the same covector A for i = 1, 2, where
    b_i = V.X_i/(m eps^2 h), V = m X_t, h = |V|^2.  Hence curl_y b contains no second
    y-derivative of X (only X_t-derivatives in y, i.e. T d_y X).
(2) For the Faa di Bruno remainder r_alpha = d^alpha b - b'(J^1 X)[J^1 d^alpha X]
    (|alpha| = 1, 2), curl_y r_alpha contains no derivative of X of y-order |alpha|+1.
    Its terms with y-order |alpha| carry at most one t-derivative.
(3) X148 correction: curl_y( c(S) P grad S ) = c(S) grad P ^ grad S for arbitrary S(y), P(y,t).
(4) mu = log(det(V,X_1,X_2)/(eps^2 h)) uses only first derivatives (trivial; recorded).

Generic smooth X = (X1,X2,X3)(y1,y2,t); exact sympy arithmetic.  Prints PASS/FAIL, exit 0 iff all pass.
"""
import itertools
import sys

import sympy as sp

y1, y2, t = sp.symbols("y1 y2 t", real=True)
m, eps = sp.symbols("m epsilon", positive=True)
X = sp.Matrix([sp.Function(f"X{k}")(y1, y2, t) for k in (1, 2, 3)])
ok = True


def report(name, cond, extra=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("   " + extra) if extra else ""))
    ok = ok and bool(cond)


def b_of(Xv):
    V = m * Xv.diff(t)
    h = V.dot(V)
    return [V.dot(Xv.diff(y)) / (m * eps**2 * h) for y in (y1, y2)]


def orders(expr):
    """Set of (y-order, t-order) of derivatives of X occurring in expr (after exact cancellation)."""
    expr = sp.together(sp.expand(expr))
    num = sp.expand(sp.numer(expr))
    out = set()
    for d in num.atoms(sp.Derivative):
        cnt = dict(d.variable_count)
        out.add((cnt.get(y1, 0) + cnt.get(y2, 0), cnt.get(t, 0)))
    return out, num


# (1)
b = b_of(X)
A = (m * X.diff(t)) / (m * eps**2 * (m * X.diff(t)).dot(m * X.diff(t)))
report("b_i = A(X_t).X_i with common A", all(sp.simplify(b[i] - A.dot(X.diff(v))) == 0
                                              for i, v in enumerate((y1, y2))))
curl_b = sp.diff(b[1], y1) - sp.diff(b[0], y2)
od, _ = orders(curl_b)
report("curl_y b has no second y-derivative of X", max(o[0] for o in od) <= 1, f"orders={sorted(od)}")
report("curl_y b involves T d_y X", (1, 1) in od)


# (2) linearization of b at X applied to dX, as a differential expression
def b_lin(Xv, dX):
    s = sp.Symbol("s_lin")
    bb = b_of(Xv + s * dX)
    return [sp.diff(bi, s).subs(s, 0) for bi in bb]


for alpha in [(1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]:
    def dalpha(e):
        return sp.diff(e, y1, alpha[0], y2, alpha[1]) if sum(alpha) else e
    dX = X.applyfunc(dalpha)
    lin = b_lin(X, dX)
    r = [dalpha(b[i]) - lin[i] for i in range(2)]
    k = sum(alpha)
    od_r, _ = orders(r[0])
    od_r2, _ = orders(r[1])
    od_r |= od_r2
    print(f"   alpha={alpha}: r_alpha " + ("identically zero (chain rule)" if not od_r else "nonzero"))
    report(f"alpha={alpha}: r_alpha has y-order <= |alpha|, no t-derivative at y-order |alpha|",
           max((o[0] for o in od_r), default=-1) <= k and all(o[1] == 0 for o in od_r if o[0] == k),
           f"top={sorted(o for o in od_r if o[0] >= k)}")
    curl_r = sp.diff(r[1], y1) - sp.diff(r[0], y2)
    od_c, _ = orders(curl_r)
    report(f"alpha={alpha}: curl r_alpha has y-order <= |alpha|",
           max((o[0] for o in od_c), default=-1) <= k, f"top={sorted(o for o in od_c if o[0] >= k)}")
    report(f"alpha={alpha}: in curl r_alpha, y-order |alpha| terms have t-order <= 1",
           all(o[1] <= 1 for o in od_c if o[0] == k))

# (3)
S = sp.Function("S")(y1, y2)
P = sp.Function("P")(y1, y2, t)
c = sp.Function("c")
vec = [c(S) * P * sp.diff(S, y1), c(S) * P * sp.diff(S, y2)]
lhs = sp.diff(vec[1], y1) - sp.diff(vec[0], y2)
rhs = c(S) * (sp.diff(P, y1) * sp.diff(S, y2) - sp.diff(P, y2) * sp.diff(S, y1))
report("curl(c(S) P grad S) = c(S) grad P ^ grad S", sp.simplify(lhs - rhs) == 0)

# (4)
V = m * X.diff(t)
mu = sp.log(sp.Matrix.hstack(V, X.diff(y1), X.diff(y2)).det() / (eps**2 * V.dot(V)))
od_mu, _ = orders(mu)
report("mu uses first derivatives only", max(o[0] + o[1] for o in od_mu) <= 1)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
