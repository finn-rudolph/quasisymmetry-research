"""M309. Grad-Shafranov -> Boozer disk at shape degree 5 (b_5, f_5), same exact statements as gs3.py (the map is
kinematic through degree 5: u^2 + v^2 = 2 psi, det d(u, v)/d(a, c) = F/R = 1/(1 - a) + O(rho^6), b = 1/(1 - a)
+ O(rho^6), binormal = Z), symmetric gauge (u even, v odd in c).
Scaling: GS  iota^2 Delta* psi + iota iota' |grad psi|^2 + R^2 p_psi + F F_psi = 0  is homogeneous of degree 2
in (iota, p_psi, F F_psi), so psi(a, c), hence the whole Boozer disk map and b, depend only on i2/i1, i3/i1,
P_j/i1^2, f_j/i1^2.  We set i1 = 1 (j2 = 1/2) and restore i1 by this scaling at the end:
   i2 -> i2/i1, i3 -> i3/i1, P_j -> P_j/i1^2.
iota = i1 psi + i2 psi^2 + i3 psi^3 (j2 = i1/2, j4 = i2/4, j6 = i3/8), p_psi = sum P_j q^j (pp4 = P2, pp6 = P3,
pp8 = P4).  Writes scratch/M309_ref/gs5.json with b_2..b_5 and f_2..f_5 in terms of (b20, j2, j4, j6, pp6, pp8).
Usage (repo root): swarm/sw run M309 swarm/M309/gs5.py
"""
import json
import time
import sympy as sp

t0 = time.time()
a, c = sp.symbols("a c")
i2, i3 = sp.symbols("i2 i3")
P = sp.symbols("P0:5")
f = sp.symbols("f0:5")
TOP = 8
A = {j: sp.symbols(f"A{j}_0:{j+1}") for j in (3, 4, 5, 6)}
psi = (a*a + c*c)/2 + sum(sum(A[j][i]*a**(j - i)*c**i for i in range(j + 1)) for j in A)
gens = (a, c)


def P_(e):
    return sp.Poly(sp.expand(e), *gens)


def trunc(e, top=TOP):
    return sum((co*a**m*c**n for (m, n), co in P_(e).terms() if m + n <= top), sp.Integer(0))


def hom(e, d):
    return sum((co*a**m*c**n for (m, n), co in P_(e).terms() if m + n == d), sp.Integer(0))


R = 1 - a
invR = sum(a**n for n in range(TOP + 1))
dstar = trunc(sp.diff(psi, a, 2) + sp.diff(psi, c, 2) + invR*sp.diff(psi, a), TOP - 4)
grad2 = trunc(sp.diff(psi, a)**2 + sp.diff(psi, c)**2, TOP - 2)
iota = trunc(psi + i2*psi**2 + i3*psi**3)
iotap = trunc(1 + 2*i2*psi + 3*i3*psi**2)
q = 2*psi
gs = trunc(trunc(iota**2)*dstar + trunc(iota*iotap)*grad2 + trunc(R**2*trunc(sum(P[j]*q**j for j in range(5))))
           + trunc(sum(f[j]*q**j for j in range(5))))
print(f"GS built ({time.time() - t0:.1f} s)")
sol = {}
eqs = sum((P_(hom(gs, d)).coeffs() for d in range(4) if hom(gs, d) != 0), [])
sol.update(sp.solve(eqs, [P[0], f[0], P[1], f[1]], dict=True)[0])
sol.update(sp.solve(P_(hom(gs, 4).subs(sol)).coeffs(), [f[2]], dict=True)[0])
for j in (3, 4, 5, 6):
    e = P_(hom(gs, j + 2).subs(sol)).coeffs()
    s_ = sp.solve(e, list(A[j]), dict=True)
    assert len(s_) == 1 and set(s_[0]) == set(A[j])
    sol.update({k_: sp.expand(v_) for k_, v_ in s_[0].items()})
    print(f"psi_{j} solved ({time.time() - t0:.1f} s)")
