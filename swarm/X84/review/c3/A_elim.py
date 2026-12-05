"""Fork A (REVIEW_3): independent elimination (resultants and gcds, no Groebner basis) on the lane's cubic forms
at 1/2 < m < 1 (critical_jets.check, F = 0, K0 = 0; the forms were checked against the own chart at five rates).
Checks: in both position alternatives the rate is a root of 9r^4-192r^3+806r^2-192r+9, and chi is the stated cubic.
"""
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from critical_jets import check  # noqa: E402

with redirect_stdout(StringIO()):
    fs = check("review")
c, d, r, b, og, ell, m, chi = s.symbols("c d r b omG lGG mGGG chi")
Q4 = 9 * r**4 - 192 * r**3 + 806 * r**2 - 192 * r + 9
CHI = -(3204 * r**3 - 67029 * r**2 + 261916 * r - 9111) / 13200
guard = r * (r - 1) * (r + 1) * (r**2 + 4 * r + 1)
allc, along = [], []
for k, v in fs.items():
    if not v.n:
        continue
    e = s.sympify(str(v.n).replace("^", "**"), locals={"c": c, "d": d, "r": r, "b": b, "omG": og, "lGG": ell,
                                                       "mGGG": m})
    e = s.expand(e.subs(m, chi / b - og**3 - 3 * og * ell))
    e = s.expand(s.cancel(e))
    assert e.free_symbols <= {c, d, r, chi}, e.free_symbols
    allc += [x for x in s.Poly(e, c, d).coeffs()]
    along.append(s.cancel(e.subs({c: 1, d: 1 / r})).as_numer_denom()[0])


def eliminate(polys, title):
    polys = [s.Poly(p, chi, r) for p in polys if p != 0]
    lin = [p for p in polys if p.degree(chi) == 1]
    res = []
    for p in polys:
        for q in lin:
            if p is q:
                continue
            R = s.resultant(p.as_expr(), q.as_expr(), chi)
            if R != 0:
                res.append(s.Poly(R, r))
    g = res[0]
    for R in res[1:]:
        g = s.gcd(g, R)
    g = s.Poly(s.factor_list(g.as_expr())[1] and s.prod(f for f, e in s.factor_list(g.as_expr())[1]), r)
    # remove guard factors
    gg = g.as_expr()
    for f in (r, r - 1, r + 1, r**2 + 4 * r + 1):
        while s.rem(gg, f, r) == 0 and s.degree(gg, r) > 0:
            gg = s.quo(gg, f, r)
    print(title, "gcd of chi-resultants (guards removed):", s.factor(gg), flush=True)
    print("   equals the quartic up to a constant:", s.simplify(gg / Q4).is_number, flush=True)
    # at the quartic every polynomial vanishes with chi = CHI
    ok = all(s.rem(s.numer(s.together(p.as_expr().subs(chi, CHI))), Q4, r) == 0 for p in polys)
    print("   every polynomial vanishes modulo the quartic at the stated chi:", ok, flush=True)


eliminate(allc, "all position coefficients")
eliminate(along, "d/c = 1/r")
print("complete", flush=True)
