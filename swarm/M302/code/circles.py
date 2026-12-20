"""M302: congruent circle lines on a QS band in class K are symmetric (exact check of NOTES.md 1.1).

Chart X(s,sig,tau) = Z(s,sig) + R(s,sig) Y(s,tau), Y = rho(s)(cos th, sin th, 0), body velocities
xi = g^-1 dg = (Omega; w) (x -> Omega x x + w). Conditions of class K (M183 Prop. A), with tau line time:
  beta_sig = F<X_tau,X_sig>, beta_s = F<X_tau,X_s>, omega = F det[X_s,X_sig,X_tau] independent of tau.
Band condition (1.1) for helicity (0,1): beta_sig = I(s), omega = Om(s) after reparametrizing sig.
Parts:
  0. Maurer-Cartan convention d_s xi^sig - d_sig xi^s + [xi^s, xi^sig] = 0 on an explicit g.
  1. Möbius law with constant period, boost form, th_s = chi' cos th: compatibility, explicit solution, |B|.
  2. beta_sig and beta_s identities <=> the in-plane body velocities stated in NOTES.md.
  3. volume identity: Fourier modes; solve.
  4. Maurer-Cartan rows; the elimination: Om2 = 0, then K Killing.
  5. Branch I = 0: degree-2 part of the volume identity.
Every step prints PASS/FAIL; exit status 0 iff all pass.
"""
import sympy as sp

ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


s, sig, th, tau, phi = sp.symbols('s sigma theta tau phi', real=True)
Lam = sp.symbols('Lambda', positive=True)
rho = sp.Function('rho')(s)
chi = sp.Function('chi')(s)
I = sp.Function('I')(s)
Om = sp.Function('Om')(s)
C = Lam*sp.cosh(chi)
S = Lam*sp.sinh(chi)
rp, cp = sp.diff(rho, s), sp.diff(chi, s)


def cross(a, b):
    return a.cross(b)


def br(x1, x2):
    """bracket of (Omega, w) pairs as 6-vectors"""
    O1, w1 = x1[:3, 0], x1[3:, 0]
    O2, w2 = x2[:3, 0], x2[3:, 0]
    return sp.Matrix.vstack(cross(O1, O2), cross(O1, w2) - cross(O2, w1))


# ---------------- Part 0: Maurer-Cartan convention ----------------
a1, a2 = sp.symbols('a1 a2', real=True)


def hat(Ov, wv):
    M = sp.zeros(4, 4)
    M[0, 1], M[0, 2], M[1, 2] = -Ov[2], Ov[1], -Ov[0]
    M[1, 0], M[2, 0], M[2, 1] = Ov[2], -Ov[1], Ov[0]
    M[0:3, 3] = wv
    return M


def vee(M):
    return sp.Matrix([M[2, 1], M[0, 2], M[1, 0], M[0, 3], M[1, 3], M[2, 3]])


# g(s,sig) = T(s*sig) Rz(s) Rx(sig) Rz(s*sig): explicit, non-commuting factors, s- and sig-dependent
def Rz(a):
    M = sp.eye(4); M[0, 0], M[0, 1], M[1, 0], M[1, 1] = sp.cos(a), -sp.sin(a), sp.sin(a), sp.cos(a); return M


def Rx(a):
    M = sp.eye(4); M[1, 1], M[1, 2], M[2, 1], M[2, 2] = sp.cos(a), -sp.sin(a), sp.sin(a), sp.cos(a); return M


def Tr(v3):
    M = sp.eye(4); M[0:3, 3] = v3; return M


g = Tr(sp.Matrix([s*sig, s**2, sig])) * Rz(s) * Rx(sig) * Rz(s*sig)
gi = sp.eye(4); gi[0:3, 0:3] = g[0:3, 0:3].T; gi[0:3, 3] = -g[0:3, 0:3].T*g[0:3, 3]
xs = vee(sp.simplify(gi*g.diff(s)))
xg = vee(sp.simplify(gi*g.diff(sig)))
mc = sp.simplify(xg.diff(s) - xs.diff(sig) + br(xs, xg))
report("0  Maurer-Cartan convention d_s xi^sig - d_sig xi^s + [xi^s,xi^sig] = 0", all(sp.simplify(e) == 0 for e in mc))