psi_s = sp.expand(psi.subs(sol))
U = {1: a}
V = {1: c}
for j in (2, 3, 4, 5):
    Uc = sp.symbols(f"U{j}_0:{j+1}")
    Vc = sp.symbols(f"V{j}_0:{j+1}")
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
        sol[x] = sp.expand(s_[0].pop(x))
        print(f"degree {j}: toroidal-flux compatibility fixes {x} = {sp.factor(sol[x])}")
        psi_s = sp.expand(psi_s.subs(x, sol[x]))
    U[j] = sp.expand(U[j].subs(s_[0]))
    V[j] = sp.expand(V[j].subs(s_[0]))
    for i in range(2, j):
        U[i], V[i] = sp.expand(U[i].subs(sol)), sp.expand(V[i].subs(sol))
    print(f"map degree {j} ({time.time() - t0:.1f} s)")
ud, vd = sp.expand(sum(U.values())), sp.expand(sum(V.values()))
assert all(hom(sp.expand(ud*ud + vd*vd - 2*psi_s), d) == 0 for d in range(2, 7))
detf = sp.expand(sp.diff(ud, a)*sp.diff(vd, c) - sp.diff(ud, c)*sp.diff(vd, a))
assert all(sp.expand(hom(detf, d) - a**d) == 0 for d in range(5))
x, y = sp.symbols("x y")
tr2 = lambda e, top: sum((co*x**m*y**n for (m, n), co in sp.Poly(sp.expand(e), x, y).terms() if m + n <= top),
                         sp.Integer(0))
ainv, cinv = x, y
for j in (2, 3, 4, 5):
    an = tr2(x - (ud - a).subs({a: ainv, c: cinv}, simultaneous=True), j)
    cn = tr2(y - (vd - c).subs({a: ainv, c: cinv}, simultaneous=True), j)
    ainv, cinv = sp.expand(an), sp.expand(cn)
for d_ in range(2, 6):
    chk = sp.Poly(sp.expand(ud.subs({a: ainv, c: cinv}, simultaneous=True)), x, y)
    assert all(co == 0 for (m, n), co in chk.terms() if m + n == d_)
b = tr2(sum(ainv**n for n in range(6)), 5)
co = lambda e, m, n: sp.Poly(e, x, y).coeff_monomial(x**m*y**n)
names = {2: "b20 b11 b02", 3: "c30 c21 c12 c03", 4: "e40 e31 e22 e13 e04", 5: "g50 g41 g32 g23 g14 g05"}
gsb = {}
for d_, ns in names.items():
    for i, nm in enumerate(ns.split()):
        gsb[nm] = sp.expand(co(b, d_ - i, i))
for m in (2, 3, 4, 5):
    gsb[f"F{m}_0"] = sp.expand(co(cinv, m, 0))
# restore i1 by scaling, then express in disk profiles: i1 = 2 j2, i2 = 4 j4, i3 = 8 j6, P2 = pp4, P3 = pp6, P4 = pp8
i1, j2, j4, j6, pp4, pp6, pp8, b20 = sp.symbols("i1 j2 j4 j6 pp4 pp6 pp8 b20")
scale = {i2: i2/i1, i3: i3/i1, P[2]: P[2]/i1**2, P[3]: P[3]/i1**2, P[4]: P[4]/i1**2}
disk = {i1: 2*j2, i2: 4*j4, i3: 8*j6, P[2]: pp4, P[3]: pp6, P[4]: pp8}
out = {nm: sp.expand(val.subs(scale, simultaneous=True).subs(disk)) for nm, val in gsb.items()}
pp4_b20 = sp.solve(sp.Eq(out["b20"], b20), pp4)[0]
print("b20 <-> pp4:", sp.factor(pp4_b20))
out = {nm: sp.factor(sp.expand(val.subs(pp4, pp4_b20))) for nm, val in out.items()}
for nm, val in out.items():
    print(f"   GS {nm} = {val}")
json.dump({nm: str(val) for nm, val in out.items()}, open("scratch/M309_ref/gs5.json", "w"), indent=0)
print(f"written scratch/M309_ref/gs5.json ({time.time() - t0:.1f} s)")
