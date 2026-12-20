"""M309. Grad-Shafranov at iota(0) = 0 != iota'(0) mapped to the Boozer disk through b_4, f_4 (independent of the
disk equations from the start).  Own retyping of the M294 GS setting (gs0.py / review/gs_free.py):
    iota^2 Delta* psi + iota iota' |grad psi|^2 + R^2 p_psi + F F_psi = 0,  R = 1 - a, Z = c,
psi = toroidal flux / 2 pi, iota = i1 psi + i2 psi^2, p_psi = sum P_j q^j, F F_psi = sum f_j q^j (q = 2 psi).
Boozer disk (u_d, v_d), exact statements used:
  (i)  u_d^2 + v_d^2 = 2 psi;
  (ii) d(psi, theta_B)/d(a, c) = R B^2/(G + iota I) = (F/R) (1 + O(rho^6)), since G = F (B.d_phi X at fixed (psi,
       theta_B) = B.d_phi X at fixed (R, Z): phi_B - phi = nu(psi, theta_B)), |B|^2 R^2 = F^2 + iota^2 |grad psi|^2,
       iota I = O(rho^6); F = 1 + O(rho^6) (F F_psi = O(q^2), see below);
  (iii) b = |B| = (F/R)(1 + O(rho^6));  binormal component of X = Z = c exactly (phi_B - phi moves points along
       e_phi only), normal component = 1 - R cos nu = a + O(rho^8).
So through shape degree 4 the map is kinematic: (u_d, v_d) through degree 4 needs psi through 5 and (ii) through
degree 3.  The residual gauge theta_B -> theta_B + t(psi) is fixed by up-down symmetry (u_d even, v_d odd in c).
Also I(psi) = (1/2 pi) circulation = (iota/2 pi) int_{disk} Delta* psi / F du dv (Stokes; da dc = (R/F) du dv).
Usage (repo root): swarm/sw run M309 swarm/M309/gs3.py
"""
import json
import time
import sympy as sp

t0 = time.time()
a, c = sp.symbols("a c")
i1, i2 = sp.symbols("i1 i2")
P = sp.symbols("P0:4")
f = sp.symbols("f0:4")
TOP = 7
A = {j: sp.symbols(f"A{j}_0:{j+1}") for j in (3, 4, 5)}
psi = (a*a + c*c)/2 + sum(sum(A[j][i]*a**(j - i)*c**i for i in range(j + 1)) for j in A)


def terms(e, x, y):
    return sp.Poly(sp.expand(e), x, y).terms()


def trunc(e, top=TOP, x=a, y=c):
    return sum((co*x**m*y**n for (m, n), co in terms(e, x, y) if m + n <= top), sp.Integer(0))


def hom(e, d, x=a, y=c):
    return sum((co*x**m*y**n for (m, n), co in terms(e, x, y) if m + n == d), sp.Integer(0))


R = 1 - a
invR = sum(a**n for n in range(TOP + 1))
dstar = trunc(sp.diff(psi, a, 2) + sp.diff(psi, c, 2) + invR*sp.diff(psi, a), TOP - 4)   # -(1/R) d_R = (1/R) d_a
grad2 = trunc(sp.diff(psi, a)**2 + sp.diff(psi, c)**2, TOP - 2)
iota = trunc(i1*psi + i2*psi**2)
iotap = trunc(i1 + 2*i2*psi)
q = 2*psi
gs = trunc(trunc(iota**2)*dstar + trunc(iota*iotap)*grad2 + trunc(R**2*trunc(sum(P[j]*q**j for j in range(4))))
           + trunc(sum(f[j]*q**j for j in range(4))))
sol = {}
eqs = sum((sp.Poly(hom(gs, d), a, c).coeffs() for d in range(4) if hom(gs, d) != 0), [])
s03 = sp.solve(eqs, [P[0], f[0], P[1], f[1]], dict=True)
assert len(s03) == 1
sol.update(s03[0])
print("GS degrees 0-3 (psi_2 round):", sol)
s4 = sp.solve(sp.Poly(sp.expand(hom(gs, 4).subs(sol)), a, c).coeffs(), [f[2]], dict=True)
assert len(s4) == 1
sol.update(s4[0])
print("GS degree 4:", s4[0])
for j in (3, 4, 5):
    e = sp.Poly(sp.expand(hom(gs, j + 2).subs(sol)), a, c).coeffs()
    s_ = sp.solve(e, list(A[j]), dict=True)
    assert len(s_) == 1 and set(s_[0]) == set(A[j])
    sol.update({k_: sp.factor(v_) for k_, v_ in s_[0].items()})
    print(f"psi_{j} =", sp.factor(sum(sol[A[j][i]]*a**(j - i)*c**i for i in range(j + 1))))
psi_s = sp.expand(psi.subs(sol))
print(f"GS solved ({time.time() - t0:.1f} s); f3 (F F_psi at q^3) still free")

