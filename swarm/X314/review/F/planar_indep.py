"""Referee F: independent checks for planar.md, planar-jet.md, planar-rank.md, planar-pencil.md (Theorem D)."""
import sys
import sympy as sp

I = sp.I
fails = []


def ok(cond, label):
    print(("ok   " if cond else "FAIL ") + label, flush=True)
    if not cond:
        fails.append(label)


def is0(e):
    return sp.simplify(sp.together(sp.expand(e))) == 0


th = sp.symbols("th", real=True)
r = sp.Function("r")(th)
e = sp.Matrix([sp.cos(th), sp.sin(th)])
T = sp.Matrix([-sp.sin(th), sp.cos(th)])
qv = r*e
dq = qv.diff(th)
J = lambda u: sp.Matrix([-u[1], u[0]])
det2 = lambda u, v: u[0]*v[1] - u[1]*v[0]
rp = r.diff(th)
V = (e - (rp/r)*T)/r
Rr = r**2 + rp**2
mu = (r**2 + 2*rp**2 - r*r.diff(th, 2))/r**3

# --- pivot notation: V.q = 1, V.dq = 0, V' = mu T, p^2 = r^4/R, Z = r/r'
ok(is0(V.dot(qv) - 1) and is0(V.dot(dq)), "V.q = 1 and V.q' = 0")
ok(all(is0(c) for c in (V.diff(th) - mu*T)), "V' = mu T")
nu = (r*e - rp*T)/sp.sqrt(Rr)
ok(is0(qv.dot(nu)**2 - r**4/Rr), "support p_*^2 = r^4/R")
ok(all(is0(c) for c in (V - nu/(qv.dot(nu)))), "V = nu/p")
vst = qv.dot(J(nu))
ok(is0(qv.dot(nu)/vst - r/rp), "Z = p/v_* = r/r'")

# --- planar-pencil: phi = K/H derivative formula (affine H, K) and (7)
h0, h1, h2, k0, k1, k2 = sp.symbols("h0 h1 h2 k0 k1 k2")
Hf = h0 + h1*qv[0] + h2*qv[1]
Kf = k0 + k1*qv[0] + k2*qv[1]
br = J(sp.Matrix([h0*k1 - k0*h1, h0*k2 - k0*h2]))  # [H,K] = J(H0 K_lin - K0 H_lin)
lhs = (Kf/Hf).diff(th)
rhs = r**2/Hf**2*(det2(sp.Matrix([h1, h2]), sp.Matrix([k1, k2])) - br.dot(V))
ok(is0(lhs - rhs), "pencil: (K/H)' = r^2/H^2 (det(grad H, grad K) - [H,K].V)")
x1s, c1s = sp.symbols("x1s c1s")
phi = c1s*qv[1]/(qv[0] - x1s)
ok(is0(phi.diff(th) - c1s*r**2*(1 - x1s*V[0])/(qv[0] - x1s)**2), "pencil (7) with k_i = 0")
k1s = sp.symbols("k1s")
phi = c1s*qv[1]/(qv[0] - x1s + k1s*qv[1])
ok(is0(phi.diff(th) - c1s*r**2*(1 - x1s*V[0])/(qv[0] - x1s + k1s*qv[1])**2), "pencil (7) general k_i")

# --- pencil (8): Y = y^2 as function of x: dY/dx / Y = 2U/(xU - 1), U = V_x
Y = qv[1]**2
dYdx = Y.diff(th)/qv[0].diff(th)
ok(is0(dYdx/Y - 2*V[0]/(qv[0]*V[0] - 1)), "pencil (8): Y'/Y = 2U/(xU-1)")

