"""Exact checks of the structural identities quoted in result.md, section 7 (all constants symbolic).
   (i)  with b = a + dl*t:   D(b) = hF - b^2 + 2*dl*t*d
   (0)  A is free of eta and has degree <= 2 in (a,u,v); R0 = -16*c*d*t^2*eta^2 + beta1*eta + beta0 with
        beta1, beta0 of degree <= 2, <= 4 in (a,u,v)   (used in Lemma A)
   (ii) 16*c*d*t*A = -16cdt*uv - 4cdt*(b*u + a*v) - 16cdt*(c+d)*(u+v) + 8cdt*(b*c + a*d) + 4*hF*cdt
                     + c*u + d*v + (omF-4)*a*b + omG*(hF*(a+b) + 2*dl*t*(a*d - b*c)) + (3/2)*(a+b)*(c+d)
                     + (10-2*omF)*dl*t*(c-d) + (hFF - 5*hF) + 2*(c-d)^2
   (iii) D((a*b - hF)/t) = -(2/t)*(c*(b^2 - hF) + d*(a^2 - hF))
Run from proof/:   python3 structure_check.py
"""
import sys
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, add, mul, var
from fractions import Fraction
L = laurent.load("../rows")
def const(x): return {tuple(0 for _ in ALL): Fraction(x)}
def P(*fs):
    out = const(1)
    for f in fs: out = mul(out, f if isinstance(f, dict) else const(f))
    return out
def S(*fs):
    out = {}
    for f in fs: out = add(out, f)
    return out
t, c, d, a, u, v = (var(x) for x in "tcdauv")
dl, hF, hFF, omF, omG = (var(x) for x in ("dl", "hF", "hFF", "omF", "omG"))
b = S(a, P(dl, t))
# (i)
Db = S(L.field["a"], P(dl, L.field["t"]))
rhs = S(hF, P(-1, b, b), P(2, dl, t, d))
assert add(Db, rhs, -1) == {}, "(i) fails"
# (ii)
cdt = P(c, d, t)
lhs = P(16, cdt, L.A)
rhs = S(P(-16, cdt, u, v), P(-4, cdt, S(P(b, u), P(a, v))), P(-16, cdt, S(c, d), S(u, v)), P(8, cdt, S(P(b, c), P(a, d))),
        P(4, hF, cdt), P(c, u), P(d, v), P(S(omF, const(-4)), a, b),
        P(omG, S(P(hF, S(a, b)), P(2, dl, t, S(P(a, d), P(-1, b, c))))),
        P(Fraction(3, 2), S(a, b), S(c, d)), P(S(const(10), P(-2, omF)), dl, t, S(c, P(-1, d))),
        S(hFF, P(-5, hF)), P(2, S(c, P(-1, d)), S(c, P(-1, d))))
assert add(lhs, rhs, -1) == {}, "(ii) fails"
# (iii)
ti = {tuple(-1 if n == "t" else 0 for n in ALL): Fraction(1)}
N3 = P(ti, S(P(a, b), P(-1, hF)))
rhs = P(-2, ti, S(P(c, S(P(b, b), P(-1, hF))), P(d, S(P(a, a), P(-1, hF)))))
assert add(L.D(N3), rhs, -1) == {}, "(iii) fails"
# (0)
ix = {n: i for i, n in enumerate(ALL)}
vd = lambda ex: ex[ix["a"]] + ex[ix["u"]] + ex[ix["v"]]
assert all(ex[ix["e"]] == 0 and vd(ex) <= 2 for ex in L.A)
R0 = L.chart["R0_Xi"]
assert max(ex[ix["e"]] for ex in R0) == 2
top = {ex: co for ex, co in R0.items() if ex[ix["e"]] == 2}
assert top == P(-16, c, d, t, t, var("e"), var("e")), top
assert all(vd(ex) <= 4 - 2 * ex[ix["e"]] for ex in R0)
print("structure_check.py: facts (0) and identities (i), (ii), (iii) hold exactly")
