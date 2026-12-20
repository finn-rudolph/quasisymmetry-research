"""M294 referee. Task 2 (M278 §3.2) and the strict circle fibre (M294 §4) on the referee's OWN rows
(x87_n0.py 4 -> x87_rows_4.json; X87 geometry, referee sources), with a referee-written radial equation
(sympy; theta-means of monomials by exact integration of cos^a sin^b), independent of radial0.py.

1. Radial equation at n = 0, degrees 1..5, beta_d with coefficients functions of l.
2. Circle: k constant, tau = 0, D sigma = 2 I2/k^2 => I2 = 0, sigma constant.  beta constant (step 1).
   Induction on m = 2, 3, 4: c_0^(m) = (m k/(m+1)) f_m' + (no f_m, no derivative of any f); c_i^(m), i >= 1,
   contain neither f_m nor its derivatives.
3. The constants; compare with M278 §3.2.  4. (R4)_0, (R5_0)_0.
"""
import json
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq_mpoly, Ordering

# ---------------------------------------------------------------- 1. radial equation, own code
# Cartesian (u, v) polynomials in sympy; theta-means of monomials by exact integration of cos^a sin^b.
from functools import lru_cache
u, v, l = sp.symbols("u v l")
pp, pp2, pp4, j2, j4, I2, I4, I6 = sp.symbols("pp pp2 pp4 j2 j4 I2 I4 I6")
th = sp.Symbol("theta")
TOPD = 5
bc = {m: sp.symbols(f"s{m}_0:{m+1}") for m in range(2, TOPD + 1)}
bfun = {d: [sp.Function(f"beta{d}_{i}")(l) for i in range(d + 1)] for d in range(1, TOPD + 1)}
q = u*u + v*v


def hom(f, d):
    P = sp.Poly(sp.expand(f), u, v)
    return sum((c*u**a*v**b for (a, b), c in zip(P.monoms(), P.coeffs()) if a + b == d), sp.Integer(0))


def trunc(f, top=TOPD):
    return sum((hom(f, d) for d in range(top + 1)), sp.Integer(0))


@lru_cache(None)
def mono_mean(a, b):
    return sp.integrate(sp.cos(th)**a*sp.sin(th)**b, (th, 0, 2*sp.pi))/(2*sp.pi)


def mean(f):
    """theta-mean at fixed q of a polynomial in (u, v): u^a v^b -> <cos^a sin^b> q^((a+b)/2)."""
    P = sp.Poly(sp.expand(f), u, v)
    return sp.expand(sum((c*mono_mean(a, b)*q**sp.Rational(a + b, 2) for (a, b), c in zip(P.monoms(), P.coeffs())
                          if (a + b) % 2 == 0), sp.Integer(0)))


Ub = u + sum(sum(bc[m][i]*u**(m - i)*v**i for i in range(m + 1)) for m in bc)     # b - 1
binv2, Upow = sp.Integer(1), sp.Integer(1)
for j in range(1, TOPD + 1):
    Upow = trunc(Upow*Ub)                     # truncate every power (degree > TOPD never needed)
    binv2 += (-1)**j*(j + 1)*Upow
