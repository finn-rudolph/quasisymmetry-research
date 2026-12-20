"""M309 brief writer, first test, part 2. On the strict circle fibre at n = 0 with j2 != 0 (M294 verdict 9:
k = 1, sigma = 0, I2 = pp = pp2 = 0, beta_1 = 0, f2 = b11 = 0, b02 = 3 b20 - 2, pp4 = -j2^2 (16 b20 - 17)/2),
constant data (all f_m' = 0): solve the m = 2..4 rows as circle_mine.py does, then the m = 5 rows for
I6 and beta_4, and impose the guessed (R6)_0:  j2 R beta_4 = pp4 (S_2 - <S_2>)  (pp2 = 0, R beta_2 = 0).
The radial degree-6 equation is written by analogy with M294 radial0 degrees 4, 5; the lane must derive it.
Input: scratch/M309_brief/rows_circle_5.json (m5_circle.py).
"""
import json
import sympy as sp

d = json.load(open("scratch/M309_brief/rows_circle_5.json"))
names = d.pop("names")
sy = {nm: sp.Symbol(nm) for nm in names}
sub0 = {sy[nm]: 0 for nm in names if nm[0] == "F" and not nm.endswith("_0")}   # constant data
sub0.update({sy["I2"]: 0, sy["L"]: 1/sy["k"]})
E = {key: sp.expand(sp.sympify(val.replace("^", "**"), locals=sy).subs(sub0)) for key, val in d.items()}
k, s, j2 = sy["k"], sy["s"], sy["j2"]
sol = {}
sol.update(sp.solve([E["c20"], E["c21"]], [sy["B10"], sy["B01"]], dict=True)[0])
sol[sy["pp2"]] = 0
s3 = sp.solve([E[f"c3{i}"].subs(sol) for i in range(3)], [sy["I4"], sy["a20"], sy["a11"]], dict=True)
assert len(s3) == 1
sol.update(s3[0])
b3 = [sy[x] for x in "a30 a21 a12 a03".split()]
s4 = sp.solve([sp.expand(E[f"c4{i}"].subs(sol)) for i in range(4)], b3, dict=True)
assert len(s4) == 1
sol.update(s4[0])
strict = {k: 1, s: 0, sy["F2_0"]: 0, sy["b11"]: 0, sy["b02"]: 3*sy["b20"] - 2}
e5 = [sp.expand(sp.together(E[f"c5{i}"].subs(sol).subs(strict))) for i in range(5)]
b4 = [sy[x] for x in "d40 d31 d22 d13 d04".split()]
A, rhs = sp.linear_eq_to_matrix(e5, b4 + [sy["I6"]])
print("m=5 rows on the strict fibre: matrix in (d40,d31,d22,d13,d04,I6):", A.tolist(), "rank", A.rank())
for i, e in enumerate(e5):
    print(f"  c5{i} =", sp.factor(e))
s5 = sp.solve(e5, b4[:4] + [sy["I6"]], dict=True)
print("solve for d40,d31,d22,d13,I6 (d04 ~ gauge <beta_4>):", "none" if not s5 else "")
if s5:
    s5 = {a: sp.factor(b) for a, b in s5[0].items()}
    for a, b in s5.items():
        print(f"  {a} = {b}")
    u, v = sp.symbols("u v")
    beta4 = sum(b4[i].subs(s5)*u**(4 - i)*v**i for i in range(5))
    Rb4 = sp.expand(u*sp.diff(beta4, v) - v*sp.diff(beta4, u))
    b20 = sy["b20"]
    pp4 = -j2**2*(16*b20 - 17)/2
    aniso = (4*b20 - 1)/2*(u*u - v*v)*(u*u + v*v)       # q (S_2 - <S_2>) on the fibre, by hand
    cond = sp.Poly(sp.expand(j2*Rb4 - pp4*aniso), u, v).coeffs()
    print("guessed (R6)_0 on the fibre, coefficients:")
    for c in cond:
        print("  ", sp.factor(c))
    unk = [sy[x] for x in "c21 c03 F3_0 c30 c12 e31 e13 F4_0 e40 e22 e04 g50 j4".split()]
    print("solve (R6)_0 (j2 != 0) for c21, c03, c30, c12:", sp.solve([sp.factor(c/j2) for c in cond], [sy[x] for x in "c21 c03 c30 c12".split()], dict=True))
