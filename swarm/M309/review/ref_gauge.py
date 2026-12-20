"""M309 referee: the odd freedom of the strict P6/P7/P8 fibres is exactly the orbit of the Boozer gauge
theta_B -> theta_B + t(psi), t = t1 q + t2 q^2, computed with the EXACT rotation (second order in t1 included).
X~ = X o rot_(-t), b~ = b o rot_(-t) (frame components are scalars on the disk); f~_m = u^m coefficient of the
binormal component L~_m (the engine's convention: the particular part of L_m has v-degree >= 1).
Start: the referee's strict fibre (ref_solve.py, own rows) at the up-down symmetric point f3 = f5 = 0.
Check: b~_3, b~_4, f~_4 and b~_5 equal the referee's strict fibre at f3 = f~_3, f5 = f~_5, through degree 5.
Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_gauge.py
"""
import json
import runpy
import sys
import sympy as sp

sys.argv = ["ref_solve.py", "7"]
ns = runpy.run_path("swarm/M309/review/ref_solve.py")
sol, sy, u, v = ns["sol"], ns["sy"], ns["u"], ns["v"]
d = json.load(open("scratch/M309_ref/myrows_7.json"))
f3, f5 = sy["f3"], sy["f5"]
t1, t2 = sp.symbols("t1 t2")
TOP = 5


def trunc(e, top=TOP):
    e = sp.expand(e)
    if e == 0:
        return e
    return sum((c*u**i*v**j for (i, j), c in sp.Poly(e, u, v).terms() if i + j <= top), sp.Integer(0))


def hom(e, k):
    e = sp.expand(e)
    if e == 0:
        return e
    return sum((c*u**i*v**j for (i, j), c in sp.Poly(e, u, v).terms() if i + j == k), sp.Integer(0))


sym0 = {f3: 0, f5: 0}
full = lambda e: sp.expand(sp.sympify(e).subs(sol).subs(sym0))
b0 = 1 + u + sum(sy[f"b{k}_{i}"]*u**(k - i)*v**i for k in range(2, TOP + 1) for i in range(k + 1))
b0 = full(b0)
L0 = v + sum(full(sp.sympify(d[f"X{m}_1"].replace("^", "**"), locals=sy)) for m in range(2, TOP + 1))
for m in range(2, 6):
    Lm = hom(L0, m)
    assert all(sp.Poly(Lm, u, v).coeff_monomial(u**m) == 0 for _ in [0]), "f_m != 0 at the symmetric point"
q = u*u + v*v
t = t1*q + t2*q*q
cs, sn = 1 - t**2/2, t                       # through degree 5 (t^3 = O(q^3))
rot = {u: u*cs + v*sn, v: -u*sn + v*cs}
bt = trunc(sp.expand(b0.subs(rot, simultaneous=True)))
Lt = trunc(sp.expand(L0.subs(rot, simultaneous=True)))
ft = {m: sp.Poly(hom(Lt, m), u, v).coeff_monomial(u**m) for m in range(2, 6)}
print("gauge orbit: f~2 =", ft[2], " f~3 =", sp.factor(ft[3]), " f~4 =", sp.factor(ft[4]), " f~5 =", sp.factor(ft[5]))
# strict fibre at f3 = f~3, f5 = f~5 (keep terms through t1^2, t2; degree 5 sees at most t1^2)
on = {f3: ft[3], f5: ft[5]}
ok = True
for k in (3, 4, 5):
    for i in range(k + 1):
        nm = sy[f"b{k}_{i}"]
        strict = sp.expand(sp.sympify(sol[nm]).subs(on))
        orbit = sp.Poly(hom(bt, k), u, v).coeff_monomial(u**(k - i)*v**i)
        diff = sp.expand(strict - orbit)
        # exact: degrees 3, 4 see the rotation to first order in t1 only, degree 5 to t1^2 and t2 (t^3 = O(q^3))
        z = sp.expand(diff) == 0
        ok &= z
        print(f"   b{k}_{i}: strict(f3 = f~3, f5 = f~5) = orbit: {z}")
strict_f4 = sp.expand(sp.sympify(sol[sy["f4"]]).subs(on))
z = sp.expand(strict_f4 - ft[4]) == 0
ok &= z
print("   f4: strict = orbit:", z)
print("PASS: the odd strict freedom through degree 5 is the Boozer-gauge orbit (exact rotation, t1^2 included)"
      if ok else "FAIL")
