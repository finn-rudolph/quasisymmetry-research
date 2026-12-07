"""M162 brief writer, first test (exact, sympy; seconds). Readings of g = omega_F - 4 and k = 2 l_FG + omega_F omega_G.

1. Recursion (3) of swarm/M145/hierarchy.md (profile relation (D)), re-implemented: the pure-G Taylor coefficients of h
   at the axis.  Expect h_GG = omega_F = 4 + g, h_GGG = k.
2. The class h = 2G^2/F.  Check: with (D), h = 2G^2/F  <=>  (F d_F + 2G d_G) L = 4 (given h(F,0) = 0), i.e.
   w = F^4 psi(G/F^2) with psi arbitrary; its constants have omega_F = 4, k = 0, h_F = h_FF = ... = 0, and
   h(1,G) = 2G^2 exactly.  Defect of a general L from the class at the axis: E = (F d_F + 2G d_G) L - 4 has
   E(1,0) = g, d_G E(1,0) = (k - g omega_G)/2.  NOT a scaling class: the symmetries B~(x) = mu B(lam x) act with
   weights F 2m, G 3m+l, H 4m+2l, W 6m+3l (mu = e^m, lam = e^l); the invariant profiles h = c G^2/F, w = w0 F^(2c)
   exist for l = (4c-6)m/3, so every omega_F = 2c is the value of some scaling-invariant profile (3 for B -> mu B,
   9/2 for the potential-preserving B -> mu B(mu x)); 4 is not distinguished by scaling.
3. Field-line readings (valid for every profile): with d/ds = B.grad, (1/F)'' = (2G^2 - F h)/F^3; in Boozer time
   tau (d/dtau = F^-1 d/ds, tau = G0 phi_Boozer in vacuum) beta = log|B| = (log F)/2 has
   beta_tau = G/(2F^2), beta_tautau = (F h - 2G^2)/(2F^4).  On the axis level F = 1:
   beta_tautau = g beta_tau^2 + (2k/3) beta_tau^3 + O(beta_tau^4).
4. Boozer check (independent of M151's script): |B| = 1 + eb X + B20 r^2 + B2c (X^2 - Y^2) + 2 B2s X Y in vacuum
   Boozer coordinates (X + iY = r e^{i vartheta}, psi = r^2/2, B0 = 1, I = 0), d/ds = lam F d_vartheta (to this order),
   W = F {F, G}_{X,Y}.  Fit h through second order and w through first order: expect h_F = -lam^2,
   h_GG = omega_F = 3 + (B20 + 3 B2c)/eb^2, so g = (beta20 + 3 beta2c)/eb^2 for log|B| = eb X + r^2 (beta20 +
   beta2c cos 2 vt + beta2s sin 2 vt) + O(r^3).
5. C3's Q-free part from the row file swarm/X64/lane/polys/C3.txt (= K Kb [Z Zb] R_2, M145 (13)), and the split
   R_2 = H_2 - h(F,G)_2 at Q = 0 (h(F,G)_2 by hand: F_1 = K Zb + Kb Z, G_1 = g Zb + gb Z, F_2 = 3 P^2 at Q = 0).
Usage: swarm/sw run M162 swarm/M162/brief/meaning.py
"""
import re
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
F, G, y = sp.symbols("F G y")
hF, hFF, hFFF, hFFFF, omF, omG, lFF, lFG, lGG, mFFF, mFFG, mFGG, mGGG = sp.symbols(
    "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG")
g_, k_ = sp.symbols("g k")
ok_all = True


def check(cond, msg):
    global ok_all
    ok_all &= bool(cond)
    print(("OK   " if cond else "FAIL ") + msg, flush=True)


# ---------- 1. recursion (3)
print("== 1. pure-G coefficients of h from (D), recursion (3)")
L = {(1, 0): omF, (0, 1): omG, (2, 0): lFF, (1, 1): lFG, (0, 2): lGG, (3, 0): mFFF, (2, 1): mFFG, (1, 2): mFGG,
     (0, 3): mGGG}