# ---------------- Boozer disk map, degree by degree
U = {1: a, }
V = {1: c, }
kernel = {}
for j in (2, 3, 4):
    Uc = sp.symbols(f"U{j}_0:{j+1}")
    Vc = sp.symbols(f"V{j}_0:{j+1}")
    U[j] = sum(Uc[i]*a**(j - i)*c**i for i in range(j + 1))
    V[j] = sum(Vc[i]*a**(j - i)*c**i for i in range(j + 1))
    ud, vd = sum(U.values()), sum(V.values())
    e1 = sp.Poly(hom(sp.expand(ud*ud + vd*vd), j + 1) - 2*hom(psi_s, j + 1), a, c).coeffs()
    det = sp.expand(sp.diff(ud, a)*sp.diff(vd, c) - sp.diff(ud, c)*sp.diff(vd, a))
    e2 = sp.Poly(hom(det, j - 1) - a**(j - 1), a, c).coeffs()          # F/R = 1/(1 - a) + O(rho^6)
    unk = list(Uc) + list(Vc)
    full = sp.solve(e1 + e2, unk + ([f[3]] if j == 3 else []), dict=True)
    assert len(full) == 1, (j, full)
    free = [x for x in unk if x not in full[0]]
    print(f"degree {j}: {len(e1 + e2)} equations; solution unique up to {free}"
          + (f"; toroidal-flux compatibility: f3 = {sp.factor(full[0][f[3]])}" if j == 3 else ""))
    # up-down symmetric gauge: u_d even in c, v_d odd in c
    sym = {Uc[i]: 0 for i in range(1, j + 1, 2)}
    sym.update({Vc[i]: 0 for i in range(0, j + 1, 2)})
    s_ = sp.solve([sp.expand(e.subs(sym)) for e in e1 + e2], [x for x in unk if x not in sym]
                  + ([f[3]] if j == 3 else []), dict=True)
    assert len(s_) == 1 and all(x in s_[0] for x in unk if x not in sym), (j, s_)
    s_[0].update(sym)
    if j == 3:
        sol[f[3]] = s_[0].pop(f[3])
        psi_s = sp.expand(psi_s.subs(f[3], sol[f[3]]))
    U[j] = sp.expand(U[j].subs(s_[0]).subs(sol))
    V[j] = sp.expand(V[j].subs(s_[0]).subs(sol))
    for i in range(1, j):
        U[i], V[i] = sp.expand(U[i].subs(sol)), sp.expand(V[i].subs(sol))
ud, vd = sp.expand(sum(U.values())), sp.expand(sum(V.values()))
print(f"u_d = {sp.factor(U[2])} + ... ; v_d = c + {sp.factor(V[2])} + ...  ({time.time() - t0:.1f} s)")
# checks of (i), (ii) through the needed degrees
assert all(hom(sp.expand(ud*ud + vd*vd - 2*psi_s), d) == 0 for d in range(2, 6))
detf = sp.expand(sp.diff(ud, a)*sp.diff(vd, c) - sp.diff(ud, c)*sp.diff(vd, a))
assert all(sp.expand(hom(detf, d) - a**d) == 0 for d in range(4))

# ---------------- inverse map (a, c)(x, y) through degree 4, x = u_d, y = v_d
x, y = sp.symbols("x y")
ainv, cinv = x, y
for j in (2, 3, 4):
    # fixed-point step: a = x - (ud - a)(a, c), c = y - (vd - c)(a, c), truncated at degree j
    an = trunc(x - (ud - a).subs({a: ainv, c: cinv}, simultaneous=True), j, x, y)
    cn = trunc(y - (vd - c).subs({a: ainv, c: cinv}, simultaneous=True), j, x, y)
    ainv, cinv = sp.expand(an), sp.expand(cn)
for d in range(1, 5):
    assert hom(sp.expand(ud.subs({a: ainv, c: cinv}, simultaneous=True)), d, x, y) == (x if d == 1 else 0)
    assert hom(sp.expand(vd.subs({a: ainv, c: cinv}, simultaneous=True)), d, x, y) == (y if d == 1 else 0)
b = trunc(sum(ainv**n for n in range(5)), 4, x, y)        # 1/(1 - a)
co = lambda e, m, n: sp.Poly(e, x, y).coeff_monomial(x**m*y**n)
names = {2: "b20 b11 b02", 3: "c30 c21 c12 c03", 4: "e40 e31 e22 e13 e04"}
gsb = {}
for d, ns in names.items():
    for i, nm in enumerate(ns.split()):
        gsb[nm] = sp.factor(co(b, d - i, i))
assert co(b, 1, 0) == 1 and co(b, 0, 1) == 0
for m in (2, 3, 4):
    gsb[f"F{m}_0"] = sp.factor(co(cinv, m, 0))