# ---------------- Part 1: Möbius law ----------------
v = Lam*(sp.cosh(chi) - sp.sinh(chi)*sp.sin(th))   # th_tau
u = cp*sp.cos(th)                                   # th_s
compat = sp.simplify(sp.diff(v, s) + sp.diff(v, th)*u - sp.diff(u, th)*v)
report("1a th_tau = Lam(cosh chi - sinh chi sin th), th_s = chi' cos th commute", compat == 0)
# explicit solution sin th = tanh(atanh(sin phi) + chi), phi = Lam tau: th_tau * (cosh chi + sinh chi sin phi) = Lam
aa = sp.symbols('a', real=True)  # sin phi = tanh a
sin_th = sp.tanh(aa + chi)
lhs = (sp.cosh(chi) - sp.sinh(chi)*sin_th)*(sp.cosh(chi) + sp.sinh(chi)*sp.tanh(aa))
report("1b (cosh chi - sinh chi sin th)(cosh chi + sinh chi sin phi) = 1 on the boost",
       sp.simplify((lhs - 1).rewrite(sp.exp)) == 0)
# and d th/d phi = cosh a / cosh(a+chi) equals that ratio (cos th = sech(a+chi), cos phi = sech a)
ratio = sp.sech(aa + chi)**-1 * 0 + sp.cosh(aa)/sp.cosh(aa + chi)
report("1c d th/d phi = (cosh chi - sinh chi sin th)", sp.simplify((ratio - (sp.cosh(chi) - sp.sinh(chi)*sin_th)).rewrite(sp.exp)) == 0)

# ---------------- Part 2: beta identities ----------------
er = sp.Matrix([sp.cos(th), sp.sin(th), 0])
et = sp.Matrix([-sp.sin(th), sp.cos(th), 0])
e3 = sp.Matrix([0, 0, 1])
Y = rho*er
Yt = rho*v*et
Ys = rp*er + rho*u*et
O1, O2, O3, w1, w2, w3, bsig = sp.symbols('O1 O2 O3 w1 w2 w3 b_sig', real=True)
P1, P2, P3, z1, z2, z3, bs = sp.symbols('P1 P2 P3 z1 z2 z3 b_s', real=True)
Vsig = sp.Matrix([w1, w2, w3]) + cross(sp.Matrix([O1, O2, O3]), Y)
Vs = sp.Matrix([z1, z2, z3]) + cross(sp.Matrix([P1, P2, P3]), Y) + Ys
# divide by |Y_tau| = rho v analytically: Y_tau = rho v e_theta
ra = sp.expand(et.dot(Vsig) - bsig*rho*v)
rb = sp.expand(et.dot(Vs) - bs*rho*v)


def trig_coeffs(expr, var=th, deg=2):
    """coefficients of 1, cos k th, sin k th (k<=deg) of a trig polynomial in th, exactly"""
    z = sp.symbols('z')
    e = sp.expand(expr)
    e = e.subs({sp.cos(var): (z + 1/z)/2, sp.sin(var): (z - 1/z)/(2*sp.I)})
    e = sp.expand(e*z**(deg + 4))
    poly = sp.Poly(e, z)
    coeffs = {m - (deg + 4): cf for (m,), cf in poly.terms()}
    assert all(sp.simplify(c) == 0 for m, c in coeffs.items() if abs(m) > deg), "degree too high"
    out = {}
    for k in range(0, deg + 1):
        cpos, cneg = coeffs.get(k, 0), coeffs.get(-k, 0)
        if k == 0:
            out['1'] = sp.simplify(cpos)
        else:
            out['c%d' % k] = sp.simplify(cpos + cneg)
            out['s%d' % k] = sp.simplify(sp.I*(cpos - cneg))
    return out


ca = trig_coeffs(ra, deg=1)
sola = sp.solve([ca['1'], ca['c1'], ca['s1']], [O3, w1, w2], dict=True)
report("2a beta_sig identity <=> (O3, w1, w2) = b_sig (C, rho S, 0); w3, O1, O2 free",
       len(sola) == 1 and sp.simplify(sola[0][O3] - bsig*C) == 0 and sp.simplify(sola[0][w1] - bsig*rho*S) == 0
       and sola[0][w2] == 0)
