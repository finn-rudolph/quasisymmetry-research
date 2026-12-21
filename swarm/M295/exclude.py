"""M295: the two-jet test of the mirror tower on explicit families.

Reflection class: Phi = phi + h, h harmonic and odd in y, k(x,z) = h_y(x,0,z); |B| on the mirror half-plane is
g = 1/x + k, and w = 1/g = x/(1 + x k).  An R-type (resonant) candidate curve C in the half-plane lies in
    Z1 = {Lap w = 0}  and  Z2 = {K3 = 0}      (tower.py checks these formulas exactly).
n1, n2 are polynomial numerators (denominators are powers of D = 1 + x k, or of the product of the wire forms).
A closed curve in Z1 and Z2 forces a common factor of n1 and n2 in R[x,z] that depends on z.
For a family with parameters we compute
  (a) gcd(n1, n2) over Q(params)  -> generic parameters;
  (b) for one-parameter families: Res_z(n1, n2) as a polynomial in x, and the gcd in Q[b] of its coefficients
      -> the complete list of exceptional parameter values (rigorous for every value of the parameter);
  (c) for multi-parameter families: (a) and random rational parameter points (CLAIM on slices only).
All arithmetic is exact polynomial arithmetic (no cancellation of large rational expressions).
Usage: exclude.py <family>   with family in quad, cubic1, x141poly, cubic, wires3
"""
import random
import sys
import sympy as sp

x, z = sp.symbols("x z")


class Frac:
    """P / D^m with a fixed polynomial D; exact, no cancellation."""

    def __init__(self, P, m, D):
        self.P, self.m, self.D = sp.expand(P), m, D

    def d(self, v):
        return Frac(sp.diff(self.P, v) * self.D - self.m * self.P * sp.diff(self.D, v), self.m + 1, self.D)

    def __mul__(self, o):
        if isinstance(o, Frac):
            return Frac(self.P * o.P, self.m + o.m, self.D)
        return Frac(self.P * o, self.m, self.D)

    __rmul__ = __mul__

    def __add__(self, o):
        m = max(self.m, o.m)
        return Frac(self.P * self.D ** (m - self.m) + o.P * self.D ** (m - o.m), m, self.D)

    def __neg__(self):
        return Frac(-self.P, self.m, self.D)

    def __sub__(self, o):
        return self + (-o)


def numerators_from_w(wnum, D):
    """w = wnum / D.  Returns numerators of Lap w (over D^3) and of 3 K3 (over D^7)."""
    w = Frac(wnum, 1, D)
    wx, wz = w.d(x), w.d(z)
    wxx, wxz, wzz = wx.d(x), wx.d(z), wz.d(z)
    L = wxx + wzz
    w2L = w * w * L
    T1 = (w2L.d(x).d(x) + w2L.d(z).d(z)) * sp.Rational(1, 2)
    T2 = -(wxx * wx * wx + 2 * (wxz * wx * wz) + wzz * wz * wz)
    T3 = (wx * wx + wz * wz) * L * sp.Rational(1, 2)
    T4 = -(w * (wx * L.d(x) + wz * L.d(z))) * sp.Rational(1, 2)
    T5 = -2 * (w * (wxx * wxx + 2 * (wxz * wxz) + wzz * wzz))
    K = T1 + T2 + T3 + T4 + T5
    return sp.expand(L.P), sp.expand(K.P), L.m, K.m


def lap2(f):
    return sp.diff(f, x, 2) + sp.diff(f, z, 2)


def strip(P, D):
    """remove powers of D and of x (no closed curve in x > 0 lies in D = 0 or x = 0)."""
    P = sp.Poly(P, x, z)
    for q in (sp.Poly(D, x, z), sp.Poly(x, x, z)):
        if q.total_degree() == 0:
            continue
        while True:
            quo, rem = sp.div(P, q)
            if rem.is_zero:
                P = quo
            else:
                break
    return P


