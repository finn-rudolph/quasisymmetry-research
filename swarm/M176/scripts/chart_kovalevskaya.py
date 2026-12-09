"""M176: the arclength (Kovalevskaya) step of the type-(ii) normal form, redone in the chart of the statements.

X75 `arclength.md` proves integrality of exponents at a type-(ii) pole in the Bishop variables of (L5) (9-dim,
roots -1,0,0,1,1,2,2,3,4).  The frozen Lean data are the chart field of NPN Sec. 4 (7-dim: t,c,d,a,u,v,eta).
Here: rescale by the (R2) weights in complex arclength s (D = d/ds),
    U_t = t/s^2, U_c = s c, U_d = s d, U_a = s a, U_u = s u, U_v = s v, U_e = s^2 eta,
so that s dU/ds = f(s, U) with f polynomial in s, U, 1/U_t, 1/U_c, 1/U_d (checked below: no negative power of s).
Type-(ii) balance (from l^2/k -> -1, bounded x and c - d, t = -s^2/4 + ...): U_t = -1/4, U_c = U_d = 1/2, U_a = 0,
U_u = U_v = -1, U_e from f_u = 0.  Output: f(0, U0) (must vanish), the Jacobian df/dU at (0, U0) and its
characteristic polynomial, with all 14 constants symbolic.

Run: swarm/sw run M176 swarm/M176/scripts/chart_kovalevskaya.py
"""
import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "M146" / "attach" / "rows"))
import laurent  # noqa: E402

ROWS = ROOT / "swarm" / "M146" / "attach" / "rows"
field = laurent._read(ROWS / "field.txt", laurent.ALL)
SYM = {n: sp.Symbol(n) for n in laurent.ALL}


def to_sympy(poly):
    out = 0
    for ex, co in poly.items():
        term = sp.Rational(co.numerator, co.denominator)
        for n, e in zip(laurent.ALL, ex):
            if e:
                term *= SYM[n] ** e
        out += term
    return out


print("field keys:", sorted(field))
A = to_sympy(field["A"])
print("A is free of eta (e):", SYM["e"] not in A.free_symbols)
assert SYM["e"] not in A.free_symbols
E = to_sympy(field["D_e"])
t, c, d, a, u, v, e = (SYM[n] for n in laurent.CHART)
dl, hF = SYM["dl"], SYM["hF"]
sig = dl * t + 2 * (c - d)
Dfield = {
    "t": t * (2 * (c + d - a) - dl * t),
    "c": c * (u + sig),
    "d": d * (v - sig),
    "a": hF - a ** 2 - 2 * dl * t * c,
    "u": A + e - u ** 2,
    "v": A - e - v ** 2,
    "e": E,
}
# cross-check against the file's own D_t ... D_a where present
for n in ("t", "c", "d", "a", "u", "v", "e"):
    key = "D_" + n
    if key in field:
        assert sp.expand(to_sympy(field[key]) - Dfield[n]) == 0, key
print("all seven field components agree with field.txt (D_u = A + e - u^2, D_v = A - e - v^2, D_e)")

s = sp.Symbol("s")
m = {"t": -2, "c": 1, "d": 1, "a": 1, "u": 1, "v": 1, "e": 2}   # U_i = s^m_i Y_i ((R2) weights)
Us = {n: sp.Symbol("U" + n) for n in m}
sub = {SYM[n]: Us[n] * s ** (-m[n]) for n in m}
f = {}
for n in m:
    expr = sp.expand(m[n] * Us[n] + s ** (m[n] + 1) * Dfield[n].subs(sub, simultaneous=True))
    # f must be a polynomial in s (no negative powers)
    num, den = sp.fraction(sp.together(expr))
    pw = sp.Poly(sp.expand(expr * s ** 6), s)
    low = min(mon[0] for mon in pw.monoms())
    assert low >= 6, (n, low)
    f[n] = expr
print("f is polynomial in s (no negative powers): OK")

f0 = {n: sp.expand(f[n].subs(s, 0)) for n in m}
U0 = {Us["t"]: sp.Rational(-1, 4), Us["c"]: sp.Rational(1, 2), Us["d"]: sp.Rational(1, 2), Us["a"]: 0,
      Us["u"]: -1, Us["v"]: -1}
eqU = sp.expand(f0["u"].subs(U0))
sol = sp.solve(eqU, Us["e"])
print("f_u(0) at the balance:", eqU, " -> U_e(0) =", sol)
assert len(sol) == 1
U0[Us["e"]] = sol[0]
for n in m:
    val = sp.simplify(f0[n].subs(U0))
    print(f"f_{n}(0, U0) = {val}")
order = list(m)
Jm = sp.Matrix([[sp.diff(f0[i], Us[j]) for j in order] for i in order]).subs(U0)
Jm = sp.simplify(Jm)
print("Kovalevskaya matrix (rows/cols t,c,d,a,u,v,e):")
sp.pprint(Jm)
lam = sp.Symbol("lam")
cp = sp.factor((lam * sp.eye(7) - Jm).det())
print("characteristic polynomial:", cp)
print("eigenvalues:", sp.roots(sp.Poly(cp, lam)))
print("free symbols of the char. polynomial:", sorted(map(str, cp.free_symbols)))