H = {(0, 0): 0, (1, 0): hF, (2, 0): hFF, (3, 0): hFFF, (4, 0): hFFFF}
for d in range(1, 5):
    for b in range(d):
        a = d - 1 - b
        val = b * L.get((a + 1, b - 1), 0) if b >= 1 else 0
        for a1 in range(a + 1):
            for b1 in range(b + 1):
                val += sp.binomial(a, a1) * sp.binomial(b, b1) * H[(a1, b1)] * L.get((a - a1, b - b1 + 1), 0)
        H[(a, b + 1)] = sp.expand(val)
for b in range(1, 5):
    print(f"   h_(0,{b}) =", H[(0, b)])
check(H[(0, 1)] == 0 and H[(0, 2)] == omF and sp.expand(H[(0, 3)] - (2 * lFG + omF * omG)) == 0,
      "h_G = 0, h_GG = omega_F (= 4 + g), h_GGG = 2 l_FG + omega_F omega_G = k  (X89's g, k)")

# ---------- 2. the class h = 2G^2/F
print("== 2. the class h = 2G^2/F (log|B| affine in Boozer time on every line; see 3)")
psi = sp.Function("psi")
w = F ** 4 * psi(G / F ** 2)
Lw = sp.log(w)
h = 2 * G ** 2 / F
D = sp.simplify(sp.diff(h, G) - (G * sp.diff(Lw, F) + h * sp.diff(Lw, G)))
check(D == 0, "(D): h_G = G L_F + h L_G holds for h = 2G^2/F, w = F^4 psi(G/F^2), every psi")
check(sp.simplify(F * sp.diff(Lw, F) + 2 * G * sp.diff(Lw, G) - 4) == 0, "(F d_F + 2G d_G) L = 4 on the class")
# conversely, (D) with h = 2G^2/F reads G (4 - F L_F - 2G L_G)/F = 0; and for fixed L, (D) is linear first order in G
# for h, so h(F,0) = 0 and (F d_F + 2G d_G) L = 4 give h = 2G^2/F.
p1, p2, p3 = sp.symbols("psi1 psi2 psi3")
Lser = sp.series(sp.log(F ** 4) + sp.log(1 + p1 * y + p2 * y ** 2 / 2 + p3 * y ** 3 / 6), y, 0, 4).removeO()
Lser = sp.expand(Lser.subs(y, G / F ** 2))
cst = {}
for (a, b), nm in {(1, 0): "omF", (0, 1): "omG", (2, 0): "lFF", (1, 1): "lFG", (0, 2): "lGG", (3, 0): "mFFF"}.items():
    cst[nm] = sp.simplify(sp.diff(Lser, F, a, G, b).subs({G: 0}).subs({F: 1}))
print("   constants of the class:", cst)
check(cst["omF"] == 4 and sp.simplify(2 * cst["lFG"] + cst["omF"] * cst["omG"]) == 0,
      "the class has omega_F = 4 (g = 0) and k = 2 l_FG + omega_F omega_G = 0, h_F = h_FF = ... = 0")
Lgen = omF * (F - 1) + omG * G + lFF * (F - 1) ** 2 / 2 + lFG * (F - 1) * G + lGG * G ** 2 / 2
E = F * sp.diff(Lgen, F) + 2 * G * sp.diff(Lgen, G) - 4
E0 = sp.expand(E.subs({F: 1, G: 0}))
E1 = sp.expand(sp.diff(E, G).subs({F: 1, G: 0}))
check(sp.expand(E0 - (omF - 4)) == 0 and sp.expand(2 * E1 - (2 * lFG + omF * omG - (omF - 4) * omG)) == 0,
      f"defect E = (F d_F + 2G d_G) L - 4: E(1,0) = {E0} = g, d_G E(1,0) = {E1} = (k - g omega_G)/2")
# the true scalings
m_, l_, c_ = sp.symbols("m l c", real=True)
mu = sp.symbols("mu", positive=True)
Fm, Gm = mu ** (2 * m_) * F, mu ** (3 * m_ + l_) * G
hc, wc_ = c_ * G ** 2 / F, F ** (2 * c_)
okh = sp.simplify(sp.powsimp(sp.expand_power_base(hc.subs({F: Fm, G: Gm}, simultaneous=True) / hc, force=True), force=True) - mu ** (4 * m_ + 2 * l_)) == 0
lsol = sp.solve(sp.Eq(2 * c_ * 2 * m_, 6 * m_ + 3 * l_), l_)
print("   h invariant:", okh, "; l =", lsol)
check(okh and len(lsol) == 1 and sp.simplify(lsol[0] - (4 * c_ - 6) * m_ / 3) == 0,
      "scalings B~ = mu^m B(lam^l x): h = cG^2/F always invariant, w = F^(2c) invariant iff l = (4c-6)m/3; "
      "every omega_F = 2c occurs (c = 3/2: l = 0; c = 9/4: l = m; c = 2: l = 2m/3) -- 4 is not a scaling value")

