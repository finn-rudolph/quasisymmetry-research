"""M309 referee: the strict P5..P8 fibres from the referee's own rows and radial residuals (ref_rows.py).

Circle, n = 0, constant data, k = 1, sigma = 0 (strict P5 with j2 != 0 forces these: M294 verdict 9).
Order of the solve (each step uses only what the jet of that order carries):
  c10 -> I2;  r1 -> pp;  m=2 rows -> beta_1;  r3 -> pp2;  m=3 rows -> I4, beta_2;  r4;  m=4 rows -> beta_3;
  r5 (pp4 existential) -> strict P5;  m=5 rows -> beta_4, I6;  r6 -> strict P6;  m=6 rows -> beta_5;
  r7 (pp6 existential) -> strict P7;  m=7 rows -> beta_6, I8;  r8 -> strict P8.
Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_solve.py [TOPM]
"""
import json
import sys
import time
import sympy as sp

t0 = time.time()
TOPM = int(sys.argv[1]) if len(sys.argv) > 1 else 7
d = json.load(open(f"scratch/M309_ref/myrows_{TOPM}.json"))
names = d.pop("names")
sy = {nm: sp.Symbol(nm) for nm in names}
u, v = sy["u"], sy["v"]
P = lambda s: sp.expand(sp.sympify(s.replace("^", "**"), locals=sy))
E = {k_: P(v_) for k_, v_ in d.items() if k_[0] in "cr"}
Rop = lambda f: sp.expand(u*sp.diff(f, v) - v*sp.diff(f, u))
q = u*u + v*v
j2 = sy["j2"]
sol = {}


def S_(e):
    return sp.expand(sp.sympify(e).subs(sol))


def coeffs(f):
    f = sp.expand(f)
    return [] if f == 0 else sp.Poly(f, u, v).coeffs()


def be(dd):
    return [sy[f"be{dd}_{i}"] for i in range(dd + 1)]


def bb(dd):
    return [sy[f"b{dd}_{i}"] for i in range(dd + 1)]


def solve_into(eqs, unk, label, keep=()):
    eqs = [e for e in (S_(x) for x in eqs) if e != 0]
    A, rhs = sp.linear_eq_to_matrix(eqs, unk)
    rk = A.rank()
    s = sp.solve(eqs, unk, dict=True)
    assert len(s) == 1, (label, s)
    s = {a: sp.factor(b_) for a, b_ in s[0].items()}
    for a in list(sol):
        sol[a] = sp.expand(sp.sympify(sol[a]).subs(s))
    sol.update(s)
    print(f"{label}: {len(eqs)} equations, rank {rk} in {len(unk)} unknowns; free: "
          f"{[x for x in unk if x not in s]}  ({time.time() - t0:.1f} s)", flush=True)
    return s


solve_into([E["c10"]], [sy["I2"]], "c10 (pairing)")
solve_into(coeffs(E["r1"]), [sy["pp"]], "r1")
solve_into([E["c20"], E["c21"]], be(1), "m=2 rows")
solve_into(coeffs(E["r3"]), [sy["pp2"]], "r3")
s3 = solve_into([E[f"c3{i}"] for i in range(3)], [sy["I4"]] + be(2), "m=3 rows")
print("   I4 =", sol[sy["I4"]], "; beta_2 =", sp.factor(sum(S_(x)*m_ for x, m_ in zip(be(2), [u*u, u*v, v*v]))))
r4 = coeffs(E["r4"])
print("   r4 on this fibre:", [sp.factor(S_(x)) for x in r4])
solve_into([E[f"c4{i}"] for i in range(4)], be(3), "m=4 rows")
r5 = [S_(x) for x in coeffs(E["r5"])]
s5 = sp.solve(r5, [sy["f2"], sy["b2_1"], sy["b2_2"], sy["pp4"]], dict=True)
print("r5 solved:", s5)
assert len(s5) == 1
s5 = s5[0]
for a in list(sol):
    sol[a] = sp.expand(sp.sympify(sol[a]).subs(s5))