cb = trig_coeffs(rb, deg=1)
solb = sp.solve([cb['1'], cb['c1'], cb['s1']], [P3, z1, z2], dict=True)
report("2b beta_s identity <=> (P3, z1, z2) = (b_s C, b_s rho S, -rho chi')",
       len(solb) == 1 and sp.simplify(solb[0][P3] - bs*C) == 0 and sp.simplify(solb[0][z1] - bs*rho*S) == 0
       and sp.simplify(solb[0][z2] + rho*cp) == 0)

# ---------------- Part 3: volume identity ----------------
Vsig2 = Vsig.subs(sola[0])
Vs2 = Vs.subs(solb[0])
om = sp.symbols('om', real=True)
det = sp.Matrix.hstack(Vs2, Vsig2, et).det()
rv = sp.expand(det - om*rho*v)
cv = trig_coeffs(rv, deg=2)
print("   volume modes:", {k: sp.factor(e) for k, e in cv.items()})
# solve the cos2, sin2, cos1 modes for the s-velocity's free part (P1, P2, z3)
solv1 = sp.solve([cv['c2'], cv['s2'], cv['c1']], [P1, P2, z3], dict=True)
report("3a cos2, sin2, cos modes determine (P1, P2, z3) uniquely (b_sig S rho != 0)", len(solv1) == 1)
solv1 = solv1[0]
expP1 = bs/bsig*O1 + cp/(bsig*S)*O2
expP2 = bs/bsig*O2 - cp/(bsig*S)*O1
expz3 = bs/bsig*w3 - rp/(bsig*S)*O2
report("3b P1 = (b_s/b_sig) O1 + chi' O2/(b_sig S), P2 = (b_s/b_sig) O2 - chi' O1/(b_sig S), "
       "z3 = (b_s/b_sig) w3 - rho' O2/(b_sig S)",
       all(sp.simplify(solv1[k] - e) == 0 for k, e in [(P1, expP1), (P2, expP2), (z3, expz3)]))
rest = [sp.simplify(cv['1'].subs(solv1)), sp.simplify(cv['s1'].subs(solv1))]
print("   constant and sin modes after that:", [sp.factor(e) for e in rest])
# linear in (w3, O1) with right side om: determinant
Mlin = sp.Matrix([[sp.diff(e, w3), sp.diff(e, O1)] for e in rest])
detM = sp.factor(Mlin.det())
print("   det of the (w3, O1) system:", detM)
report("3c the (w3, O1) system has determinant proportional to rho^2 chi'^2 - rho'^2",
       sp.simplify(detM/(rho**2*cp**2 - rp**2)).free_symbols.isdisjoint({O2, bs, bsig, om}) and
       sp.simplify(detM/(rho**2*cp**2 - rp**2)) != 0)
solv2 = sp.solve(rest, [w3, O1], dict=True)[0]
print("   w3 =", sp.factor(solv2[w3]), "; O1 =", sp.factor(solv2[O1]))
report("3d w3, O1 are om times functions of s only (no O2, b_s, b_sig dependence except om, b_sig)",
       all(sp.simplify(solv2[k]).free_symbols.isdisjoint({O2, bs}) for k in (w3, O1)))
# degenerate determinant: rho' = eps rho chi' forces om = 0
eps = sp.symbols('epsilon')
degsys = [sp.simplify(e.subs(rp, eps*rho*cp)) for e in rest]
for e_ in (1, -1):
    sys_e = [sp.expand(d.subs(eps, e_)) for d in degsys]
    # combination eliminating (w3, O1): left null vector of the matrix
    Me = sp.Matrix([[sp.diff(d, w3), sp.diff(d, O1)] for d in sys_e])
    ns = Me.T.nullspace()
    comb = sp.simplify(sum(ns[0][i]*sys_e[i] for i in range(2)))
    report("3e degenerate case rho' = %+d rho chi': consistency gives om*(nonzero) = 0: %s" % (e_, sp.factor(comb)),
           sp.simplify(comb.subs(om, 0)) == 0 and sp.simplify(comb) != 0)

# ---------------- Part 4: Maurer-Cartan with (1.1): b_sig = I(s), om = Om(s) ----------------
# Jet variables (rational arithmetic only): E = exp(chi), r0,r1 = rho, rho', x1 = chi', I0,I1 = I, I',
# M0,M1 = Om, Om'; sigma-dependent: P = Om2, B = beta_s and their first derivatives P_s, P_g, B_s, B_g.
E, r0, r1, r2, x1, x2, I0, I1, M0, M1 = sp.symbols('E r0 r1 r2 x1 x2 I0 I1 M0 M1')
P, P_s, P_g, B, B_s, B_g = sp.symbols('P P_s P_g B B_s B_g')
ch, sh = (E + 1/E)/2, (E - 1/E)/2
Cj, Sj = Lam*ch, Lam*sh
Ds_map = {E: E*x1, r0: r1, r1: r2, x1: x2, I0: I1, M0: M1, P: P_s, B: B_s}
Dg_map = {P: P_g, B: B_g}