# ---------- 3. field-line readings
print("== 3. field-line readings (any profile)")
hh = sp.Function("hh")(F, G)
# along a field line: F' = G, G' = hh(F, G)
Fs = sp.Function("Fs")
s = sp.symbols("s")
Ffun = Fs(s)
subs_ = {sp.Derivative(Ffun, (s, 2)): hh.subs({F: Ffun, G: sp.Derivative(Ffun, s)})}
J2 = sp.diff(1 / Ffun, s, 2).subs(subs_)
J2 = J2.subs({sp.Derivative(Ffun, s): G}).subs({Ffun: F})
check(sp.simplify(J2 - (2 * G ** 2 - F * hh) / F ** 3) == 0, "(1/F)'' = (2G^2 - F h)/F^3")
beta_tau = (1 / Ffun) * sp.diff(sp.log(Ffun) / 2, s)
beta_tt = sp.simplify(((1 / Ffun) * sp.diff(beta_tau, s)).subs(subs_))
beta_tt = sp.simplify(beta_tt.subs({sp.Derivative(Ffun, s): G}).subs({Ffun: F}))
beta_t = sp.simplify(beta_tau.subs({sp.Derivative(Ffun, s): G}).subs({Ffun: F}))
check(sp.simplify(beta_tt - (F * hh - 2 * G ** 2) / (2 * F ** 4)) == 0 and sp.simplify(beta_t - G / (2 * F ** 2)) == 0,
      "Boozer time: beta_tau = G/(2F^2), beta_tautau = (F h - 2G^2)/(2F^4)")
bt = sp.symbols("bt")
h1G = (4 + g_) / 2 * G ** 2 + k_ / 6 * G ** 3
expr = sp.expand(((h1G - 2 * G ** 2) / 2).subs(G, 2 * bt))
check(sp.expand(expr - (g_ * bt ** 2 + sp.Rational(2, 3) * k_ * bt ** 3)) == 0,
      "on F = 1: beta_tautau = g beta_tau^2 + (2k/3) beta_tau^3 + O(beta_tau^4)")