# --- planar-rank Section 3: 1+Z^2 and (b.V) dtheta in z = x+iy, w = x-iy
zc, wc = sp.symbols("zc wc")
dz_, dw_ = sp.symbols("dz_ dw_")
dlz, dlw = dz_/zc, dw_/wc
dtheta = (dlz - dlw)/(2*I)
dlogr = (dlz + dlw)/2
Zc = dtheta/dlogr
ok(is0(1 + Zc**2 - 4*dlz*dlw/(dlz + dlw)**2), "rank Section 3: 1+Z^2 = 4 dlogz dlogw/(dlogz+dlogw)^2")
bx, by = sp.symbols("bx by")
xx, yy = (zc + wc)/2, (zc - wc)/(2*I)
dx, dy = (dz_ + dw_)/2, (dz_ - dw_)/(2*I)
Vdth = sp.Matrix([dy, -dx])/(zc*wc)  # V dtheta = -J dq / r^2
ok(is0(Vdth[0]*xx + Vdth[1]*yy - dtheta), "V.q dtheta = dtheta (consistency)")
Bz, Bw = bx + I*by, bx - I*by
ok(is0(bx*Vdth[0] + by*Vdth[1] - (-Bz*dw_/(wc*zc) + Bw*dz_/(zc*wc))/(2*I)), "rank Section 3: (b.V) dtheta formula")

# --- planar Section 3: dependent support, local orders at s = 0 (s = z^2)
pp, al, bs, sg = sp.symbols("pp al bs sg", positive=True)
zl = sp.symbols("zl")
s_ = zl**2
xexpr = (2*s_**2*(s_ - al) + bs**2)/(bs*(3*s_ - al))
y2 = 4*s_**3*(bs**2 - s_*(s_ - al)**2)/(bs**2*(3*s_ - al)**2)
yexpr = zl**3*sp.sqrt(sp.cancel(y2/zl**6))
Zexpr = -2*s_**2/(bs*yexpr)
ser = lambda f, nn=6: sp.series(f, zl, 0, nn).removeO()
ok(is0(ser(xexpr, 2) + bs/al), "planar Section 3: x = -b/alpha + O(z^2)")
yser = sp.expand(ser(yexpr, 5))
ok(yser.coeff(zl, 3) != 0 and all(yser.coeff(zl, j) == 0 for j in range(3)), "planar Section 3: y has order 3")
Zser = sp.expand(ser(Zexpr, 4))
ok(Zser.coeff(zl, 0) == 0 and sp.simplify(Zser.coeff(zl, 1)) != 0, f"planar Section 3: Z has order 1, leading {sp.simplify(Zser.coeff(zl,1))}")
dthz = (xexpr*yexpr.diff(zl) - yexpr*xexpr.diff(zl))/(xexpr**2 + yexpr**2)
dser = sp.expand(ser(dthz, 3))
ok(dser.coeff(zl, 0) == 0 and dser.coeff(zl, 1) == 0, "planar Section 3: dtheta/dz has order >= 2")
# hPhi + G has no z^1 term if Phi = c + O(z^3) and h, G affine in (x,y)
g0, g1, g2, f0, f1, f2, cc = sp.symbols("g0 g1 g2 f0 f1 f2 cc")
combo = (g0 + g1*xexpr + g2*yexpr)*cc + (f0 + f1*xexpr + f2*yexpr)
cser = sp.expand(ser(combo, 2))
ok(cser.coeff(zl, 1) == 0, "planar Section 3: h Phi + G has zero z^1 coefficient")
# derivation of (3) and (4)
sig = sp.symbols("sig", real=True)
P = sp.Function("P")(sig)
nuv = sp.Matrix([sp.cos(sig), sp.sin(sig)])
qs = P*nuv + P.diff(sig)*J(nuv)
eq1 = P**3 - al*P - bs*sp.cos(sig)
Pd = sp.solve(sp.diff(eq1, sig), P.diff(sig))[0]
ok(is0(Pd + bs*sp.sin(sig)/(3*P**2 - al)), "planar (3) second equation")
Ssym, Csym = sp.symbols("Ssym Csym")
xs = qs[0].subs(P.diff(sig), Pd).subs({sp.sin(sig): Ssym, sp.cos(sig): Csym})
ys = qs[1].subs(P.diff(sig), Pd).subs({sp.sin(sig): Ssym, sp.cos(sig): Csym})
csub = (P**3 - al*P)/bs
red_ = lambda f: sp.expand(sp.expand(f).subs(Ssym**2, 1 - Csym**2)).subs(Csym, csub)
ok(is0(red_(xs) - (2*P**4*(P**2 - al) + bs**2)/(bs*(3*P**2 - al))), "planar (4): x formula")
ok(is0(red_(ys) - 2*P**3*Ssym/(3*P**2 - al)), "planar (4): y formula")
ok(is0(red_(ys**2) - 4*P**6*(bs**2 - P**2*(P**2 - al)**2)/(bs**2*(3*P**2 - al)**2)), "planar (4): y^2 formula")
vsym = Pd.subs({sp.sin(sig): Ssym, sp.cos(sig): Csym})
ok(is0(red_(ys*P/vsym) + 2*P**4/bs), "planar (4): y Z = -2 s^2/b")