def Dop(expr, mp):
    return sum(sp.diff(expr, k)*v for k, v in mp.items())


# volume constant and sin modes, in jets: solve for (W, O1)
Wj, O1j = sp.symbols('Wj O1j')
eqs = [-Lam*M0*r0*ch + O1j*r0**2*x1 - Wj*r1, (Lam*M0*sh - O1j*r1 + Wj*x1)*r0]
# cross-check these two equations against the symbolic ones of Part 3 (rest), with om = Om, b_sig = I
chk_rest = []
for e_sym, e_jet in zip(rest, eqs):
    e1 = e_sym.subs({om: Om}).subs({w3: Wj, O1: O1j})
    e1 = e1.subs({sp.Derivative(rho, s): r1, sp.Derivative(chi, s): x1}).subs({rho: r0, Om: M0})
    e1 = e1.rewrite(sp.exp).subs(sp.exp(chi), E)
    chk_rest.append(sp.cancel(sp.together(e1 - e_jet)) == 0)
report("4.0 jet form of the constant and sin volume modes agrees with Part 3", all(chk_rest))
solW = sp.solve(eqs, [Wj, O1j], dict=True)[0]
W_ = sp.cancel(solW[Wj]); O1_ = sp.cancel(solW[O1j])
xi_sig = sp.Matrix([O1_, P, I0*Cj, I0*r0*Sj, 0, W_])
P1_ = (B/I0)*O1_ + x1*P/(I0*Sj)
P2_ = (B/I0)*P - x1*O1_/(I0*Sj)
z3_ = (B/I0)*W_ - r1*P/(I0*Sj)
xi_s = sp.Matrix([P1_, P2_, B*Cj, B*r0*Sj, -r0*x1, z3_])
MC = (xi_sig.applyfunc(lambda e: Dop(e, Ds_map)) - xi_s.applyfunc(lambda e: Dop(e, Dg_map))
      + br(xi_s, xi_sig)).applyfunc(lambda e: sp.cancel(sp.together(e)))
cand = P*(r1*O1_ + x1*W_)/(I0*Sj)
report("4a MC w2 row = -Om2 (rho' Om1 + chi' W)/(I S)", sp.cancel(MC[4] + cand) == 0)
key = sp.factor(sp.cancel((r1*O1_ + x1*W_)/M0))
print("   (rho' Om1 + chi' W)/Om =", key)
c3 = sp.diff(MC[2], B_g); c4 = sp.diff(MC[3], B_g)
report("4b' Om3 and w1 rows are affine in d_sig beta_s with coefficients -C, -rho S",
       sp.cancel(c3 + Cj) == 0 and sp.cancel(c4 + r0*Sj) == 0 and sp.diff(MC[2], B_g, 2) == 0)
elim = sp.cancel(c4*MC[2] - c3*MC[3])
report("4b'' the elimination is free of d_sig beta_s and of all s- and sig-derivatives of Om2, beta_s",
       sp.cancel(elim).free_symbols.isdisjoint({B_g, B_s, P_s, P_g}))
# exact identity: I S * elim = -(rho S chi' - C rho')(Om1^2 + Om2^2 + I^2 S^2) - C Om1 (rho' Om1 + chi' W)
# so where Om2 != 0 the w2 row (4a) kills the last term and leaves (rho S chi' - C rho')(Q + I^2 S^2) = 0.
target = (r0*Sj*x1 - Cj*r1)*(O1_**2 + P**2 + I0**2*Sj**2)
keyfull = r1*O1_ + x1*W_
ident = sp.cancel(elim*I0*Sj + target + Cj*O1_*keyfull)
report("4b I S (rho S row_Om3 - C row_w1) = (rho S chi' - C rho')(Om1^2+Om2^2+I^2 S^2) + C Om1 (rho' Om1 + chi' W)"
       " [sign: elim = -rho S row_Om3 + C row_w1]", ident == 0)