# ---------- 4. Boozer check
print("== 4. Boozer form (vacuum, I = 0, B0 = 1)")
X, Y, eb, lam, B20, B2c, B2s, eps = sp.symbols("X Y eb lam B20 B2c B2s eps")
r2 = X ** 2 + Y ** 2
Bmod = 1 + eps * eb * X + eps ** 2 * (B20 * r2 + B2c * (X ** 2 - Y ** 2) + 2 * B2s * X * Y)
Fb = sp.expand(sp.series(Bmod ** 2, eps, 0, 3).removeO())
dth = lambda f: sp.expand(-Y * sp.diff(f, X) + X * sp.diff(f, Y))  # d/d vartheta
trunc = lambda f, n: sp.expand(sp.series(sp.expand(f), eps, 0, n + 1).removeO())
Gb = trunc(lam * Fb * dth(Fb), 2)
Hb = trunc(lam * Fb * dth(Gb), 2)
# the two X, Y derivatives lower the r-order by 2: W at r-order n sits at eps^(n+2)
Wb = trunc(Fb * (sp.diff(Fb, X) * sp.diff(Gb, Y) - sp.diff(Fb, Y) * sp.diff(Gb, X)), 3)
fb = Fb - 1
cs = sp.symbols("c_F c_FF c_FG c_GG")
hfit = cs[0] * fb + cs[1] * fb ** 2 / 2 + cs[2] * fb * Gb + cs[3] * Gb ** 2 / 2
eqs = sp.Poly(trunc(Hb - hfit, 2), X, Y, eps).coeffs()
sol = sp.solve(eqs, cs, dict=True)
check(len(sol) == 1, "h's quadratic part is determined by the fit")
sol = sol[0]
print("   h_F, h_FF, h_FG, h_GG =", [sp.factor(sol[c]) for c in cs])
w0, a1, a2, wF, wG = sp.symbols("w0 a1 a2 wF wG")
weqs = sp.Poly(trunc(Wb - eps ** 2 * (w0 + a1 * fb + a2 * Gb), 3), X, Y, eps).coeffs()
ws = sp.solve(weqs, (w0, a1, a2), dict=True)[0]
wsol = {w0: ws[w0], wF: sp.simplify(ws[a1] / ws[w0]), wG: sp.simplify(ws[a2] / ws[w0])}
print("   w0, omega_F, omega_G =", [sp.factor(wsol[c]) for c in (w0, wF, wG)])
check(sp.simplify(sol[cs[0]] + lam ** 2) == 0, "h_F = -lam^2")
check(sp.simplify(sol[cs[3]] - wsol[wF]) == 0, "h_GG = omega_F (independently from H and from W)")
check(sp.simplify(wsol[wF] - (3 + (B20 + 3 * B2c) / eb ** 2)) == 0, "omega_F = 3 + (B20 + 3 B2c)/eb^2 (M151 Result A)")
check(sp.simplify(sol[cs[2]] - sol[cs[0]] * wsol[wG]) == 0, "h_FG = h_F omega_G")
# log|B|: beta20 = B20 - eb^2/4, beta2c = B2c - eb^2/4
beta = trunc(sp.log(Bmod), 2)
b20 = sp.simplify(sp.Poly(beta, X, Y, eps).coeff_monomial(X ** 2 * eps ** 2) / 2 +
                  sp.Poly(beta, X, Y, eps).coeff_monomial(Y ** 2 * eps ** 2) / 2)
b2c = sp.simplify(sp.Poly(beta, X, Y, eps).coeff_monomial(X ** 2 * eps ** 2) / 2 -
                  sp.Poly(beta, X, Y, eps).coeff_monomial(Y ** 2 * eps ** 2) / 2)
check(sp.simplify(wsol[wF] - 4 - (b20 + 3 * b2c) / eb ** 2) == 0,
      f"g = (beta20 + 3 beta2c)/eb^2 with beta20 = {b20}, beta2c = {b2c} (log|B|)")


# ---------- 4b. k in Boozer terms (third order of |B|, shear of iota)
print("== 4b. k = h_GGG from third-order Boozer data (|B| through r^3, Omega = lam + lam1 psi)")
B31c, B31s, B33c, B33s, lam1 = sp.symbols("B31c B31s B33c B33s lam1")
r3 = sp.expand(X * (X ** 2 + Y ** 2)), sp.expand(Y * (X ** 2 + Y ** 2)), sp.expand(X ** 3 - 3 * X * Y ** 2), \
    sp.expand(3 * X ** 2 * Y - Y ** 3)
Bmod3 = Bmod + eps ** 3 * (B31c * r3[0] + B31s * r3[1] + B33c * r3[2] + B33s * r3[3])
F3 = trunc(Bmod3 ** 2, 3)
Om = lam + eps ** 2 * lam1 * r2 / 2
G3 = trunc(Om * F3 * dth(F3), 3)
H3 = trunc(Om * F3 * dth(G3), 3)
f3 = F3 - 1
c3s = sp.symbols("d_F d_FF d_FG d_GG d_FFF d_FFG d_FGG d_GGG")
hfit3 = (c3s[0] * f3 + c3s[1] * f3 ** 2 / 2 + c3s[2] * f3 * G3 + c3s[3] * G3 ** 2 / 2 + c3s[4] * f3 ** 3 / 6
         + c3s[5] * f3 ** 2 * G3 / 2 + c3s[6] * f3 * G3 ** 2 / 2 + c3s[7] * G3 ** 3 / 6)