binv2 = sp.expand(binv2)
beta = sum(sum(bfun[d][i]*u**(d - i)*v**i for i in range(d + 1)) for d in bfun)
om = j2*q + j4*q**2
Ipro = I2*q + I4*q**2 + I6*q**3
ppsi = pp + pp2*q + pp4*q**2
mb = mean(binv2)
hs = sp.symbols("h1:4")
H = 1 + sum(hs[i]*q**(i + 1) for i in range(3))
# psi = q/2: d/dpsi = 2 d/dq on flux functions (polynomials in q); write them in a variable Q
Q = sp.Symbol("Q")
toQ = lambda f: sp.expand(f).subs(u, sp.sqrt(Q)).subs(v, 0)
HQ, mbQ, omQ, IQ, pQ = (sp.expand(toQ(f)) for f in (H, mb, om, Ipro, ppsi))
eqH = sp.expand(2*sp.diff(HQ, Q) - (-pQ*HQ*mbQ + 2*sp.diff(omQ, Q)*IQ))
solH = sp.solve([eqH.coeff(Q, i) for i in range(3)], hs, dict=True)[0]
H = sp.expand(H.subs(solH))
S = trunc(sp.expand(H)*binv2)
Sm = mean(S)
Rop = lambda f: sp.expand(u*sp.diff(f, v) - v*sp.diff(f, u))
res = trunc(sp.diff(beta, l) + om*Rop(beta) - ppsi*(S - Sm))
Dpart = lambda d: sum(sp.diff(bfun[d][i], l)*u**(d - i)*v**i for i in range(d + 1))
print("1. radial equation at n = 0: residual_d = [(D + omega R) beta - p_psi (S - <S>)]_d")
d1 = hom(res, 1)
assert sp.expand(d1 - Dpart(1) - 2*pp*u) == 0
print("   degree 1: D beta_1 = -2 pp u  => pp = 0, beta_1 constant")
cst = {pp: 0}
assert sp.expand(hom(res, 2).subs(cst) - Dpart(2)) == 0
print("   degree 2 (pp = 0): D beta_2 = 0")
cst.update({sp.Derivative(f, l): 0 for d in (1, 2) for f in bfun[d]})
B1u, B1v = bfun[1][0], bfun[1][1]
b1p = B1u*u + B1v*v
want3 = sp.expand(q*(j2*Rop(b1p) + 2*pp2*u))
assert sp.expand(hom(res, 3).subs(cst) - Dpart(3) - want3) == 0
print("   degree 3: D beta_3 + q (j2 R beta_1 + 2 pp2 u) = 0  => j2 B10 = 0, j2 B01 = -2 pp2, beta_3 constant")
cst.update({sp.Derivative(f, l): 0 for f in bfun[3]})
b2p = sum(bfun[2][i]*u**(2 - i)*v**i for i in range(3))
S2 = hom(S, 2)
want4 = sp.expand(q*(j2*Rop(b2p) - pp2*(S2 - mean(S2))))
assert sp.expand(hom(res, 4).subs(cst) - Dpart(4) - want4) == 0
print("   degree 4: D beta_4 + q [j2 R beta_2 - pp2 (S_2 - <S_2>)] = 0           => (R4)_0 of M294 §1")
b3p = sum(bfun[3][i]*u**(3 - i)*v**i for i in range(4))
S3 = hom(S, 3).subs(cst)
want5 = sp.expand(q*(j2*Rop(b3p) + j4*q*Rop(b1p) - pp2*S3 + 2*pp4*q*u))
assert sp.expand(hom(res, 5).subs(cst) - Dpart(5) - want5) == 0
print("   degree 5: D beta_5 + q [j2 R beta_3 + j4 q R beta_1 - pp2 S_3 + 2 pp4 q u] = 0 => (R5_0)_0 of M294 §1")

# ---------------------------------------------------------------- 2. circle, induction, own rows
d = json.load(open("scratch/M294_ref/x87_rows_4.json"))
names = d.pop("names")
R = fmpq_mpoly_ctx.get(names, Ordering.lex)
g = dict(zip(names, R.gens()))
rows = {key: fmpq_mpoly(val, R) for key, val in d.items()}
circ = [R.constant(0) if (v[0] in "xt" and v[1:].isdigit()) or v == "I2" else g[v] for v in names]
rows = {key: f.compose(*circ) for key, f in rows.items()}
for m in (2, 3, 4):
    for i in range(m):
        c = rows[f"c{m}{i}"]
        fl = [v for v, e in zip(names, c.degrees()) if e > 0 and v.startswith("F")]
        if i == 0:
            assert c.derivative(f"F{m}_1") == R.constant(sp.Rational(m, m + 1).p)*g["k"]/(m + 1), c.derivative(f"F{m}_1")
            rest = c - c.derivative(f"F{m}_1")*g[f"F{m}_1"]
            fr = [v for v, e in zip(names, rest.degrees()) if e > 0 and v.startswith("F")]
            assert all(v.endswith("_0") and int(v[1]) < m for v in fr), fr
            print(f"2. m={m}: c_0 = ({m}k/{m+1}) f_{m}' + rest, rest reads only {fr}: f_{m}' = const = 0")
        else:
            assert all(v.endswith("_0") and int(v[1]) < m for v in fl), (m, i, fl)
    kill = [R.constant(0) if (v.startswith(f"F{m}_") and v != f"F{m}_0") else g[v] for v in names]
    rows = {key: f.compose(*kill) for key, f in rows.items()}
