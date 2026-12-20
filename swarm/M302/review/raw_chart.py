"""M302 referee: independent check of the lane's reduction from the raw chart.

The lane (proof.md section 0) writes the class-K conditions for X = g(s,sig) Y(s,tau) through body velocities
xi = g^-1 dg and the map L(xi) = <Y_tau, xi Y>/|Y_tau|^2. Here I start from the raw chart instead:
  X = R(s,sig) Y(s,tau) + t(s,sig),  R = Rz(a) Ry(b) Rz(c) with arbitrary functions a, b, c, t1, t2, t3 of (s,sig),
  Y an arbitrary curve family (y1, y2, y3)(s,tau),
and compute beta_sig = <X_tau, X_sig>/|X_tau|^2, beta_s = <X_tau, X_s>/|X_tau|^2,
omega_{s sig} = det[X_s, X_sig, X_tau]/|X_tau|^2 directly, then compare with
  (a) L(xi^sig), (b) L(xi^s) + q, (c) det[xi^s Y + Y_s, xi^sig Y, Y_tau]/|Y_tau|^2,
with xi = (Omega; w), Omega = vee(R^T dR), w = R^T dt, xi Y = Omega x Y + w. Also:
  (d) the Maurer-Cartan equation d_s xi^sig - d_sig xi^s + [xi^s, xi^sig] = 0 for the bracket
      [(O1;w1),(O2;w2)] = (O1 x O2, O1 x w2 - O2 x w1) used by the lane;
  (e) Lemma S: zeta = Ad_g xi^sig satisfies d_sig zeta = Ad_g d_sig xi^sig and
      d_s zeta = Ad_g (d_s xi^sig + [xi^s, xi^sig]) (hence = Ad_g d_sig xi^s by MC), and X_sig = zeta(X);
  (f) the planar volume identity (V) of proof.md 3.2 from raw 3-vectors;
  (g) the M = 0 remark of the review: with k' = 0, (1.1) and <alpha'> = 1 give c = I, i.e. M (G + iota I) = 0.
Exit 0 iff all pass.
"""
import sympy as sp

ok = True