def numerators(k):
    D = sp.expand(1 + x * k)
    n1, n2, _, _ = numerators_from_w(x, D)
    return strip(n1, D), strip(n2, D)


def report_gcd(name, k, params):
    n1, n2 = numerators(k)
    print(f"[{name}] k = {k}")
    print(f"  deg n1 = {n1.total_degree()}, deg n2 = {n2.total_degree()}   (powers of x and of 1 + x k removed)")
    print(f"  n1 = {sp.factor(n1.as_expr())}")
    g = sp.gcd(n1, n2)
    print(f"  gcd(n1, n2) over Q({','.join(map(str, params))}): total degree {g.total_degree()} in (x,z); "
          f"gcd = {sp.factor(g.as_expr())}", flush=True)
    return n1, n2, g


def one_param(name, k, b):
    n1, n2, g = report_gcd(name, k, [b])
    if sp.degree(n1.as_expr(), z) == 0 or sp.degree(n2.as_expr(), z) == 0:
        print("  a numerator does not depend on z: its zero set consists of vertical lines, no closed curve")
        return
    R = sp.resultant(sp.Poly(n1.as_expr(), z), sp.Poly(n2.as_expr(), z))
    R = sp.Poly(sp.expand(R), x)
    cont = 0
    for c in R.all_coeffs():
        cont = sp.gcd(cont, c)
    print(f"  Res_z(n1,n2): degree {R.degree()} in x; gcd of its coefficients in Q[{b}] = {sp.factor(cont)}")
    roots = sp.Poly(cont, b).real_roots() if sp.sympify(cont).has(b) else []
    print(f"  real parameter values at which the resultant vanishes identically: {sorted(set(roots))}", flush=True)