# ---------------------------------------------------------------- 3. constants
sy = {v: sp.Symbol(v) for v in names}
E = {key: sp.expand(sp.sympify(str(f).replace("^", "**"), locals=sy).subs(sy["L"], 1/sy["k"])) for key, f in rows.items()}
k, s, j2s, I4s, pp2s = sy["k"], sy["s"], sy["j2"], sy["I4"], sy["pp2"]
B10, B01, a20, a11, a02 = (sy[v] for v in "B10 B01 a20 a11 a02".split())
sol = sp.solve([E["c20"], E["c21"]], [B10, B01], dict=True)[0]
print("3. m=2:", sol, " (then j2 B01 = -2 pp2 gives pp2 = 0)")
e3 = [sp.expand(E[f"c3{i}"].subs(sol)) for i in range(3)]
s3 = sp.solve(e3, [I4s, a20, a11], dict=True)
assert len(s3) == 1
s3 = {a: sp.factor(b) for a, b in s3[0].items()}
print("   m=3:", s3)
B2c = sp.factor((s3[a20] - a02)/2 - 0)
# in mean gauge-free form: beta_2 = a20 u^2 + a11 u v + a02 v^2; the angular part B2c = (a20 - a02)/2, B2d = a11/2
B2c = sp.simplify((s3[a20] - a02)/2)
B2d = sp.simplify(s3[a11]/2)
M278 = {"B2c": -j2s*k**2*s, "B2d": j2s*(k**4*s**2 - k**4 + 1)/(2*k**2), "I4": j2s*(k**4*s**2 + k**4 + 1)/(2*k**2)}
assert sp.simplify(B2c - M278["B2c"]) == 0 and sp.simplify(B2d - M278["B2d"]) == 0
assert sp.simplify(s3[I4s] - M278["I4"]) == 0
print("   = M278: B2c = -j2 k^2 sigma, B2d = j2 (k^4 sigma^2 - k^4 + 1)/(2k^2), 2 I4 = j2 (k^-2 + k^2 (1 + sigma^2))")
sol.update(s3)
b3 = [sy[v] for v in "a30 a21 a12 a03".split()]
e4 = [sp.expand(E[f"c4{i}"].subs(sol)) for i in range(4)]
A, rhs = sp.linear_eq_to_matrix(e4, b3)
print("   m=4: beta_3 matrix", A.tolist(), "det", A.det())
s4 = {a: sp.factor(b) for a, b in sp.solve(e4, b3, dict=True)[0].items()}
for a, b in s4.items():
    print(f"      {a} = {b}")
# ---------------------------------------------------------------- 4. strict fibre
print("4. (R4)_0 on the fibre (pp2 = 0): j2 R beta_2 = 0 <=> j2 B2c = j2 B2d = 0")
print("   j2 != 0, k > 0 real:", [z for z in sp.solve([M278["B2c"]/j2s, M278["B2d"]/j2s], [s, k], dict=True)
                                   if z[k].is_positive])
cc = sp.Symbol("cc")
beta3 = sum(s4[b3[i]]*u**(3 - i)*v**i for i in range(4)).subs({s: 0, k: 1})
Rb3 = sp.expand(u*sp.diff(beta3, v) - v*sp.diff(beta3, u))
cond = sp.Poly(sp.expand(j2s*Rb3 + 2*sy["pp4"]*(u*u + v*v)*u), u, v).coeffs()
sR5 = sp.solve(cond, [sy["F2_0"], sy["b11"], sy["b02"], sy["pp4"]], dict=True)
print("   (R5_0)_0 at k = 1, sigma = 0, j2 != 0 (beta_1 = pp2 = 0): j2 R beta_3 = -2 pp4 q u <=>", sR5)
C = sp.Symbol("C")
gsv = {sy["b20"]: 1 - C, sy["b02"]: 1 - 3*C, sy["b11"]: 0, sy["F2_0"]: 0}
print("   GS values (gs0.txt) b20 = 1-C, b02 = 1-3C, b11 = f2 = 0 satisfy it:",
      [sp.simplify(c_.subs(gsv).subs(sy["pp4"], j2s**2*(1 + 16*C)/2)) for c_ in cond])
print("PASS circle_mine")
