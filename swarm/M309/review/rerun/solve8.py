"""M309. The strict P8 fibre on the circle at n = 0, constant data, j2 != 0, in the gauge f3 = 0 (= c03 = 0 on the
P6 fibre; the t1 orbit is settled in gauge.py).  Input: scratch/M309_ref/rows_circle_7.json (rows8.py),
scratch/M309_ref/radial_fibre.json (radial.py: (R7)_0), scratch/M309_ref/radial_fibre8.json (radial8.py: (R8)_0).
Steps as solve.py through P7, then the m = 7 rows (beta_6 mod q^3, I8) and (R8)_0 (pp8 does not enter).
Usage (repo root): swarm/sw run M309 swarm/M309/solve8.py
"""
import json
import time
import sympy as sp

t0 = time.time()
d = json.load(open("scratch/M309_ref/rows_circle_7.json"))
names = d.pop("names")
sy = {nm: sp.Symbol(nm) for nm in names}
sub0 = {sy[nm]: 0 for nm in names if nm[0] == "F" and not nm.endswith("_0")}   # constant data
sub0.update({sy["I2"]: 0, sy["L"]: 1/sy["k"], sy["k"]: 1, sy["s"]: 0, sy["F2_0"]: 0, sy["b11"]: 0,
             sy["b02"]: 3*sy["b20"] - 2, sy["pp2"]: 0, sy["B10"]: 0, sy["B01"]: 0})
E = {key: sp.expand(sp.sympify(val.replace("^", "**"), locals=sy).subs(sub0)) for key, val in d.items()}
print(f"rows loaded on the circle, k = 1, sigma = 0, f2 = b11 = 0, b02 = 3 b20 - 2 ({time.time() - t0:.1f} s)")
assert E["c20"] == 0 and E["c21"] == 0, "m = 2 rows with beta_1 = 0"
j2, j4, b20 = sy["j2"], sy["j4"], sy["b20"]
u, v = sp.symbols("u v")
Rop = lambda f: sp.expand(u*sp.diff(f, v) - v*sp.diff(f, u))
N = lambda s_: [sy[x] for x in s_.split()]
form = lambda cs: sum(c*u**(len(cs) - 1 - i)*v**i for i, c in enumerate(cs))
q = u*u + v*v
coeffs = lambda f: sp.Poly(sp.expand(f), u, v).coeffs()
sol = {}


def step(rows, unk, label):
    eqs = [sp.expand(sp.sympify(E[r_]).subs(sol)) for r_ in rows]
    A, _ = sp.linear_eq_to_matrix(eqs, unk)
    s_ = sp.solve(eqs, unk, dict=True)
    assert len(s_) == 1, (label, s_)
    s_ = {a: sp.factor(b) for a, b in s_[0].items()}
    print(f"{label}: rank {A.rank()} in {unk}; solved {list(s_)} ({time.time() - t0:.1f} s)")
    for a, b in s_.items():
        sol.update({x: sp.expand(sp.sympify(y).subs({a: b})) for x, y in sol.items()})
    sol.update(s_)
    left = [sp.expand(e.subs(sol)) for e in eqs]
    assert all(e == 0 for e in left), (label, left)
    return s_


step(["c30", "c31", "c32"], N("I4 a20 a11"), "m=3")
step([f"c4{i}" for i in range(4)], N("a30 a21 a12 a03"), "m=4")
assert sp.expand(sol[sy["I4"]] - j2) == 0
step([f"c5{i}" for i in range(5)], N("d40 d31 d22 d13 I6"), "m=5")
# (R6)_0 on the P6 fibre, gauge f3 = 0 (solve.txt: c21 = c03 = -f3)
sol.update({sy["F3_0"]: 0})
sol = {a: sp.expand(sp.sympify(b).subs(sy["F3_0"], 0)) for a, b in sol.items()}
P6 = {sy["c30"]: b20**2 - sp.Rational(17, 24)*b20 + sp.Rational(59, 96),
      sy["c12"]: -3*b20**2 + sp.Rational(47, 8)*b20 - sp.Rational(61, 32), sy["c21"]: 0, sy["c03"]: 0}
