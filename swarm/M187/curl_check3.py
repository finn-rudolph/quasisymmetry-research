"""M187: order-3 check of Lemma 5.1(ii),(iii) in analytic.md, and of the all-order mechanism.

For |alpha| = 3 and a generic smooth X = (X1,X2,X3)(y1,y2,t), with b_i = V.X_i/(m eps^2 h), V = m X_t,
h = |V|^2, r_alpha = d^alpha b - b'[d^alpha X] (b' = exact linearization in X):

 (a) r_alpha contains no derivative of X of y-order > 3, none of y-order 3 with a t-derivative,
     and is at most linear in the y-order-3 derivatives (one top factor per term);
 (b) curl r_alpha contains no derivative of y-order 4, none of y-order 3 with t-order >= 2,
     and is at most linear in the y-order-3 derivatives;
 (c) the identity curl(b'[dX]) = (curl b)'[dX] (curl commutes with linearization), at a random jet.

Method: every Derivative atom (and X itself) is replaced by a symbol. All atoms of y-order < 3 are then
given random rational values (exact arithmetic), so the result is an exact polynomial in the y-order >= 3
symbols (denominators involve only X_t). Statements "does not occur" are therefore checked at two random
lower-order jets (Schwartz-Zippel; a false PASS needs a random point on a proper subvariety).
Prints PASS/FAIL, exit 0 iff all pass.
"""
import random
import sys

import sympy as sp

random.seed(187)
y1, y2, t = sp.symbols("y1 y2 t", real=True)
m, eps = sp.symbols("m epsilon", positive=True)
Xf = [sp.Function(f"X{k}")(y1, y2, t) for k in (1, 2, 3)]
X = sp.Matrix(Xf)
ok = True


def report(name, cond, extra=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("   " + extra) if extra else ""), flush=True)
    ok = ok and bool(cond)


def b_of(Xv):
    V = m * Xv.diff(t)
    h = V.dot(V)
    return [V.dot(Xv.diff(y)) / (m * eps**2 * h) for y in (y1, y2)]


def order(atom):
    if isinstance(atom, sp.Derivative):
        cnt = dict(atom.variable_count)
        return (cnt.get(y1, 0) + cnt.get(y2, 0), cnt.get(t, 0))
    return (0, 0)


def symbolize(expr):
    """Replace X-atoms by symbols; return expr, {symbol: order}."""
    atoms = sorted(expr.atoms(sp.Derivative), key=sp.default_sort_key) + [f for f in Xf]
    rep, ordmap = {}, {}
    for idx, a in enumerate(atoms):
        s = sp.Symbol(f"J{idx}")
        rep[a] = s
        ordmap[s] = order(a)
    return expr.xreplace(rep), ordmap, rep


def random_jet(ordmap, keep):
    vals = {}
    for s, o in ordmap.items():
        if not keep(o):
            vals[s] = sp.Rational(random.randint(-97, 97), random.randint(1, 13))
    # nondegenerate X_t (h != 0) is automatic for random values with probability 1
    return vals


def top_poly(expr, ordmap, kmin):
    vals = random_jet(ordmap, lambda o: o[0] >= kmin)
    e = sp.expand(expr.xreplace(vals))
    tops = [s for s, o in ordmap.items() if o[0] >= kmin]
    present = [s for s in tops if e.has(s)]
    if present:
        P = sp.Poly(e, *present)
        deg = P.total_degree()
    else:
        deg = 0
    return e, present, deg


b = b_of(X)
k = 3
for alpha in [(3, 0), (2, 1), (1, 2), (0, 3)]:
    def dalpha(e):
        return sp.diff(e, y1, alpha[0], y2, alpha[1])
    dX = X.applyfunc(dalpha)
    s = sp.Symbol("s_lin")
    bs = b_of(X + s * dX)
    lin = [sp.diff(bi, s).subs(s, 0) for bi in bs]
    r = [dalpha(b[i]) - lin[i] for i in range(2)]
    curl_r = sp.diff(r[1], y1) - sp.diff(r[0], y2)
    for name, expr, maxy in (("r_alpha", r[0] + 2 * r[1], 3), ("curl r_alpha", curl_r, 3)):
        sym, ordmap, _ = symbolize(expr)
        res = []
        for trial in range(2):
            e, present, deg = top_poly(sym, ordmap, k)
            ords = sorted({ordmap[p] for p in present})
            res.append((ords, deg))
        ords = sorted(set(o for rr in res for o in rr[0]))
        deg = max(rr[1] for rr in res)
        no_high = all(o[0] <= maxy for o in ords)
        if name == "r_alpha":
            t_ok = all(o[1] == 0 for o in ords if o[0] == k)
        else:
            t_ok = all(o[1] <= 1 for o in ords if o[0] == k)
        report(f"alpha={alpha}: {name}: no y-order > {maxy}", no_high, f"top orders present={ords}")
        report(f"alpha={alpha}: {name}: t-order at y-order 3 ok", t_ok)
        report(f"alpha={alpha}: {name}: at most linear in y-order-3 factors", deg <= 1, f"degree={deg}")

# (c) curl commutes with linearization: curl(b'[dX]) == (curl b)'[dX] for a generic direction dX
dXg = sp.Matrix([sp.Function(f"W{k}")(y1, y2, t) for k in (1, 2, 3)])
s = sp.Symbol("s_lin")
bs = b_of(X + s * dXg)
lhs = sp.diff(sp.diff(bs[1], y1) - sp.diff(bs[0], y2), s).subs(s, 0)
cb = b_of(X)
curl_b = sp.diff(cb[1], y1) - sp.diff(cb[0], y2)
rhs = sp.diff(curl_b.subs({Xf[i]: Xf[i] + s * dXg[i] for i in range(3)}).doit(), s).subs(s, 0)
diffe = sp.simplify(sp.together(sp.expand(lhs - rhs)))
report("curl(b'[dX]) == (curl b)'[dX]", diffe == 0)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
