"""M309. gs5.py on rational sample points (fast fallback): the same GS -> Boozer disk computation at shape degree 5,
with i1 = 1 and (i2, i3, P2, P3, P4) rational numbers given on the command line, compared with the strict P8 fibre
(scratch/M309_ref/fibre_P8.json) at j2 = 1/2, j4 = i2/4, pp6 = P3, b20 = GS b20.  Also b_2..b_4.
Evidence on sample points only (CLAIM level for the identity in the profiles).
Usage (repo root): swarm/sw run M309 swarm/M309/gs5q.py i2 i3 P2 P3 P4   (rationals like 3/7)
"""
import json
import sys
import time
import sympy as sp

t0 = time.time()
vals = [sp.Rational(x) for x in sys.argv[1:6]]
i2, i3, P2, P3, P4 = vals
a, c = sp.symbols("a c")
P = list(sp.symbols("P0:2")) + [P2, P3, P4]
f = sp.symbols("f0:5")
TOP = 8
A = {j: sp.symbols(f"A{j}_0:{j+1}") for j in (3, 4, 5, 6)}
psi = (a*a + c*c)/2 + sum(sum(A[j][i]*a**(j - i)*c**i for i in range(j + 1)) for j in A)
P_ = lambda e: sp.Poly(sp.expand(e), a, c)
trunc = lambda e, top=TOP: sum((co*a**m*c**n for (m, n), co in P_(e).terms() if m + n <= top), sp.Integer(0))
hom = lambda e, d: sum((co*a**m*c**n for (m, n), co in P_(e).terms() if m + n == d), sp.Integer(0))
R = 1 - a
invR = sum(a**n for n in range(TOP + 1))
dstar = trunc(sp.diff(psi, a, 2) + sp.diff(psi, c, 2) + invR*sp.diff(psi, a), TOP - 4)
grad2 = trunc(sp.diff(psi, a)**2 + sp.diff(psi, c)**2, TOP - 2)
iota = trunc(psi + i2*psi**2 + i3*psi**3)
iotap = trunc(1 + 2*i2*psi + 3*i3*psi**2)
q = 2*psi
gs = trunc(trunc(iota**2)*dstar + trunc(iota*iotap)*grad2 + trunc(R**2*trunc(sum(P[j]*q**j for j in range(5))))
           + trunc(sum(f[j]*q**j for j in range(5))))
sol = {}
eqs = sum((P_(hom(gs, d)).coeffs() for d in range(4) if hom(gs, d) != 0), [])
sol.update(sp.solve(eqs, [P[0], f[0], P[1], f[1]], dict=True)[0])
sol.update(sp.solve(P_(hom(gs, 4).subs(sol)).coeffs(), [f[2]], dict=True)[0])
for j in (3, 4, 5, 6):
    e = P_(hom(gs, j + 2).subs(sol)).coeffs()
    s_ = sp.solve(e, list(A[j]), dict=True)
    assert len(s_) == 1 and set(s_[0]) == set(A[j])
    sol.update({k_: sp.expand(v_) for k_, v_ in s_[0].items()})