sol.update(s5)
b20 = sy["b2_0"]
assert sp.expand(sol[sy["b2_2"]] - (3*b20 - 2)) == 0 and sol[sy["b2_1"]] == 0 and sol[sy["f2"]] == 0
assert sp.expand(sol[sy["pp4"]] + j2**2*(16*b20 - 17)/2) == 0
print("STRICT P5 (k = 1, sigma = 0): f2 = b11 = 0, b02 = 3 b20 - 2, pp4 = -j2^2 (16 b20 - 17)/2  [M294 verdict 9]")

# ---- P6
used = lambda e: sorted(str(x) for x in S_(e).free_symbols - {u, v})
for i in range(5):
    print(f"   c5{i} on the P5 fibre reads {used(E[f'c5{i}'])}")
solve_into([E[f"c5{i}"] for i in range(5)], be(4) + [sy["I6"]], "m=5 rows")
print("   I6 =", sp.factor(sol[sy["I6"]]))
r6 = [S_(x) for x in coeffs(E["r6"])]
print("   r6 reads", sorted({str(x) for e in r6 for x in e.free_symbols}))
s6 = solve_into(r6, bb(3) + [sy["f3"]], "r6")
print("STRICT P6:", {a: sol[a] for a in bb(3) + [sy["f3"]] if a in sol})
out = {"P6": {str(a): str(sol[a]) for a in bb(3) + [sy["I6"]] if a in sol}}

# ---- P7
if TOPM >= 6:
    for i in range(6):
        print(f"   c6{i} on the P6 fibre reads {used(E[f'c6{i}'])}")
    solve_into([E[f"c6{i}"] for i in range(6)], be(5), "m=6 rows")
    r7 = [S_(x) for x in coeffs(E["r7"])]
    print("   r7 reads", sorted({str(x) for e in r7 for x in e.free_symbols}))
    solve_into(r7, bb(4) + [sy["f4"], sy["pp6"]], "r7")
    for a in bb(4) + [sy["f4"]]:
        print(f"   {a} = {sp.factor(sol.get(a, a))}")
    out["P7"] = {str(a): str(sol[a]) for a in bb(4) + [sy["f4"], sy["f3"]] if a in sol}

# ---- P8 (gauge f3 = 0 optional: keep f3)
if TOPM >= 7:
    for i in range(7):
        print(f"   c7{i} on the P7 fibre reads {used(E[f'c7{i}'])}")
    solve_into([E[f"c7{i}"] for i in range(7)], be(6) + [sy["I8"]], "m=7 rows")
    print("   I8 =", sp.factor(sol[sy["I8"]]))
    r8 = [S_(x) for x in coeffs(E["r8"])]
    print("   r8 reads", sorted({str(x) for e in r8 for x in e.free_symbols}))
    solve_into(r8, bb(5) + [sy["f5"]], "r8")
    for a in bb(5) + [sy["f5"]]:
        print(f"   {a} = {sp.factor(sol.get(a, a))}")
    out["P8"] = {str(a): str(sol[a]) for a in bb(5) + [sy["f5"], sy["I8"]] if a in sol}
# ---- P9
if TOPM >= 8:
    for i in range(8):
        print(f"   c8{i} on the P8 fibre reads {used(E[f'c8{i}'])}")
    solve_into([E[f"c8{i}"] for i in range(8)], be(7), "m=8 rows")
    r9 = [S_(x) for x in coeffs(E["r9"])]
    print("   r9 reads", sorted({str(x) for e in r9 for x in e.free_symbols}))
    solve_into(r9, bb(6) + [sy["f6"], sy["pp8"]], "r9")
    for a in bb(6) + [sy["f6"]]:
        print(f"   {a} = {sp.factor(sol.get(a, a))}")
    out["P9"] = {str(a): str(sol[a]) for a in bb(6) + [sy["f6"]] if a in sol}
json.dump(out, open(f"scratch/M309_ref/myfibre_{TOPM}.json", "w"), indent=0)
print(f"done ({time.time() - t0:.1f} s)")