rad = json.load(open("scratch/M309_ref/radial_fibre.json"))
rad8 = json.load(open("scratch/M309_ref/radial_fibre8.json"))
pp6, pp4 = sp.Symbol("pp6"), sy["pp4"]
loc = dict(sy, u=u, v=v, pp6=pp6)
pp4v = -j2**2*(16*b20 - 17)/2
sol[pp4] = pp4v
sol = {a: sp.expand(sp.sympify(b).subs(pp4, pp4v)) for a, b in sol.items()}
R6 = sp.sympify("0", locals=loc)
# re-derive (R6)_0 here as a check: j2 R beta_4 = pp4 q (S_2 - <S_2>), S_2 - <S_2> = (4 b20 - 1)(u^2 - v^2)/2
beta4 = form([sol.get(x, x) for x in N("d40 d31 d22 d13 d04")])
c6 = coeffs(j2*Rop(beta4) - pp4v*q*(4*b20 - 1)*(u*u - v*v)/2)
s6 = sp.solve(c6, N("c30 c12 c21 c03"), dict=True)
assert len(s6) == 1 and all(sp.expand(s6[0][x] - P6[x]) == 0 for x in P6)
print("(R6)_0 in gauge f3 = 0: c21 = c03 = 0, c30, c12 as solve.txt")
sol = {a: sp.expand(sp.sympify(b).subs(P6)) for a, b in sol.items()}
sol.update(P6)
step([f"c6{i}" for i in range(6)], N("y50 y41 y32 y23 y14 y05"), "m=6")
R7 = sp.sympify(rad["R7"], locals=loc)
c7 = [sp.expand(c.subs(sol)) for c in coeffs(R7.subs(sol))]
s7 = sp.solve(c7, N("e40 e31 e22 e13 e04 F4_0"), dict=True)
assert len(s7) == 1
s7 = {a: sp.factor(b) for a, b in s7[0].items()}
print("(R7)_0 in gauge f3 = 0:", s7)
assert s7[sy["e31"]] == 0 and s7[sy["e13"]] == 0 and s7[sy["F4_0"]] == 0
sol = {a: sp.expand(sp.sympify(b).subs(s7)) for a, b in sol.items()}
sol.update(s7)
# ---------------- m = 7 rows
b6n = N("z60 z51 z42 z33 z24 z15 z06")
e7 = [sp.expand(E[f"c7{i}"].subs(sol)) for i in range(7)]
for i, e in enumerate(e7):
    print(f"   c7{i} reads", sorted(str(x) for x in e.free_symbols))
A7, _ = sp.linear_eq_to_matrix(e7, b6n + N("I8"))
print("m=7 rows: matrix in (beta_6, I8):", A7.tolist(), "rank", A7.rank())
s_m7 = sp.solve(e7, b6n[:6] + N("I8"), dict=True)
assert len(s_m7) == 1
s_m7 = {a: sp.factor(b) for a, b in s_m7[0].items()}
for a, b in s_m7.items():
    print(f"   {a} = {b}")
beta6 = sp.expand(form([s_m7.get(x, x) for x in b6n]))
assert sp.expand(beta6.subs(sy["z06"], 0) - beta6 + sy["z06"]*q**3) == 0
print("   z06 enters only as z06 q^3 (mean gauge)")
sol.update(s_m7)
R8 = sp.sympify(rad8["R8"], locals=loc)
c8 = [sp.factor(sp.expand(c.subs(sol))) for c in coeffs(R8.subs(sol))]
print("(R8)_0 coefficients on the P7 fibre:")
for c in c8:
    print("   ", c)
others = sorted({str(x) for c in c8 for x in c.free_symbols})
print("   symbols:", others)
unk8 = N("g50 g41 g32 g23 g14 g05 F5_0")
A8, _ = sp.linear_eq_to_matrix([sp.expand(c) for c in c8], unk8)
print("(R8)_0 linear in b_5, f5: rank", A8.rank(), "of", len(c8))
s8 = sp.solve(c8, N("g50 g32 g14 g41 g23 g05"), dict=True)
print("(R8)_0 solved for b_5 (f5 left free):")
for z_ in s8:
    for a, b in z_.items():
        print(f"   {a} = {sp.factor(b)}")
json.dump({"P8": [{str(a): str(b) for a, b in z_.items()} for z_ in s8], "P7": {str(a): str(b) for a, b in s7.items()},
           "I8": str(sol[sy["I8"]])}, open("scratch/M309_ref/fibre_P8.json", "w"), indent=0)
print(f"done ({time.time() - t0:.1f} s)")
