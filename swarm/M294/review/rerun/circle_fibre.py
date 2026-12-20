"""M294 Task 2. The circle fibre at n = 0 (M278 section 3.2) in my engine (free0.py, betafun: beta_1..3 and f_2..4
functions of l), with no code shared with circle0.py.

Circle: k constant (P_i = 0), tau = 0 (T_i = 0); then D sigma = 2 I2/k^2 and periodicity of sigma gives I2 = 0,
sigma constant.  Radial equation (radial0.py): pp = 0, beta_1, beta_2, beta_3 constant, j2 R beta_1 = -2 pp2 u.
1. Induction: with all lower data constant, c_0^(m) = (m k/(m+1)) D f_m + (constant), and c_i^(m), i >= 1, contain
   neither f_m nor D f_m.  So D f_m is constant, hence 0 by periodicity.  Checked for m = 2, 3, 4 exactly, with
   beta and lower f as functions of l (their derivatives appear only multiplied by... -> they are 0 by radial0 /
   by the previous induction step).
2. Constants: solve the nine constant equations; compare with M278 section 3.2.
3. Strict notion at n = 0: (R4)_0 and (R5_0)_0 on this fibre.
"""
import json
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq_mpoly

d = json.load(open("scratch/M294_ref/free0_rows_betafun.json"))
names = d.pop("names")
ring = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ring.gens()))
rows = {key: fmpq_mpoly(val, ring) for key, val in d.items()}
circle = {s: 0 for s in names if s[0] in "PT" and s[1:].isdigit()}
circle["I2"] = 0
rows = {key: f.subs(circle) for key, f in rows.items()}
fn = lambda s: s.rstrip("p")
betas = ["B10", "B01", "B2c", "B2d", "B2m", "B30", "B21", "B12", "B03"]
# radial0: all beta derivatives vanish
zero_beta_der = {s: 0 for s in names if fn(s) in betas and s != fn(s)}
rows = {key: f.subs(zero_beta_der) for key, f in rows.items()}
done = {}
for m in (2, 3, 4):
    F = f"F{m}"
    for i in range(m):
        c = rows[f"c{m}{i}"]
        deg = dict(zip(names, c.degrees()))
        funs_left = [s for s in names if s.startswith("F") and deg[s] > 0]
        if i == 0:
            piv = c.derivative(F + "p")
            rest = c - piv*g[F + "p"]
            assert str(piv) == f"{m}/{m+1}*k", piv
            dr = dict(zip(names, rest.degrees()))
            assert all(dr[s] <= 0 for s in names if s.startswith("F") and (s != fn(s) or s == F)), rest
            print(f"m={m}: c_0 = ({m}k/{m+1}) D f_{m} + rest; rest: no f_{m}, no derivative of any f, no l-function"
                  f" -> D f_{m} = const = 0")
            rows[f"c{m}0"] = rest
        else:
            assert all(s == fn(s) and s != F for s in funs_left), (m, i, funs_left)
    # D f_m = 0: kill all derivatives of f_m in later rows
    kill = {s: 0 for s in names if fn(s) == F and s != F}
    rows = {key: f.subs(kill) for key, f in rows.items()}
print("Induction CHECKED: on the circle every D f_m (m = 2, 3, 4) is a constant, hence zero;")
print("                   f_m themselves enter later rows (constants).")
# ---- constants in sympy
syms = {s: sp.Symbol(s) for s in names}
eqs = {key: sp.expand(sp.sympify(str(f).replace("^", "**"), locals=syms).subs(syms["ki"], 1/syms["k"]))
       for key, f in rows.items()}
k, sg, j2, I4, pp2 = (syms[s] for s in "k sg j2 I4 pp2".split())
for key in sorted(eqs):
    print(f"  {key} = {eqs[key] if len(str(eqs[key])) < 300 else str(eqs[key])[:300] + ' ...'}")
sol = {}
# m = 2
s2 = sp.solve([eqs["c20"], eqs["c21"]], [syms["B01"], syms["B10"]], dict=True)[0]
sol.update(s2)
print("m=2:", s2, " => beta_1 = 0, then radial degree 3 (j2 R beta_1 = -2 pp2 u) gives pp2 = 0")
sol[pp2] = 0
e3 = [sp.expand(eqs[f"c3{i}"].subs(sol)) for i in range(3)]
s3 = sp.solve(e3, [I4, syms["B2c"], syms["B2d"]], dict=True)
assert len(s3) == 1
s3 = {a: sp.factor(b_) for a, b_ in s3[0].items()}
sol.update(s3)
print("m=3:", s3)
print("   2 I4 - j2 (k^-2 + k^2 (1 + sigma^2)) =", sp.simplify(2*s3[I4] - j2*(k**-2 + k**2*(1 + sg**2))))
e4 = [sp.expand(eqs[f"c4{i}"].subs(sol)) for i in range(4)]
B3 = [syms[s] for s in ("B30", "B21", "B12", "B03")]
A, rhs = sp.linear_eq_to_matrix(e4, B3)
print("m=4: matrix of beta_3 coefficients:", A.tolist(), " det =", sp.factor(A.det()))
s4 = sp.solve(e4, B3, dict=True)
assert len(s4) == 1
s4 = {a: sp.factor(b_) for a, b_ in s4[0].items()}
sol.update(s4)
for a, b_ in s4.items():
    print(f"   {a} = {b_}")
free = sorted({str(s) for e in eqs.values() for s in sp.sympify(e).free_symbols} - {str(a) for a in sol} - {"u", "v"})
print("free constants (appear, not solved):", free)
print()
print("STRICT notion at n = 0 on this fibre (radial0.py; pp = pp2 = 0, beta_1 = 0):")
print(" (R4)_0: j2 R beta_2 = 0, i.e. j2 B2c = j2 B2d = 0 (beta_2 mean-free gauge; B2m drops out of R).")
print("   B2c =", s3[syms["B2c"]], ";  B2d =", s3[syms["B2d"]])
sR4 = sp.solve([s3[syms["B2c"]], s3[syms["B2d"]]], [sg, k], dict=True)
print("   with j2 != 0, real k > 0:", [s_ for s_ in sR4 if s_[k].is_positive])
u, v = sp.symbols("u v")
b3 = s4[syms["B30"]]*u**3 + s4[syms["B21"]]*u**2*v + s4[syms["B12"]]*u*v**2 + s4[syms["B03"]]*v**3
Rb3 = sp.expand(u*sp.diff(b3, v) - v*sp.diff(b3, u))
cc = sp.Symbol("cc")
# (R5_0)_0: j2 R beta_3 = -2 pp4 q u  (pp2 = 0, beta_1 = 0) for some pp4: R beta_3 = cc q u
r5 = sp.Poly(sp.expand(Rb3 - cc*(u**2 + v**2)*u), u, v).coeffs()
print(" (R5_0)_0 with j2 != 0: R beta_3 = cc q u for some cc; conditions:")
for e in r5:
    print("    ", sp.factor(e), "= 0")
print(" at the round point sigma = 0, k = 1:")
for e in r5:
    print("    ", sp.factor(sp.expand(e.subs({sg: 0, k: 1}))), "= 0")
print("PASS circle_fibre")