# --- planar-jet Section 3 rank-one algebra, rederived without the lane's helper conventions
tt, A, B, C, a = sp.symbols("tt A B C a", nonzero=True)
K, Hs = sp.symbols("K Hs")  # independent affine forms treated as coordinates of their 2D span
chi = tt**2 - B*tt + A*C
af = sp.sqrt(chi)  # a^2 = chi up to the constant absorbed in [K,H]
gam = sp.diff(af, tt)/af
hh = (A*K + tt*Hs)/af
GG = (B - tt)*K + C*Hs
Phi = af*K/Hs
ok(is0(hh*Phi + GG - (A*K**2 + B*K*Hs + C*Hs**2)/Hs), "jet (3): Z H = A K^2 + B K H + C H^2")
brk = lambda f, g: sp.diff(f, K)*sp.diff(g, Hs) - sp.diff(f, Hs)*sp.diff(g, K)  # coefficient of [K,H]
ok(is0(brk(af*hh, GG) - chi), "jet (3): a^2 b0 = chi [K,H] (with a h)")
alpha = af**2*(1 + gam*(B - tt))/A
Psi = alpha*K/Hs
G2 = (af*gam*C - tt*alpha/af)*K
rhs1 = GG*sp.diff(Phi, tt) - sp.diff(GG, tt)*Phi
ok(is0(hh*Psi + G2 - rhs1), "jet Section 3: particular solution of the first equation")
lastc = brk(hh, G2) - brk(GG, sp.diff(GG, tt))
b0c = chi/af**2  # b0 in units of [K,H]
ok(is0(sp.simplify((alpha*b0c - lastc)*A) - (4*A*C - B**2)/2), "jet Section 3: residual = (4AC - B^2)/2 / A")

# --- pencil Section 2: (4) from (5) at O, and (6)
F = sp.Function("F")(tt)
aF = sp.Function("aF")(tt)
eq4 = F*F.diff(tt, 2) + 2*(aF.diff(tt)/aF)*F*F.diff(tt) - 2*F.diff(tt)**2
c0 = sp.symbols("c0")
cand = sp.sqrt(c0*F**2/F.diff(tt))
ok(is0(eq4.subs(aF, cand).doit()), "pencil (6) solves (4)")
# (5) from planar-jet (2) first line on L=0 using the two t-derivatives of Z = h Phi + G
Gs, Gt, Gtt, H2s, gs = sp.symbols("Gs Gt Gtt H2s gs")
Phi_L = -af*Gt/H2s
Phit_L = -af*(Gtt + 2*gs*Gt)/(2*H2s)
ok(is0((Gs*Phit_L - Gt*Phi_L)*H2s - af*(Gt**2 - Gs*(Gtt + 2*gs*Gt)/2)), "pencil (5)")
# pencil Section 1 representation
H1, H2, K1, K2, Q = sp.symbols("H1 H2 K1 K2 Q")
L_ = H1 + tt*H2
Gp = Q - K1/tt - tt*K2
Phip = (a/tt)*(K1/H1 + tt*K2/H2)
ok(is0((L_/a)*Phip + Gp - (H2*K1/H1 + H1*K2/H2 + Q)), "pencil (1): h Phi + G = Z")

if fails:
    print("FAILED:", fails)
    sys.exit(3)
print("All planar checks passed.")