psi_s = sp.expand(psi.subs(sol))
U, V = {1: a}, {1: c}
for j in (2, 3, 4, 5):
    Uc, Vc = sp.symbols(f"U{j}_0:{j+1}"), sp.symbols(f"V{j}_0:{j+1}")
    U[j] = sum(Uc[i]*a**(j - i)*c**i for i in range(j + 1))
    V[j] = sum(Vc[i]*a**(j - i)*c**i for i in range(j + 1))
    sym = {Uc[i]: 0 for i in range(1, j + 1, 2)}
    sym.update({Vc[i]: 0 for i in range(0, j + 1, 2)})
    U[j], V[j] = U[j].subs(sym), V[j].subs(sym)
    ud, vd = sum(U.values()), sum(V.values())
    e1 = P_(hom(sp.expand(ud*ud + vd*vd), j + 1) - 2*hom(psi_s, j + 1)).coeffs()
    det = sp.expand(sp.diff(ud, a)*sp.diff(vd, c) - sp.diff(ud, c)*sp.diff(vd, a))
    e2 = P_(hom(det, j - 1) - a**(j - 1)).coeffs()
    unk = [x for x in list(Uc) + list(Vc) if x not in sym]
    extra = {3: [f[3]], 5: [f[4]]}.get(j, [])
    s_ = sp.solve(e1 + e2, unk + extra, dict=True)
    assert len(s_) == 1 and all(x in s_[0] for x in unk + extra), (j, s_)
    for x in extra:
        sol[x] = s_[0].pop(x)
        psi_s = sp.expand(psi_s.subs(x, sol[x]))
    U[j], V[j] = sp.expand(U[j].subs(s_[0])), sp.expand(V[j].subs(s_[0]))
    for i in range(2, j):
        U[i], V[i] = sp.expand(U[i].subs(sol)), sp.expand(V[i].subs(sol))
ud, vd = sp.expand(sum(U.values())), sp.expand(sum(V.values()))
assert all(hom(sp.expand(ud*ud + vd*vd - 2*psi_s), d) == 0 for d in range(2, 7))
x, y = sp.symbols("x y")
tr2 = lambda e, top: sum((co*x**m*y**n for (m, n), co in sp.Poly(sp.expand(e), x, y).terms() if m + n <= top),
                         sp.Integer(0))
ainv, cinv = x, y
for j in (2, 3, 4, 5):
    an = tr2(x - (ud - a).subs({a: ainv, c: cinv}, simultaneous=True), j)
    cn = tr2(y - (vd - c).subs({a: ainv, c: cinv}, simultaneous=True), j)
    ainv, cinv = sp.expand(an), sp.expand(cn)
b = tr2(sum(ainv**n for n in range(6)), 5)
co = lambda e, m, n: sp.Poly(e, x, y).coeff_monomial(x**m*y**n)
names = {2: "b20 b11 b02", 3: "c30 c21 c12 c03", 4: "e40 e31 e22 e13 e04", 5: "g50 g41 g32 g23 g14 g05"}
gsb = {nm: co(b, d_ - i, i) for d_, ns in names.items() for i, nm in enumerate(ns.split())}
gsb.update({f"F{m}_0": co(cinv, m, 0) for m in (2, 3, 4, 5)})
b20v = gsb["b20"]
loc = {nm: sp.Symbol(nm) for nm in "b20 j2 j4 pp6 F5_0".split()}
num = {loc["b20"]: b20v, loc["j2"]: sp.Rational(1, 2), loc["j4"]: i2/4, loc["pp6"]: P3, loc["F5_0"]: 0}
P8 = json.load(open("scratch/M309_ref/fibre_P8.json"))
st = {k_: sp.sympify(v_, locals=loc).subs(num) for k_, v_ in P8["P8"][0].items()}
st.update({k_: sp.sympify(v_, locals=loc).subs(num) for k_, v_ in P8["P7"].items()})
st.update({"b02": 3*b20v - 2, "b11": 0, "F2_0": 0, "c21": 0, "c03": 0, "F3_0": 0, "F5_0": 0,
           "c30": b20v**2 - sp.Rational(17, 24)*b20v + sp.Rational(59, 96),
           "c12": -3*b20v**2 + sp.Rational(47, 8)*b20v - sp.Rational(61, 32)})
print(f"sample i1=1, i2={i2}, i3={i3}, P2={P2}, P3={P3}, P4={P4}: b20 = {b20v} ({time.time() - t0:.1f} s)")
ok = True
for nm in [n for ns in names.values() for n in ns.split()][1:] + ["F2_0", "F3_0", "F4_0", "F5_0"]:
    z = sp.simplify(st[nm] - gsb[nm]) == 0
    ok &= z
    print(f"   {nm}: GS {gsb[nm]}  strict {st[nm]}  {'=' if z else 'DIFFER'}")
print("PASS gs5q (this sample)" if ok else "FAIL gs5q (this sample)")