def rep(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


s, g_, tau = sp.symbols('s sigma tau', real=True)
a, b, c = [sp.Function(n)(s, g_) for n in ('a', 'b', 'c')]
t = sp.Matrix([sp.Function('t%d' % i)(s, g_) for i in (1, 2, 3)])
Y = sp.Matrix([sp.Function('y%d' % i)(s, tau) for i in (1, 2, 3)])


def Rz(x):
    return sp.Matrix([[sp.cos(x), -sp.sin(x), 0], [sp.sin(x), sp.cos(x), 0], [0, 0, 1]])


def Ry(x):
    return sp.Matrix([[sp.cos(x), 0, sp.sin(x)], [0, 1, 0], [-sp.sin(x), 0, sp.cos(x)]])


R = Rz(a)*Ry(b)*Rz(c)
X = R*Y + t
Xs, Xg, Xt = X.diff(s), X.diff(g_), X.diff(tau)


def vee(A):
    return sp.Matrix([A[2, 1], A[0, 2], A[1, 0]])


def simp(e):
    return sp.simplify(sp.expand(sp.expand_trig(e)))


Om_g = vee((R.T*R.diff(g_)).applyfunc(simp))
Om_s = vee((R.T*R.diff(s)).applyfunc(simp))
w_g = (R.T*t.diff(g_)).applyfunc(simp)
w_s = (R.T*t.diff(s)).applyfunc(simp)
rep("0  R^T dR is antisymmetric (R orthogonal)",
    all(simp(e) == 0 for e in (R.T*R.diff(g_) + (R.T*R.diff(g_)).T)))
Yt, Ys = Y.diff(tau), Y.diff(s)
G = Yt.dot(Yt)


def act(Om, w, p):
    return Om.cross(p) + w


xgY = act(Om_g, w_g, Y)
xsY = act(Om_s, w_s, Y)

# (a), (b), (c): compare numerators (|X_tau|^2 = |Y_tau|^2 since R is orthogonal)
rep("a  <X_tau, X_sig> = <Y_tau, xi^sig Y>", simp(Xt.dot(Xg) - Yt.dot(xgY)) == 0)
rep("b  <X_tau, X_s> = <Y_tau, xi^s Y + Y_s>", simp(Xt.dot(Xs) - Yt.dot(xsY + Ys)) == 0)
rep("   |X_tau|^2 = |Y_tau|^2", simp(Xt.dot(Xt) - G) == 0)
detX = sp.Matrix.hstack(Xs, Xg, Xt).det()
detY = sp.Matrix.hstack(xsY + Ys, xgY, Yt).det()
rep("c  det[X_s, X_sig, X_tau] = det[xi^s Y + Y_s, xi^sig Y, Y_tau]", simp(detX - detY) == 0)


def br(O1, w1, O2, w2):
    return O1.cross(O2), O1.cross(w2) - O2.cross(w1)


bO, bw = br(Om_s, w_s, Om_g, w_g)
mcO = (Om_g.diff(s) - Om_s.diff(g_) + bO).applyfunc(simp)
mcw = (w_g.diff(s) - w_s.diff(g_) + bw).applyfunc(simp)
rep("d  Maurer-Cartan d_s xi^sig - d_sig xi^s + [xi^s, xi^sig] = 0 (both components)",
    all(e == 0 for e in mcO) and all(e == 0 for e in mcw))


# (e) Ad_g (Om; w) = (R Om; R w + t x R Om) for g = (R, t)
def Ad(Om, w):
    return R*Om, R*w + t.cross(R*Om)


zO, zw = Ad(Om_g, w_g)
rep("e1 X_sig = zeta(X) with zeta = Ad_g xi^sig", all(simp(e) == 0 for e in (Xg - act(zO, zw, X))))
dO, dw = Ad(Om_g.diff(g_), w_g.diff(g_))
rep("e2 d_sig zeta = Ad_g d_sig xi^sig",
    all(simp(e) == 0 for e in (zO.diff(g_) - dO)) and all(simp(e) == 0 for e in (zw.diff(g_) - dw)))
eO, ew = Ad(Om_g.diff(s) + bO, w_g.diff(s) + bw)
rep("e3 d_s zeta = Ad_g (d_s xi^sig + [xi^s, xi^sig])",
    all(simp(e) == 0 for e in (zO.diff(s) - eO)) and all(simp(e) == 0 for e in (zw.diff(s) - ew)))

# (f) planar volume identity (V), from raw vectors.
# Curve in Pi0 with unit tangent T = (cos th, sin th, 0), speed h; n = e3 x T. xi^sig = I xi0 + eta, eta in p,
# xi^s = beta_s xi0 + eps1 + eps, eps in p; xi0 = rotation omega0 about P = (p1, p2, 0).
th, h, I_, bs, om0, p1, p2, y1, y2, ys1, ys2 = sp.symbols('theta h I b_s omega0 p1 p2 y1 y2 ys1 ys2', real=True)
E1, E2, E3, F1, F2, F3, Q3, Q1, Q2 = sp.symbols('E1 E2 E3 F1 F2 F3 Q3 Q1 Q2', real=True)
T = sp.Matrix([sp.cos(th), sp.sin(th), 0])
e3 = sp.Matrix([0, 0, 1])
n = e3.cross(T)
Yp = sp.Matrix([y1, y2, 0])
Ysp = sp.Matrix([ys1, ys2, 0])
P = sp.Matrix([p1, p2, 0])
xi0Y = om0*e3.cross(Yp - P)
etaO, etaw = sp.Matrix([E1, E2, 0]), sp.Matrix([0, 0, E3])     # eta in p
epsO, epsw = sp.Matrix([F1, F2, 0]), sp.Matrix([0, 0, F3])     # eps in p
e1O, e1w = sp.Matrix([0, 0, Q3]), sp.Matrix([Q1, Q2, 0])       # eps1 in se(2)
etaY = act(etaO, etaw, Yp)
epsY = act(epsO, epsw, Yp)
eps1Y = act(e1O, e1w, Yp)
l_eta = etaY[2]
l_eps = epsY[2]
rep("f0 eta Y = l^eta e3 for eta in p (no in-plane part on Pi0)", simp(etaY[0]) == 0 and simp(etaY[1]) == 0)
mu = xi0Y.dot(n)
nu = (eps1Y + Ysp).dot(n)
Asg = I_*xi0Y + etaY
As = bs*xi0Y + eps1Y + epsY + Ysp
vol = sp.Matrix.hstack(As, Asg, h*T).det()/h**2      # det[xi^s Y + Y_s, xi^sig Y, Y_tau]/|Y_tau|^2
V = (mu*(bs*l_eta - I_*l_eps) + nu*l_eta)/h
rep("f  (V): det[...]/G = (mu (b_s l^eta - I l^eps) + nu l^eta)/h", simp(vol - V) == 0)
rep("f1 mu = <xi0 Y, n> = omega0 <Y - p, T>", simp(mu - om0*(Yp - P).dot(T)) == 0)

# (g) M183 (1.1) with k' = 0: beta_sig = c alpha', c = -(M G + N I)/(M iota - N); <alpha'> = 1 and
# <beta_sig> = I give c = I. With G + iota I = T0/(2 pi):
M, N, iota, Gc, Ic = sp.symbols('M N iota G I', real=True)
expr = sp.expand(-(M*Gc + N*Ic) - Ic*(M*iota - N))
rep("g  c = I  <=>  -(M G + N I) = I (M iota - N)  <=>  M (G + iota I) = 0", sp.simplify(expr + M*(Gc + iota*Ic)) == 0)

print("ALL PASS" if ok else "SOME FAILED")
raise SystemExit(0 if ok else 1)
