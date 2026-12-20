"""M299. Simple zero of K (m = 1): the third leading factors (exact, sympy; uses the leading coefficients printed by
genpole_mixed.py for m = 1, copied here).

With t = n^2/kap0^2 the leading coefficients of genpole_mixed.txt (m = 1) are, up to non-zero factors,
    Q2 : (xi^2 + t) ((xi+1)^2 + t) q3,      q3 = xi^2 + 12 xi + 16 + t
    C32: (xi^2 + t) ((xi+1)^2 + t) c3,      c3 = 11 xi^4 + 196 xi^3 + 330 xi^2 - 80 xi - 320 + t (22 xi^2 + 196 xi - 438) + 11 t^2
    Q3 : (xi^2 + t) ((xi+1)^2 + t) m3,      m3 = (Q3 sextic below)
Question: on q3 = 0 (and off the families F1, F2), can c3 and m3 vanish?
usage: m1_third.py
"""
import sympy as sp

xi, t = sp.symbols("xi t")
q3 = xi**2 + 12 * xi + 16 + t
c3 = 11 * xi**4 + 196 * xi**3 + 330 * xi**2 - 80 * xi - 320 + t * (22 * xi**2 + 196 * xi - 438) + 11 * t**2
# Q3 third factor with kap0^2 -> 1, n^2 -> t (homogeneous of degree 6 in (kap0, n) with n even):
m3 = (3 * xi**6 + 160 * xi**5 + 2183 * xi**4 + 8184 * xi**3 + 11558 * xi**2 + 5600 * xi
      + t * (9 * xi**4 + 320 * xi**3 + 2478 * xi**2 + 3384 * xi - 2282)
      + t**2 * (9 * xi**2 + 160 * xi + 295) + 3 * t**3)
ts = sp.solve(q3, t)[0]
cc = sp.factor(sp.expand(c3.subs(t, ts)))
mm = sp.factor(sp.expand(m3.subs(t, ts)))
print("on q3 = 0 (t = -(xi^2+12 xi+16)):  c3 =", cc, "   m3 =", mm)
g = sp.gcd(sp.Poly(cc, xi), sp.Poly(mm, xi))
print("gcd in xi:", g.as_expr())
r = sp.resultant(sp.numer(cc), sp.numer(mm), xi)
print("resultant (number):", r)
for f in sp.factor_list(sp.numer(cc))[1]:
    roots = sp.Poly(f[0], xi).nroots()
    print("factor of c3|q3:", f[0], " roots:", roots)
print("m1_third:", "Q2, C32, Q3 have no common leading root off F1, F2" if g.degree() == 0 else "COMMON ROOT")