def main():
    fam = sys.argv[1] if len(sys.argv) > 1 else "quad"
    if fam == "quad":
        b1, b2 = sp.symbols("b1 b2")
        k = b1 * x + b2 * z          # h = y (b1 x + b2 z): every quadratic h odd in y
        n1, n2 = numerators(k)
        print("[quad] n1 =", sp.factor(n1.as_expr()))
        print("  Z1 is the graph z =", sp.solve(n1.as_expr(), z),
              " (b2 != 0): no closed curve.  b2 = 0 is the z-independent field.")
    elif fam == "cubic1":
        b = sp.symbols("b")
        for name, k in [("r^3 sin 3phi (z-independent field)", 3 * b * x**2), ("z r^2 sin 2phi", 2 * b * x * z),
                        ("r sin phi (4z^2-r^2)", b * (4 * z**2 - x**2))]:
            one_param(name, k, b)
    elif fam == "x141poly":
        # polynomial seeds with X141's symmetries (even in z, odd in phi, pi-periodic in phi), degree <= 4
        b = sp.symbols("b")
        one_param("mode 2, degree 4: h = 2 b x y (6 z^2 - x^2 - y^2)", 2 * b * x * (6 * z**2 - x**2), b)
        for cv in [sp.Rational(1, 3), sp.Rational(-1, 2), sp.Integer(2), sp.Rational(-5, 7)]:
            one_param(f"h = b [ {cv} * 2xy + 2xy(6z^2 - x^2 - y^2) ]",
                      2 * cv * b * x + 2 * b * x * (6 * z**2 - x**2), b)
    elif fam == "x141ray":
        # all seeds b1 r^2 sin 2phi + b2 r^2 (6z^2 - r^2) sin 2phi: the scaling x -> s x maps (b1, b2) to
        # (s^2 b1, s^4 b2), so b2 = +1 and b2 = -1 with b1 free cover every b2 != 0 (b2 = 0 is z-independent)
        b = sp.symbols("b")
        for sgn in (1, -1):
            one_param(f"h_2 = b r^2 {'+' if sgn > 0 else '-'} r^2 (6 z^2 - r^2), mode sin 2phi",
                      2 * b * x + 2 * sgn * x * (6 * z**2 - x**2), b)
    elif fam == "circle":
        # polynomial k whose FIRST-order candidate {Lap(x^2 k) = 0} is exactly the circle (x-1)^2 + z^2 = a^2;
        # amplitude c free.  For small c the exact Z1 has an oval near that circle (regular level set).
        c = sp.symbols("c")
        for a in [sp.Rational(1, 3), sp.Rational(1, 2)]:
            p0 = (x - 1) ** 4 / 12 + z**4 / 12 - a**2 * (x - 1) ** 2 / 2
            al, be, ga = sp.symbols("al be ga")
            H = al + ga * x + be * (z**4 - 6 * x**2 * z**2 + x**4)
            tot = sp.expand(p0 + H)
            sol = sp.solve([sp.Poly(tot.subs(x, 0), z).coeff_monomial(z**4), sp.Poly(tot.subs(x, 0), z).coeff_monomial(1),
                            sp.diff(tot, x).subs({x: 0, z: 0})], [al, be, ga], dict=True)[0]
            tot = sp.expand(tot.subs(sol))
            k0 = sp.cancel(tot / x**2)
            assert sp.simplify(lap2(x**2 * k0) - ((x - 1) ** 2 + z**2 - a**2)) == 0
            n1, n2 = numerators(c * k0)
            # the oval: n1 at c -> 0 is -c ((x-1)^2 + z^2 - a^2) + O(c^2)
            lead = sp.Poly(n1.as_expr(), c).all_coeffs()[-2]
            print(f"  a = {a}: k0 = {sp.factor(k0)};  n1 = c * ({sp.factor(lead)}) + O(c^2)")
            one_param(f"circle seed a = {a}, amplitude c", c * k0, c)
    elif fam == "cubic":
        a = sp.symbols("a1:6")
        k = a[0] * x + a[1] * z + 3 * a[2] * x**2 + 2 * a[3] * x * z + a[4] * (4 * z**2 - x**2)
        rnd = random.Random(7)
        for t in range(8):
            vals = {s: sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 9)) for s in a}
            n1, n2 = numerators(k.subs(vals))
            g = sp.gcd(n1, n2)
            print(f"  cubic slice {t}: params {list(vals.values())}: deg n1 = {n1.total_degree()}, "
                  f"deg n2 = {n2.total_degree()}, gcd degree {g.total_degree()}", flush=True)
        if len(sys.argv) > 2 and sys.argv[2] == "generic":
            report_gcd("general cubic h, 5 parameters", k, a)
    elif fam == "wires3":
        # three coplanar straight wires: g = 1/x + I2/l2 + I3/l3, l_j = c_j x + s_j z - d_j (unit normals)
        rnd = random.Random(11)
        for t in range(8):
            ls, Is = [x], [sp.Integer(1)]
            for _ in range(2):
                tt = sp.Rational(rnd.randint(-7, 7), rnd.randint(1, 5))
                cc, ss = (1 - tt**2) / (1 + tt**2), 2 * tt / (1 + tt**2)
                d = sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 4))
                ls.append(cc * x + ss * z - d)
                Is.append(sp.Rational(rnd.randint(1, 5) * rnd.choice([-1, 1]), rnd.randint(1, 4)))
            wnum = sp.expand(ls[0] * ls[1] * ls[2])
            D = sp.expand(Is[0] * ls[1] * ls[2] + Is[1] * ls[0] * ls[2] + Is[2] * ls[0] * ls[1])
            n1, n2, _, _ = numerators_from_w(wnum, D)
            n1, n2 = strip(n1, D), strip(n2, D)
            g = sp.gcd(n1, n2)
            print(f"  wires3 slice {t}: currents {Is}, lines {ls}: deg n1 = {n1.total_degree()}, "
                  f"deg n2 = {n2.total_degree()}, gcd = {sp.factor(g.as_expr())}", flush=True)
    else:
        print("unknown family")
        sys.exit(3)


if __name__ == "__main__":
    main()
