"""M309. The strict P6 and P7 fibres on the circle at n = 0, constant data, j2 != 0.
Input: scratch/M309_ref/rows_circle_6.json (rows.py), scratch/M309_ref/radial_fibre.json (radial.py: (R6)_0, (R7)_0 / q).
Steps: m = 2, 3, 4 rows (general k, sigma) -> strict P5 fibre (re-derived: (R4)_0, (R5)_0) -> m = 5 rows (I6,
beta_4 mod q^2) -> (R6)_0 -> m = 6 rows (beta_5) -> (R7)_0 (pp6 existential).  Gauge t1 (theta_B -> theta_B + t1 q)
is tracked: the invariants are c21 + F3_0, c03 + F3_0 (degree 3).
Usage (repo root): swarm/sw run M309 swarm/M309/solve.py
"""
import json
import time
import sympy as sp

t0 = time.time()
d = json.load(open("scratch/M309_ref/rows_circle_6.json"))
names = d.pop("names")
sy = {nm: sp.Symbol(nm) for nm in names}
sub0 = {sy[nm]: 0 for nm in names if nm[0] == "F" and not nm.endswith("_0")}   # constant data
sub0.update({sy["I2"]: 0, sy["L"]: 1/sy["k"]})
E = {key: sp.expand(sp.sympify(val.replace("^", "**"), locals=sy).subs(sub0)) for key, val in d.items()}
k, s, j2, j4, pp4 = sy["k"], sy["s"], sy["j2"], sy["j4"], sy["pp4"]
b20 = sy["b20"]
u, v = sp.symbols("u v")
Rop = lambda f: sp.expand(u*sp.diff(f, v) - v*sp.diff(f, u))
names_of = lambda s_: [sy[x] for x in s_.split()]
form = lambda cs: sum(c*u**(len(cs) - 1 - i)*v**i for i, c in enumerate(cs))
q = u*u + v*v


def coeffs(f):
    return [c for c in sp.Poly(sp.expand(f), u, v).coeffs()]


sol = {}
s2 = sp.solve([E["c20"], E["c21"]], [sy["B10"], sy["B01"]], dict=True)
assert len(s2) == 1
print("m=2 (I2 = 0):", s2[0])
sol.update(s2[0])
assert all(val == 0 for val in s2[0].values())
sol[sy["pp2"]] = sp.Integer(0)          # degree 3: j2 R beta_1 + 2 pp2 u = 0 with beta_1 = 0
s3 = sp.solve([E[f"c3{i}"].subs(sol) for i in range(3)], names_of("I4 a20 a11"), dict=True)
assert len(s3) == 1
sol.update(s3[0])
b3n = names_of("a30 a21 a12 a03")
s4 = sp.solve([sp.expand(E[f"c4{i}"].subs(sol)) for i in range(4)], b3n, dict=True)
assert len(s4) == 1
sol.update(s4[0])
# (R4)_0: j2 R beta_2 = 0  -> beta_2 round: a11 = 0, a20 = a02
r4 = [sp.factor(sp.together(c.subs(sol)/j2)) for c in coeffs(Rop(form(names_of("a20 a11 a02"))))]
print("(R4)_0 / j2:", r4)
s_r4 = [z_ for z_ in sp.solve(r4, [s, k], dict=True) if z_[k].is_positive]
print("   k > 0:", s_r4)
assert s_r4 == [{s: 0, k: 1}]
sol = {a: sp.expand(b.subs({s: 0, k: 1})) for a, b in sol.items()}
sol.update({s: 0, k: 1})
beta3 = form([sp.expand(sol[x]) for x in b3n])
r5 = coeffs(j2*Rop(beta3) + 2*pp4*q*u)       # (R5)_0 at beta_1 = pp2 = 0 (radial.py degree 5)
s_r5 = sp.solve(r5, names_of("F2_0 b11 b02 pp4"), dict=True)
print("(R5)_0:", s_r5)
assert len(s_r5) == 1
strict = s_r5[0]
want = {sy["F2_0"]: 0, sy["b11"]: 0, sy["b02"]: 3*b20 - 2, pp4: -j2**2*(16*b20 - 17)/2}
assert set(strict) == set(want) and all(sp.expand(strict[x] - want[x]) == 0 for x in want)
sol = {a: sp.expand(sp.sympify(b).subs(strict)) for a, b in sol.items()}
sol.update(strict)
print("strict P5 fibre reproduced (M294 verdict 9).  I4 =", sol[sy["I4"]], "  beta_3 =", sp.factor(beta3.subs(strict)))

# ---------------- m = 5 rows
b4n = names_of("d40 d31 d22 d13 d04")
e5 = [sp.expand(E[f"c5{i}"].subs(sol)) for i in range(5)]
A5, _ = sp.linear_eq_to_matrix(e5, b4n + [sy["I6"]])
print("m=5 rows: rank in (beta_4, I6) =", A5.rank(), f"({time.time() - t0:.1f} s)")
s5 = sp.solve(e5, b4n[:4] + [sy["I6"]], dict=True)
assert len(s5) == 1
s5 = {a: sp.factor(b) for a, b in s5[0].items()}
for a, b in s5.items():
    print(f"   {a} = {b}")
