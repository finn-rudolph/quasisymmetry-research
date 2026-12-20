"""M295: the two-jet test of the mirror tower on explicit families.

Reflection class: Phi = phi + h, h harmonic and odd in y, k(x,z) = h_y(x,0,z), |B| on the mirror half-plane is
g = 1/x + k, w = 1/g = x/(1 + x k).  An R-type (resonant) candidate curve C in the half-plane lies in
    Z1 = {Lap w = 0}  and  Z2 = {K3 = 0}      (tower.py checks these formulas exactly).
n1, n2 are the polynomial numerators.  A closed curve in Z1 and Z2 forces a common factor of n1 and n2 in
R[x,z].  For a family with parameters we compute
  (a) gcd(n1, n2) over Q(params)  -> generic parameters;
  (b) for one-parameter families: Res_z(n1, n2) as a polynomial in x, and the gcd in Q[b] of its coefficients
      -> the complete list of exceptional parameter values (rigorous for every parameter value);
  (c) for multi-parameter families: (a) and random rational parameter points (CLAIM on slices only).
Usage: exclude.py <family>   with family in quad, cubic1, x141poly, cubic, wires3
"""
import random
import sys
import sympy as sp

x, z = sp.symbols("x z")


def lap(f):
    return sp.diff(f, x, 2) + sp.diff(f, z, 2)


def numerators(k):
    D = 1 + x * k
    w = x / D
    wx, wz = sp.diff(w, x), sp.diff(w, z)
    wxx, wxz, wzz = sp.diff(w, x, 2), sp.diff(w, x, z), sp.diff(w, z, 2)
    L = wxx + wzz
    K3 = (lap(w**2 * L) / 2 - (wxx * wx**2 + 2 * wxz * wx * wz + wzz * wz**2) + (wx**2 + wz**2) * L / 2
          - w * (wx * sp.diff(L, x) + wz * sp.diff(L, z)) / 2 - 2 * w * (wxx**2 + 2 * wxz**2 + wzz**2))
    n1 = sp.numer(sp.together(sp.cancel(L)))
    n2 = sp.numer(sp.together(sp.cancel(K3)))
    return sp.expand(n1), sp.expand(n2)


def report_gcd(name, k, params):
    n1, n2 = numerators(k)
    p1, p2 = sp.Poly(n1, x, z), sp.Poly(n2, x, z)
    print(f"[{name}] k = {k}")
    print(f"  deg n1 = {p1.total_degree()}, deg n2 = {p2.total_degree()}")
    print(f"  n1 = {sp.factor(n1)}")
    g = sp.gcd(n1, n2)
    gx = sp.Poly(g, x, z)
    print(f"  gcd(n1, n2) over Q({','.join(map(str, params))}) = {sp.factor(g)}   (degree in x,z: {gx.total_degree()})")
    return n1, n2, g


def one_param(name, k, b):
    n1, n2, g = report_gcd(name, k, [b])
    # strip common monomial/constant factors that have no closed curve in x > 0
    R = sp.resultant(sp.Poly(n1, z), sp.Poly(n2, z))
    R = sp.Poly(sp.expand(R), x)
    cont = 0
    for c in R.all_coeffs():
        cont = sp.gcd(cont, c)
    print(f"  Res_z(n1,n2): degree {R.degree()} in x; gcd of its coefficients in Q[{b}] = {sp.factor(cont)}")
    roots = sp.roots(sp.Poly(cont, b)) if cont.has(b) else {}
    print(f"  exceptional parameter values (resultant identically zero): {roots if roots else 'none besides those shown'}")
    return n1, n2, cont


def main():
    fam = sys.argv[1] if len(sys.argv) > 1 else "quad"
    if fam == "quad":
        b1, b2 = sp.symbols("b1 b2")
        k = b1 * x + b2 * z          # h = y (b1 x + b2 z): every quadratic h odd in y
        n1, n2 = numerators(k)
        print("[quad] n1 =", sp.factor(n1))
        sol = sp.solve(n1, z)
        print("  Z1 is the graph z =", sol, " (b2 != 0): no closed curve.  b2 = 0 is the z-independent field.")
    elif fam == "cubic1":
        b = sp.symbols("b")
        for name, k in [("r^3 sin 3phi", 3 * b * x**2), ("z r^2 sin 2phi", 2 * b * x * z),
                        ("r sin phi (4z^2-r^2)", b * (4 * z**2 - x**2))]:
            one_param(name, k, b)
    elif fam == "x141poly":
        # the polynomial seeds with X141's symmetries (even in z, odd in phi, pi-periodic in phi), degree <= 4
        b = sp.symbols("b")
        one_param("mode 2, degree 4: h = 2 b x y (6 z^2 - x^2 - y^2)", 2 * b * x * (6 * z**2 - x**2), b)
        c = sp.symbols("c")
        for cv in [sp.Rational(1, 3), sp.Rational(-1, 2), sp.Integer(2), sp.Rational(-5, 7)]:
            one_param(f"2xy*{cv} b + degree-4 mode", 2 * cv * b * x + 2 * b * x * (6 * z**2 - x**2), b)
    elif fam == "cubic":
        a = sp.symbols("a1:6")
        k = a[0] * x + a[1] * z + 3 * a[2] * x**2 + 2 * a[3] * x * z + a[4] * (4 * z**2 - x**2)
        report_gcd("general cubic h, 5 parameters", k, a)
        rnd = random.Random(7)
        for t in range(6):
            vals = {s: sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 9)) for s in a}
            n1, n2 = numerators(k.subs(vals))
            g = sp.gcd(n1, n2)
            print(f"  slice {t}: params {list(vals.values())}: gcd degree {sp.Poly(g, x, z).total_degree()}")
    elif fam == "wires3":
        # three coplanar straight wires: g = 1/x + I2/l2 + I3/l3, l_j = c_j x + s_j z - d_j (unit normals)
        rnd = random.Random(11)
        for t in range(6):
            terms = 0
            desc = []
            for _ in range(2):
                tt = sp.Rational(rnd.randint(-7, 7), rnd.randint(1, 5))
                cc, ss = (1 - tt**2) / (1 + tt**2), 2 * tt / (1 + tt**2)
                d = sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 4))
                I = sp.Rational(rnd.randint(-5, 5) or 1, rnd.randint(1, 4))
                terms += I / (cc * x + ss * z - d)
                desc.append((I, cc, ss, d))
            n1, n2 = numerators(terms)
            g = sp.gcd(n1, n2)
            print(f"  wires3 slice {t}: (I,c,s,d) = {desc}: deg n1 = {sp.Poly(n1, x, z).total_degree()}, "
                  f"deg n2 = {sp.Poly(n2, x, z).total_degree()}, gcd = {sp.factor(g)}")
    else:
        print("unknown family")
        sys.exit(3)


if __name__ == "__main__":
    main()