sol3 = sp.solve(sp.Poly(trunc(H3 - hfit3, 3), X, Y, eps).coeffs(), c3s, dict=True)
check(len(sol3) == 1, "h's cubic part is determined by the fit")
sol3 = sol3[0]
kB = sp.factor(sol3[c3s[7]])
print("   k = h_GGG =", kB)
W3 = trunc(F3 * (sp.diff(F3, X) * sp.diff(G3, Y) - sp.diff(F3, Y) * sp.diff(G3, X)), 4)
wc = sp.symbols("e0 e1 e2 e3 e4 e5")
wfit = wc[0] + wc[1] * f3 + wc[2] * G3 + wc[3] * f3 ** 2 / 2 + wc[4] * f3 * G3 + wc[5] * G3 ** 2 / 2
wsol3 = sp.solve(sp.Poly(trunc(W3 - eps ** 2 * wfit, 4), X, Y, eps).coeffs(), wc, dict=True)
check(len(wsol3) == 1, "w's quadratic part is determined by the fit")
wsol3 = wsol3[0]
Lw3 = {"omF": wsol3[wc[1]] / wsol3[wc[0]], "omG": wsol3[wc[2]] / wsol3[wc[0]],
       "lFG": wsol3[wc[4]] / wsol3[wc[0]] - wsol3[wc[1]] * wsol3[wc[2]] / wsol3[wc[0]] ** 2}
kW = sp.simplify(2 * Lw3["lFG"] + Lw3["omF"] * Lw3["omG"])
check(sp.simplify(kW - sol3[c3s[7]]) == 0, "k from W (2 l_FG + omega_F omega_G) equals h_GGG from H")
print("   k depends on lam1 (iota shear):", kB.has(lam1), "; on B33c, B33s:", kB.has(B33c), kB.has(B33s))

# ---------- 5. C3's Q-free part
print("== 5. C3 (swarm/X64/lane/polys/C3.txt) at Q = 0")
txt = (ROOT / "swarm/X64/lane/polys/C3.txt").read_text().replace("\n", "")
K, Kb, g, gb = sp.symbols("K0 Kb0 g0 gb0")
loc = {n: sp.Symbol(n) for n in re.findall(r"[A-Za-z]\w*", txt)}
C3 = sp.sympify(txt.replace("^", "**"), locals=loc)
Qs = [s_ for n, s_ in loc.items() if re.fullmatch(r"Qb?\d", n)]
C3q0 = sp.expand(C3.subs({q_: 0 for q_ in Qs}))
omF_, omG_, hF_, hFF_ = (loc[n] for n in ("omF", "omG", "hF", "hFF"))
print("   C3|_{Q=0} / (K Kb) =", sp.factor(sp.expand(C3q0 / (K * Kb))))
expect = K * Kb * ((4 - omF_) * g * gb - hF_ * omG_ * (Kb * g + K * gb) + (5 * hF_ - hFF_) * K * Kb)
check(sp.expand(C3q0 - expect) == 0, "C3|_{Q=0} = K Kb [ (4 - omega_F) |g|^2 - h_F omega_G (Kb g + K gb) "
      "+ (5 h_F - h_FF) |K|^2 ]")
# h(F,G)_2 [Z Zb] at Q = 0: h_F F_2 + h_FF F_1^2/2 + h_F omG F_1 G_1 + omF G_1^2/2, F_2 = 3 P^2, P = F_1/2
Z, Zb = sp.symbols("Z Zb")
F1 = K * Zb + Kb * Z
G1 = g * Zb + gb * Z
hfg2 = sp.expand(hF_ * 3 * (F1 / 2) ** 2 + hFF_ * F1 ** 2 / 2 + hF_ * omG_ * F1 * G1 + omF_ * G1 ** 2 / 2)
hfg2_zzb = sp.Poly(hfg2, Z, Zb).coeff_monomial(Z * Zb)
H2_zzb = sp.expand(C3q0 / (K * Kb) + hfg2_zzb)
print("   => H_2[Z Zb] at Q = 0 (geometric, given level 2):", H2_zzb)
model = sp.Poly(sp.expand(2 * G1 ** 2), Z, Zb).coeff_monomial(Z * Zb)
check(sp.expand(H2_zzb - model - sp.Rational(13, 2) * hF_ * K * Kb) == 0,
      "H_2[Z Zb] at Q = 0 is 4|g|^2 + (13/2) h_F |K|^2; its |g|^2 part is that of the model h = 2G^2/F "
      "(= [Z Zb] of 2 G_1^2)")
print("ALL OK" if ok_all else "SOME CHECKS FAILED")
raise SystemExit(0 if ok_all else 3)