sol.update(s5)
beta4 = sp.expand(form([sol.get(x, x) for x in b4n]))
assert sp.expand(beta4.subs(sy["d04"], 0) - beta4 + sy["d04"]*q*q) == 0
print("   d04 enters only as d04 q^2 (kernel of R: the mean gauge)")
rad = json.load(open("scratch/M309_ref/radial_fibre.json"))
loc = dict(sy, u=u, v=v)
R6 = sp.sympify(rad["R6"], locals=loc)
R7 = sp.sympify(rad["R7"], locals=loc)
c6 = [sp.factor(sp.expand(c.subs(sol))) for c in coeffs(R6.subs(sol))]
print("(R6)_0 coefficients (j2 R beta_4 - pp4 q (S_2 - <S_2>)) / q on the fibre:")
for c in c6:
    print("   ", c)
odd3 = names_of("c21 c03 F3_0")
s6 = sp.solve([sp.cancel(c/j2**2) for c in c6], names_of("c30 c12 c21 c03"), dict=True)
print("(R6)_0 solved:", s6)
assert len(s6) == 1
s6 = s6[0]
assert sp.expand(s6[sy["c21"]] + sy["F3_0"]) == 0 and sp.expand(s6[sy["c03"]] + sy["F3_0"]) == 0
print("   => c21 + f3 = c03 + f3 = 0 : the gauge orbit of c21 = c03 = f3 = 0 under t1 (see gauge.py)")
sol = {a: sp.expand(sp.sympify(b).subs(s6)) for a, b in sol.items()}
sol.update(s6)
print("strict P6 fibre: c30 =", sp.factor(s6[sy["c30"]]), ", c12 =", sp.factor(s6[sy["c12"]]),
      ", c21 = c03 = -f3;  I6 =", sp.factor(sol[sy["I6"]]))
print("   not read at P6 on the fibre: b_4, f_4, b_5, f_5 (rows c5j above)")
json.dump({str(a): str(b) for a, b in sol.items()}, open("scratch/M309_ref/fibre_P6.json", "w"), indent=0)

# ---------------- m = 6 rows
b5n = names_of("y50 y41 y32 y23 y14 y05")
e6 = [sp.expand(E[f"c6{i}"].subs(sol)) for i in range(6)]
A6, _ = sp.linear_eq_to_matrix(e6, b5n)
print("m=6 rows: matrix in beta_5:", A6.tolist(), " det =", A6.det(), f"({time.time() - t0:.1f} s)")
for i, e in enumerate(e6):
    used = sorted(str(x) for x in e.free_symbols)
    print(f"   c6{i} reads {used}")
s7rows = sp.solve(e6, b5n, dict=True)
if len(s7rows) != 1:
    # beta_5 not determined: the singular combination is a condition on the data
    print("m=6 rows: beta_5 not unique; solving for data instead")
    raise SystemExit(3)
s7rows = {a: sp.factor(b) for a, b in s7rows[0].items()}
for a, b in s7rows.items():
    print(f"   {a} = {b}")
sol.update(s7rows)
c7 = [sp.factor(sp.expand(c.subs(sol))) for c in coeffs(R7.subs(sol))]
print("(R7)_0 coefficients (j2 R beta_5 - pp4 q S_3 - pp6 q^2 S_1 + j4 q R beta_3) / q on the fibre:")
for c in c7:
    print("   ", c)
pp6 = sp.Symbol("pp6")
sy["pp6"] = pp6
unk = names_of("e40 e31 e22 e13 e04 F4_0 pp6")
A7, rhs7 = sp.linear_eq_to_matrix([sp.expand(c) for c in c7], unk)
print("(R7)_0 linear in", unk, ": rank", A7.rank(), "of", len(c7), "equations")
print("   other symbols in (R7)_0:", sorted({str(x) for c in c7 for x in c.free_symbols} - {str(x) for x in unk}))
s7 = sp.solve(c7, unk, dict=True)
print("(R7)_0 solved:")
for z_ in s7:
    for a, b in z_.items():
        print(f"   {a} = {sp.factor(b)}")
odd4 = [c for c in c7 if c.has(sy["F3_0"]) or c.has(sy["e31"])]
Aodd, _ = sp.linear_eq_to_matrix([sp.expand(c/j2**2) for c in odd4], names_of("F4_0 e13 e31 F3_0"))
print("odd part of (R7)_0 in (F4_0, e13, e31 | F3_0):", Aodd.tolist(), " det of the first 3 columns =",
      Aodd[:, :3].det())
assert Aodd[:, :3].det() != 0
print("   => f4, e13, e31 are fixed multiples of f3: one odd line in total (the t1 orbit, gauge.py)")
json.dump({"P7": [{str(a): str(b) for a, b in z_.items()} for z_ in s7],
           "beta5": {str(a): str(b) for a, b in s7rows.items()}},
          open("scratch/M309_ref/fibre_P7.json", "w"), indent=0)
print(f"done ({time.time() - t0:.1f} s)")
