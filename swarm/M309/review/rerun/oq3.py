"""M309, optional task 5: M278 open question 3 in its literal form at n = 0 on the circle.
Rows m = 2..5 with NON-QS b_5(l) and beta_4(l) (rows_b5fun.py).  On the strict P5 fibre (constant data otherwise):
 - the m = 5 rows read b_5 only through G5j_1 = d/dl of its coefficients, linearly;
 - solve them for beta_4 (mod q^2) and I6: beta_4 = beta_4^QS + L(G5'), I6 = I6^QS + M(G5');
 - the degree-4 radial equation on the fibre reads D beta_4 = -j2 q R beta_2 + pp2 (...) = 0 (radial.txt), so
   beta_4 is constant; I6 is a constant profile coefficient.  For periodic G5j the means of G5j' vanish, so
   L(G5') and M(G5') vanish identically, beta_4 = beta_4^QS, and (R6) (solvable iff its l-mean vanishes) is the QS
   (R6)_0 of solve.txt: b_3 must satisfy the P6 relations.  Non-QS b_5 does not help.
Usage (repo root): swarm/sw run M309 swarm/M309/oq3.py
"""
import json
import sympy as sp

d = json.load(open("scratch/M309_ref/rows_circle_5_b5fun.json"))
names = d.pop("names")
sy = {nm: sp.Symbol(nm) for nm in names}
zero = {sy[nm]: 0 for nm in names if (nm[0] == "F" and not nm.endswith("_0"))
        or (nm[:2] == "D4" and not nm.endswith("_0"))}
zero.update({sy["I2"]: 0, sy["L"]: 1, sy["k"]: 1, sy["s"]: 0, sy["F2_0"]: 0, sy["b11"]: 0,
             sy["b02"]: 3*sy["b20"] - 2, sy["pp2"]: 0, sy["B10"]: 0, sy["B01"]: 0})
E = {key: sp.expand(sp.sympify(val.replace("^", "**"), locals=sy).subs(zero)) for key, val in d.items()}
sol = {}
for m, unk in ((3, "I4 a20 a11"), (4, "a30 a21 a12 a03")):
    s_ = sp.solve([E[f"c{m}{i}"].subs(sol) for i in range(m)], [sy[x] for x in unk.split()], dict=True)
    assert len(s_) == 1
    sol.update(s_[0])
e5 = [sp.expand(E[f"c5{i}"].subs(sol)) for i in range(5)]
G5p = [sy[f"G5{j}_1"] for j in range(6)]
G5 = [sy[f"G5{j}_0"] for j in range(6)]
reads = sorted({str(x) for e in e5 for x in e.free_symbols if str(x).startswith("G5")})
print("m=5 rows on the fibre read, of b_5:", reads)
assert all(sp.diff(e, x) == 0 for e in e5 for x in G5), "undifferentiated b_5 enters"
assert all(sp.diff(e, x, 2) == 0 for e in e5 for x in G5p), "nonlinear in b_5'"
D4 = [sy[f"D4{j}_0"] for j in range(5)]
s5 = sp.solve(e5, D4[:4] + [sy["I6"]], dict=True)
assert len(s5) == 1
s5 = s5[0]
for a, b in s5.items():
    lin = {str(x): sp.factor(sp.diff(b, x)) for x in G5p if sp.diff(b, x) != 0}
    print(f"   {a} = [QS value] + sum of G5j': {lin}")
    qs = sp.expand(b.subs({x: 0 for x in G5p}))
    print(f"        QS value: {sp.factor(qs)}")
Mc = [sp.diff(s5[sy["I6"]], x) for x in G5p]
print("I6 constant and beta_4 constant (degree-4 radial equation) force these combinations of b_5' to vanish;")
print("their l-means vanish anyway (periodic b_5), so beta_4 = beta_4^QS and the l-mean of (R6) is the QS (R6)_0.")
print("=> a strict P5 jet with b_3 off the P6 relations of solve.txt has no strict P6 extension, even with non-QS"
      " b_5.  (It has a literal P6 extension, QS or not: the m = 5 rows are always solvable, rank 5.)")
print("PASS oq3")
