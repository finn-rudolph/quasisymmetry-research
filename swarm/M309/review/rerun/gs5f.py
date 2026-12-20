"""M309. Fast version of gs5.py / gs5q.py: Grad-Shafranov solved DEGREE BY DEGREE (psi_j is substituted before the
next degree is built), then the Boozer disk map through degree 5 (same exact statements as gs3.py), symmetric gauge.
Profiles: i1 = 1 (exact scaling symmetry of GS, see gs5.py), i2, i3, P2, P3, P4 either symbols ('sym') or rationals.
Compares b_2..b_5, f_2..f_5 with the strict fibres (solve.txt, scratch/M309_ref/fibre_P8.json) at j2 = 1/2, j4 = i2/4,
pp6 = P3, b20 = GS b20 (P2 eliminated).
Usage (repo root): swarm/sw run M309 swarm/M309/gs5f.py sym            (symbolic profiles)
                   swarm/sw run M309 swarm/M309/gs5f.py i2 i3 P2 P3 P4 (rational sample)
"""
import json
import sys
import time
import sympy as sp

t0 = time.time()
SYM = sys.argv[1:2] == ["sym"]
if SYM:
    i2, i3, P2, P3, P4 = sp.symbols("i2 i3 P2 P3 P4")
else:
    i2, i3, P2, P3, P4 = [sp.Rational(x) for x in sys.argv[1:6]]
a, c = sp.symbols("a c")
f2, f3, f4 = sp.symbols("f2 f3 f4")
TOP = 8


def hom(e, d, x=a, y=c):
    if e == 0:
        return sp.Integer(0)
    return sum((co*x**m*y**n for (m, n), co in sp.Poly(sp.expand(e), x, y).terms() if m + n == d), sp.Integer(0))


def trunc(e, top, x=a, y=c):
    if e == 0:
        return sp.Integer(0)
    return sum((co*x**m*y**n for (m, n), co in sp.Poly(sp.expand(e), x, y).terms() if m + n <= top), sp.Integer(0))


def gs_hom(psi, d):
    """degree-d part of iota^2 Delta* psi + iota iota' |grad psi|^2 + R^2 p_psi + F F_psi (pp = pp2 = 0, FF' from
    q^2: the lower profile coefficients are forced to vanish at degrees 0-3, gs3.txt)."""
    q = 2*psi
    iota = psi + i2*psi**2 + i3*psi**3
    iotap = 1 + 2*i2*psi + 3*i3*psi**2
    invR = sum(a**n for n in range(d + 1))
    dstar = sp.diff(psi, a, 2) + sp.diff(psi, c, 2) + invR*sp.diff(psi, a)
    grad2 = sp.diff(psi, a)**2 + sp.diff(psi, c)**2
    ppsi = P2*q**2 + P3*q**3 + P4*q**4
    ffp = f2*q**2 + f3*q**3 + f4*q**4
    tr = lambda e: trunc(e, d)
    io2 = tr(tr(iota)**2)
    e = tr(io2*tr(dstar)) + tr(tr(iota*iotap)*tr(grad2)) + tr((1 - a)**2*tr(ppsi)) + tr(ffp)
    return hom(e, d)


psi = (a*a + c*c)/2
sol = {}
e4 = sp.Poly(sp.expand(gs_hom(psi, 4)), a, c).coeffs()
sol[f2] = sp.solve(e4, f2, dict=True)[0][f2]
print("degree 4: f2 =", sol[f2])
for j in (3, 4, 5, 6):
    Aj = sp.symbols(f"A{j}_0:{j+1}")
    trial = psi + sum(Aj[i]*a**(j - i)*c**i for i in range(j + 1))
    e = sp.Poly(sp.expand(gs_hom(trial, j + 2).subs(sol)), a, c).coeffs()
    s_ = sp.solve(e, list(Aj), dict=True)
    assert len(s_) == 1 and set(s_[0]) == set(Aj), j
    psi = sp.expand(trial.subs(s_[0]))
    print(f"psi_{j} solved ({time.time() - t0:.1f} s)", flush=True)
# psi still contains f3, f4 (fixed below by the toroidal-flux compatibility of the Boozer map)
U, V = {1: a}, {1: c}
for j in (2, 3, 4, 5):
    Uc, Vc = sp.symbols(f"U{j}_0:{j+1}"), sp.symbols(f"V{j}_0:{j+1}")
    U[j] = sum(Uc[i]*a**(j - i)*c**i for i in range(0, j + 1, 2))          # u_d even in c
    V[j] = sum(Vc[i]*a**(j - i)*c**i for i in range(1, j + 1, 2))          # v_d odd in c
    ud, vd = sum(U.values()), sum(V.values())
    e1 = sp.Poly(hom(sp.expand(ud*ud + vd*vd), j + 1) - 2*hom(psi, j + 1), a, c).coeffs()
    det = sp.expand(sp.diff(ud, a)*sp.diff(vd, c) - sp.diff(ud, c)*sp.diff(vd, a))
    e2 = sp.Poly(hom(det, j - 1) - a**(j - 1), a, c).coeffs()
    unk = [Uc[i] for i in range(0, j + 1, 2)] + [Vc[i] for i in range(1, j + 1, 2)]
    extra = {3: [f3], 5: [f4]}.get(j, [])
    s_ = sp.solve(e1 + e2, unk + extra, dict=True)
    assert len(s_) == 1 and all(x in s_[0] for x in unk + extra), (j, s_)
    for x in extra:
        sol[x] = sp.expand(s_[0].pop(x))
        print(f"map degree {j}: toroidal-flux compatibility fixes {x} = {sp.factor(sol[x])}")
        psi = sp.expand(psi.subs(x, sol[x]))
    U[j], V[j] = sp.expand(U[j].subs(s_[0])), sp.expand(V[j].subs(s_[0]))
    for i in range(2, j):
        U[i], V[i] = sp.expand(U[i].subs(sol)), sp.expand(V[i].subs(sol))
    print(f"map degree {j} ({time.time() - t0:.1f} s)", flush=True)