# rho S chi' = C rho' means r1 = r0 x1 tanh chi; substitute into the numerator of key
tanh_ = sh/ch
kk = sp.factor(sp.cancel(sp.numer(sp.together(key)).subs(r1, r0*x1*tanh_)))
print("   numerator of (rho'Om1+chi'W)/Om at rho' = rho chi' tanh chi:", kk)
q = sp.factor(sp.cancel(kk/x1**2))
report("4c at rho' = rho chi' tanh chi the w2 condition reads chi'^2 * (nonzero, chi'-free) = 0",
       not q.has(x1) and q != 0)
# chi' = 0 (with rho' = 0 then): Om = 0 is forced by the sin mode: Lam Om sinh chi = rho' Om1 - chi' W = 0
report("4c' chi' = 0 and rho' = 0: sin volume mode gives Lam Om sinh chi = 0",
       sp.cancel(eqs[1].subs({x1: 0, r1: 0})/r0 - Lam*M0*sh) == 0)
# Om2 = 0 branch
r3z = sp.cancel(MC[2].subs({P: 0, P_s: 0, P_g: 0}))
sol_dbs = sp.solve(r3z, B_g)
print("   Om2 = 0: d_sig beta_s =", sp.factor(sol_dbs[0]) if sol_dbs else None)
report("4d Om2 = 0: the Om3 row gives d_sig beta_s as a function of s only (so 0 by periodicity)",
       len(sol_dbs) == 1 and sp.factor(sol_dbs[0]).free_symbols.isdisjoint({B, B_s, P, P_s, P_g}))
dxs = xi_s.subs({P: 0}).applyfunc(lambda e: sp.cancel(Dop(e, Dg_map).subs({P_g: 0, B_g: 0})))
dxg = xi_sig.subs({P: 0}).applyfunc(lambda e: sp.cancel(Dop(e, Dg_map).subs({P_g: 0})))
report("4e Om2 = 0, d_sig beta_s = 0: d_sig xi^s = d_sig xi^sig = 0, so zeta = Ad_g xi^sig is constant",
       all(e == 0 for e in dxs) and all(e == 0 for e in dxg))

# ---------------- Part 5: branch I = 0 ----------------
# (a) with b_sig = 0: O3 = w1 = w2 = 0. Volume: det[Vs2, Vsig0, Yt], Vsig0 = out-of-plane motion.
Vsig0 = sp.Matrix([0, 0, w3]) + cross(sp.Matrix([O1, O2, 0]), Y)
det0 = sp.Matrix.hstack(Vs2, Vsig0, et).det()
r0 = sp.expand(det0 - om*rho*v)
c0 = trig_coeffs(r0, deg=2)
deg2 = [sp.factor(c0['c2']), sp.factor(c0['s2'])]
print("   I=0 branch, degree-2 modes of the volume identity:", deg2)
# they vanish iff (bs*S, chi') * (O1, O2) = 0 in the sense of the product of two first harmonics
A1, A2 = bs*rho*S, -rho*cp      # A_r = rho' + A1 cos th + A2 sin th
B1, B2 = -rho*O2, rho*O1        # B_3 = w3 + B1 cos th + B2 sin th
expect_c2 = -(A1*B1 - A2*B2)/2
expect_s2 = -(A1*B2 + A2*B1)/2
report("5a I=0: degree-2 part = -(A1 cos + A2 sin)(B1 cos + B2 sin) top modes; zero iff A=0 or B=0",
       sp.simplify(c0['c2'] - expect_c2) == 0 and sp.simplify(c0['s2'] - expect_s2) == 0)
# if B = 0 (O1 = O2 = 0): the cos mode forces b_s S = 0
cB = trig_coeffs(sp.expand(r0.subs({O1: 0, O2: 0})), deg=2)
print("   I=0, O1=O2=0: cos mode", sp.factor(cB['c1']))
report("5b I=0, O1=O2=0: cos mode = -b_s rho S w3 (so b_s = 0 unless w3 = 0; w3 = 0 gives om = 0)",
       sp.simplify(cB['c1'] + bs*rho*S*w3) == 0 and sp.simplify(r0.subs({O1: 0, O2: 0, w3: 0}) + om*rho*v) == 0)
print("ALL PASS" if ok_all else "SOME FAILED")
raise SystemExit(0 if ok_all else 1)