assert co(cinv, 0, 1) == 1 and co(ainv, 1, 0) == 1 and co(ainv, 0, 1) == 0
print("b = 1 + u + ...: k = 1; X_1 = (u, v): sigma = 0")
for nm, val in gsb.items():
    print(f"   GS {nm} = {val}")

# ---------------- I(psi) = (iota/2 pi) int_disk Delta* psi du dv (F = 1 + O(rho^6))
dst = sp.expand(trunc(sp.diff(psi_s, a, 2) + sp.diff(psi_s, c, 2) + invR*sp.diff(psi_s, a), 2))
dst_xy = trunc(sp.expand(dst.subs({a: ainv, c: cinv}, simultaneous=True)), 2, x, y)
rho, th = sp.symbols("rho theta", positive=True)
integrand = sp.expand(dst_xy.subs({x: rho*sp.cos(th), y: rho*sp.sin(th)}))
r_ = sp.Symbol("r", positive=True)
inner = sp.integrate(sp.integrate(integrand.subs(rho, r_)*r_, (th, 0, 2*sp.pi)), (r_, 0, rho))
Q = sp.Symbol("Q")    # Q = rho^2 = q
Ipsi = sp.expand(((i1*Q/2 + i2*Q**2/4)*inner/(2*sp.pi)).subs(rho, sp.sqrt(Q)))
I4g, I6g = sp.factor(Ipsi.coeff(Q, 2)), sp.factor(Ipsi.coeff(Q, 3))
print("GS I(psi): I2 =", Ipsi.coeff(Q, 1), " I4 =", I4g, " I6 =", I6g)

# ---------------- compare with the strict fibre (solve.py): j2 = i1/2, j4 = i2/4, pp4 = P2, pp6 = P3
j2, j4, pp6, b20 = sp.symbols("j2 j4 pp6 b20")
idn = {i1: 2*j2, i2: 4*j4, P[2]: sp.Symbol("pp4"), P[3]: pp6}
C = sp.Symbol("C")
cval = sp.solve(sp.Eq(gsb["b20"], 1 - C), P[2], dict=True)
print("b20 = 1 - C with C = P2/(2 i1^2) - 1/16:", cval)
fib6 = json.load(open("scratch/M309_ref/fibre_P6.json"))
fib7 = json.load(open("scratch/M309_ref/fibre_P7.json"))["P7"][0]
loc = {nm: sp.Symbol(nm) for nm in "b20 j2 j4 pp6 pp4 F3_0 c30 c12 c21 c03 d04".split()}
tog = lambda e: sp.factor(sp.expand(sp.sympify(e).subs(idn)))
# eliminate P2 by b20: the strict formulas are in b20
P2_of_b20 = sp.solve(sp.Eq(gsb["b20"].subs(idn), b20), sp.Symbol("pp4"))[0]
toB = lambda e: sp.factor(sp.expand(sp.sympify(e).subs(idn).subs(sp.Symbol("pp4"), P2_of_b20)))
print("in terms of b20 (pp4 = %s):" % sp.factor(P2_of_b20))
checks = {}
gsB = {nm: toB(val) for nm, val in gsb.items()}
checks["b02 = 3 b20 - 2"] = sp.expand(gsB["b02"] - (3*b20 - 2)) == 0
checks["b11 = f2 = 0"] = gsB["b11"] == 0 and gsB["F2_0"] == 0
for nm in ("c30", "c12"):
    st = sp.sympify(fib6[nm], locals=loc)
    checks[f"{nm} (P6 strict) = GS"] = sp.expand(st - gsB[nm]) == 0
    print(f"   {nm}: strict {sp.factor(st)} ; GS {gsB[nm]}")
checks["c21 = c03 = f3 = 0 (GS, symmetric gauge)"] = gsB["c21"] == gsB["c03"] == gsB["F3_0"] == 0
checks["I4 = j2"] = sp.expand(toB(I4g) - j2) == 0
st_I6 = sp.sympify(fib6["I6"], locals=loc)
checks["I6 (P6 strict) = GS"] = sp.expand(st_I6 - toB(I6g)) == 0
print("   I6: strict", sp.factor(st_I6), "; GS", toB(I6g))
for nm in ("e40", "e22", "e04"):
    st = sp.sympify(fib7[nm], locals=loc)
    checks[f"{nm} (P7 strict) = GS"] = sp.expand(st - gsB[nm]) == 0
    print(f"   {nm}: strict {sp.factor(st)} ; GS {gsB[nm]}")
checks["e31 = e13 = f4 = 0 (GS) = P7 strict at f3 = 0"] = (gsB["e31"] == gsB["e13"] == gsB["F4_0"] == 0 and
                                                       all(sp.sympify(fib7[n], locals=loc).subs(loc["F3_0"], 0) == 0
                                                           for n in ("e31", "e13", "F4_0")))
for nm, ok in checks.items():
    print(f"   {nm}: {ok}")
print(f"({time.time() - t0:.1f} s)")
print("PASS gs3" if all(checks.values()) else "FAIL gs3")