ud, vd = sp.expand(sum(U.values())), sp.expand(sum(V.values()))
assert all(hom(sp.expand(ud*ud + vd*vd - 2*psi), d) == 0 for d in range(2, 7))
detf = sp.expand(sp.diff(ud, a)*sp.diff(vd, c) - sp.diff(ud, c)*sp.diff(vd, a))
assert all(sp.expand(hom(detf, d) - a**d) == 0 for d in range(5))
x, y = sp.symbols("x y")
ainv, cinv = x, y
for j in (2, 3, 4, 5):
    an = trunc(x - (ud - a).subs({a: ainv, c: cinv}, simultaneous=True), j, x, y)
    cn = trunc(y - (vd - c).subs({a: ainv, c: cinv}, simultaneous=True), j, x, y)
    ainv, cinv = sp.expand(an), sp.expand(cn)
for d_ in range(2, 6):
    assert hom(sp.expand(ud.subs({a: ainv, c: cinv}, simultaneous=True)), d_, x, y) == 0
    assert hom(sp.expand(vd.subs({a: ainv, c: cinv}, simultaneous=True)), d_, x, y) == 0
b = trunc(sum(ainv**n for n in range(6)), 5, x, y)
co = lambda e, m, n: sp.Poly(e, x, y).coeff_monomial(x**m*y**n)
names = {2: "b20 b11 b02", 3: "c30 c21 c12 c03", 4: "e40 e31 e22 e13 e04", 5: "g50 g41 g32 g23 g14 g05"}
gsb = {nm: sp.expand(co(b, d_ - i, i)) for d_, ns in names.items() for i, nm in enumerate(ns.split())}
gsb.update({f"F{m}_0": sp.expand(co(cinv, m, 0)) for m in (2, 3, 4, 5)})
print(f"GS disk data computed ({time.time() - t0:.1f} s)")
# ---- compare
b20 = sp.Symbol("b20")
if SYM:
    P2_of = sp.solve(sp.Eq(gsb["b20"], b20), P2)[0]
    gsb = {nm: sp.factor(sp.expand(v_.subs(P2, P2_of))) for nm, v_ in gsb.items()}
    b20v = b20
else:
    b20v = gsb["b20"]
loc = {nm: sp.Symbol(nm) for nm in "b20 j2 j4 pp6 F5_0".split()}
num = {loc["b20"]: b20v, loc["j2"]: sp.Rational(1, 2), loc["j4"]: i2/4, loc["pp6"]: P3, loc["F5_0"]: 0}
P8 = json.load(open("scratch/M309_ref/fibre_P8.json"))
st = {k_: sp.sympify(v_, locals=loc).subs(num) for k_, v_ in P8["P8"][0].items()}
st.update({k_: sp.sympify(v_, locals=loc).subs(num) for k_, v_ in P8["P7"].items()})
st.update({"b20": b20v, "b02": 3*b20v - 2, "b11": 0, "F2_0": 0, "c21": 0, "c03": 0, "F3_0": 0, "F5_0": 0,
           "c30": b20v**2 - sp.Rational(17, 24)*b20v + sp.Rational(59, 96),
           "c12": -3*b20v**2 + sp.Rational(47, 8)*b20v - sp.Rational(61, 32)})
print("profiles:", "symbolic (i1 = 1)" if SYM else f"i1=1, i2={i2}, i3={i3}, P2={P2}, P3={P3}, P4={P4}; b20 = {b20v}")
ok = True
for nm in [n for ns in names.values() for n in ns.split()] + ["F2_0", "F3_0", "F4_0", "F5_0"]:
    z = sp.simplify(sp.expand(st[nm] - gsb[nm])) == 0
    ok &= z
    print(f"   {nm}: {'=' if z else 'DIFFER'}   GS {gsb[nm]}" + ("" if z else f"   strict {st[nm]}"))
print("GS b_5 reads:", sorted({str(s_) for nm in ("g50", "g32", "g14") for s_ in sp.sympify(gsb[nm]).free_symbols}))
print(f"({time.time() - t0:.1f} s)")
print("PASS gs5f" if ok else "FAIL gs5f")
