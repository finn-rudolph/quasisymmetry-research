"""Late check of X84 REVIEW_3 V6 (referee, 5 Dec): does the profile map (o, chi, eta)(r, h) contract a curve?

Setting: intermediate pair, F_0 != 0, m = 1/2, o != 4, K_0 = 0, ordinary chart
(r+1)(h+1)(rh-1)(3rh-r-h-1)(4rh+r+h) != 0, off the profile minor Phi.
The three position-free angular coefficients f_H, f_c_sum, f_d_difference (X86 ordinary.md) are taken from the X86
generator ordinary_transport.calc (engine 'review' or 'lane' raw table, positions (2, 3)); everything after that is
written here: the linear structure in (o, chi, eta), Cramer, the three Jacobian minors, guard stripping, gcd,
factorization and the derivative-along-a-factor test.

A curve contracted by (o, chi, eta) lies in the common zero set of the three 2 x 2 minors of the Jacobian
d(o, chi, eta)/d(r, h) (at a smooth point of the curve all three gradients are normal to it). If the stripped minor
numerators have no common factor, the common zero set is finite and no curve is contracted.
Usage: V6_contract.py review|lane
"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "swarm" / "X86"))
from ordinary_transport import calc  # noqa: E402
from flint import fmpq_mpoly_ctx  # noqa: E402

B = fmpq_mpoly_ctx.get(("r", "h"))
r, h = B.gens()
ONE, ZERO = B.constant(1), B.constant(0)


def groups(K, p):
    """split a polynomial in K (rates, profiles, ...) by its (o, chi, eta) exponent; values in Q[r, h]"""
    ns = K.names()
    ir, ih = ns.index("r"), ns.index("h")
    prof = [ns.index(k) for k in ("o", "chi", "eta")]
    other = [i for i in range(len(ns)) if i not in prof + [ir, ih]]
    g = {}
    for e, v in p.terms():
        assert all(e[i] == 0 for i in other), ("unexpected symbol", [ns[i] for i in other if e[i]])
        key = tuple(int(e[i]) for i in prof)
        g.setdefault(key, {})[(e[ir], e[ih])] = v
    return {k: B.from_dict(v) for k, v in g.items()}


def strip(p, guards):
    """remove every factor shared with a guard polynomial (repeatedly), normalize"""
    for gd in guards:
        while True:
            c = p.gcd(gd)
            if c.is_constant():
                break
            p = p // c
    return p / p.leading_coefficient()


def describe(p):
    return f"degrees {tuple(map(int, p.degrees()))}, {len(p)} terms"


def jac(a, b):
    """numerator of the Jacobian minor of two rational functions a = (na, da), b = (nb, db)"""
    na, da = a
    nb, db = b
    ar = na.derivative("r") * da - na * da.derivative("r")
    ah = na.derivative("h") * da - na * da.derivative("h")
    br = nb.derivative("r") * db - nb * db.derivative("r")
    bh = nb.derivative("h") * db - nb * db.derivative("h")
    return ar * bh - ah * br


def along(g, a):
    """numerator of the derivative of a = (n, d) along the curve g = 0, reduced: is it zero modulo g?"""
    n, d = a
    ar = n.derivative("r") * d - n * d.derivative("r")
    ah = n.derivative("h") * d - n * d.derivative("h")
    v = g.derivative("r") * ah - g.derivative("h") * ar
    return v


def divisible(v, g):
    q, rem = divmod(v, g)
    return rem == 0


def main(engine):
    t0 = time.time()
    p, ans = calc(engine, (2, 3), angular_only=True)
    K = p.K
    print("engine", engine, "ring", K.names(), flush=True)
    G = {k: groups(K, ans[k].n) for k in ("H", "c_sum", "d_difference")}
    for k, g in G.items():
        print(k, "(o, chi, eta) exponents", sorted(g), flush=True)
    # linear structure
    assert set(G["H"]) <= {(1, 0, 0), (0, 0, 1), (0, 0, 0)}
    assert set(G["c_sum"]) <= {(1, 0, 0), (0, 1, 0), (0, 0, 0)}
    assert set(G["d_difference"]) <= {(1, 0, 0), (0, 1, 0), (0, 0, 0)}
    co = lambda k, e: G[k].get(e, ZERO)
    a1, b1, c1 = co("c_sum", (1, 0, 0)), co("c_sum", (0, 1, 0)), co("c_sum", (0, 0, 0))
    a2, b2, c2 = co("d_difference", (1, 0, 0)), co("d_difference", (0, 1, 0)), co("d_difference", (0, 0, 0))
    aH, eH, kH = co("H", (1, 0, 0)), co("H", (0, 0, 1)), co("H", (0, 0, 0))
    orig = (r + 1) * (h + 1) * (r * h - 1) * (3 * r * h - r - h - 1) * (4 * r * h + r + h)
    det = a1 * b2 - a2 * b1
    phi = strip(det, [orig])
    print("Cramer determinant off the guards:", describe(phi), flush=True)
    print("Phi =", phi, flush=True)
    print("eta coefficient off the guards:", strip(eH, [orig]), flush=True)
    # o = (b1 c2 - b2 c1)/det, chi = (a2 c1 - a1 c2)/det, eta = -(aH o + kH)/eH
    No, Nc = b1 * c2 - b2 * c1, a2 * c1 - a1 * c2
    o = (No, det)
    chi = (Nc, det)
    eta = (-(aH * No + kH * det), eH * det)
    # check: the three equations vanish identically
    assert a1 * No + b1 * Nc + c1 * det == 0 and a2 * No + b2 * Nc + c2 * det == 0
    assert aH * No * eH + eH * kH * det - eH * (aH * No + kH * det) == 0
    for name, (n, d) in (("o", o), ("chi", chi), ("eta", eta)):
        gg = n.gcd(d)
        print(name, "numerator", describe(n // gg), "denominator", describe(d // gg), flush=True)
    o4 = No - 4 * det  # o = 4 is excluded
    guards = [orig, phi, eH, o4]
    minors = {"o,chi": jac(o, chi), "o,eta": jac(o, eta), "chi,eta": jac(chi, eta)}
    stripped = {}
    for k, v in minors.items():
        assert v != 0, ("minor identically zero", k)
        s = strip(v, guards)
        stripped[k] = s
        print("minor", k, "raw", describe(v), "stripped", describe(s), flush=True)
    g12 = stripped["o,chi"].gcd(stripped["o,eta"])
    print("gcd(J_o,chi, J_o,eta):", describe(g12), flush=True)
    g = g12.gcd(stripped["chi,eta"])
    print("gcd of all three stripped minors:", describe(g), str(g) if len(g) < 40 else "", flush=True)
    if not g.is_constant():
        fac = g.factor()[1]
        print("factors of the common part:", [(describe(f), e) for f, e in fac], flush=True)
        for f, e in fac:
            res = {nm: divisible(along(f, fn), f) for nm, fn in (("o", o), ("chi", chi), ("eta", eta))}
            print("factor", f, "constant along it:", res, flush=True)
            if all(res.values()):
                print("CONTRACTED CURVE", f, flush=True)
    else:
        print("no common factor: the common zero set of the three minors is finite off the guards and Phi", flush=True)
    # independent second test: factor J_{o,chi} and test o along each factor
    fac = stripped["o,chi"].factor()[1]
    print("J_o,chi stripped factors:", [(describe(f), e) for f, e in fac], flush=True)
    for f, e in fac:
        res = {nm: divisible(along(f, fn), f) for nm, fn in (("o", o), ("chi", chi), ("eta", eta))}
        print("  factor", describe(f), "o, chi, eta constant along it:", res, flush=True)
        assert not all(res.values())
    print("time", round(time.time() - t0, 1), "s")
    print("complete", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
