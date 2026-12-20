"""M277. Does the vacuum conic have F_p-points at the primes of M132's census (13 .. 61)?
Run: swarm/sw run M277 swarm/M277/vacuum_smallp.py
A point needs: q(A) = 0, a common root s of h, g, and N = n^2, A^2 - 1 squares in F_p (n, e in F_p).
"""
import sympy as sp
from flint import nmod_poly
A, s = sp.symbols("A s")
q = sp.sympify("124416*A**20 - 1373760*A**18 - 4114584*A**16 - 14081643*A**14 - 24281895*A**12 - 39837619*A**10 - 37821415*A**8 - 32466505*A**6 - 8025677*A**4 - 321881*A**2 + 5436403")
h = sp.sympify("44*A**4*s**5 - 304*A**4*s**4 + 812*A**4*s**3 - 1056*A**4*s**2 + 672*A**4*s - 168*A**4 - 64*A**2*s**5 + 388*A**2*s**4 - 897*A**2*s**3 + 980*A**2*s**2 - 497*A**2*s + 90*A**2 + 84*s**5 - 564*s**4 + 1513*s**3 - 2032*s**2 + 1370*s - 372")
g = sp.sympify("4*A**4*s**5 + 40*A**4*s**4 - 236*A**4*s**3 + 432*A**4*s**2 - 336*A**4*s + 96*A**4 + 96*A**2*s**5 - 548*A**2*s**4 + 1203*A**2*s**3 - 1255*A**2*s**2 + 609*A**2*s - 105*A**2 + 28*s**5 - 68*s**4 - 103*s**3 + 477*s**2 - 522*s + 189")
for p in (7, 11, 13, 17, 29, 37, 41, 53, 61):
    def roots(expr, var):
        cs = [int(c) % p for c in reversed(sp.Poly(expr, var).all_coeffs())]
        if not any(cs):
            return list(range(p))
        return [int(x) for x, _ in nmod_poly(cs, p).roots()]
    out = []
    for Av in roots(q, A):
        com = sorted(set(roots(sp.expand(h.subs(A, Av)), s)) & set(roots(sp.expand(g.subs(A, Av)), s)))
        for sv in com:
            den = 2 * (Av - 1) * (Av + 1) * (Av**2 + 1) * (sv - 1)**2 * (2*sv - 3) % p
            if den == 0:
                out.append((Av, sv, "N undefined")); continue
            Nv = Av * (4*sv - 5) * pow(den, p - 2, p) % p
            qr = lambda a: a % p == 0 or pow(a % p, (p - 1) // 2, p) == 1
            out.append((Av, sv, "n in F_p" if qr(Nv) else "n not in F_p", "e in F_p" if qr(Av*Av - 1) else "e not in F_p"))
    print(p, "roots of q:", roots(q, A), "points:", out)
