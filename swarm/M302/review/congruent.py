"""M302: identities used in the general congruent-line exclusion (NOTES.md section 2).

se(3) elements are 6-vectors (Om; w) acting on points by x -> Om x x + w, bracket = matrix commutator of the 4x4
hats (the Maurer-Cartan convention checked in circles.py Part 0). Parts:
  1. bracket = commutator of hats; out-of-plane algebra p: eta x = l^eta(x) e3 on Pi0 = {x3 = 0},
     l^eta = w3 + Om1 x2 - Om2 x1, and [eps, eta] acts on Pi0 as the in-plane field
     l^eps grad l^eta - l^eta grad l^eps; symmetric-pair relations.
  2. planar volume formula det[A, B, h T] = h (A_n B_3 - A_3 B_n), n = e3 x T; for xi0 = omega0 rotation about p:
     <xi0 Y, n> = omega0 <Y - p, T>, <T, xi0 Y> = omega0 <Y - p, T x e3>.
  3. ad_xi has characteristic polynomial x^2 (x^2 + |Om|^2)^2: no nonzero real eigenvalue, so se(3) has no
     non-abelian 2-dimensional subalgebra.
  4. Legendrian identity: for Y_s = rho Y + mu eta1 Y + nu Y_tau (rho, eta1 depending on s only),
     d_s <Y_tau, eta1 Y> = <Y_tau, (eta1' - [rho, eta1]) Y> + mu_tau |eta1 Y|^2 + d_tau(nu <Y_tau, eta1 Y>).
  5. volume and MC expansions of the Legendrian case B; MC of the planar case B with xi^s = (b/I) xi^sig + kappa.
  6. (numerical, sanity only) dim ker L on sample curves: generic 0, planar 3, closed Legendrian (screw) 1.
Every step prints PASS/FAIL; exit status 0 iff all pass.
"""
import numpy as np
import sympy as sp

ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


def vec(name):
    return sp.Matrix(sp.symbols(name + '1:4', real=True))


def el(name):
    return sp.Matrix(sp.symbols(name + '1:7', real=True))


def br(x1, x2):
    O1, w1 = x1[:3, 0], x1[3:, 0]
    O2, w2 = x2[:3, 0], x2[3:, 0]
    return sp.Matrix.vstack(O1.cross(O2), O1.cross(w2) - O2.cross(w1))


def act(x, p):
    """velocity of the Killing field x at the point p"""
    return x[:3, 0].cross(p) + x[3:, 0]


def lin(x, v):
    """linear part of x acting on a vector v"""
    return x[:3, 0].cross(v)


def hat(x):
    M = sp.zeros(4, 4)
    O = x[:3, 0]
    M[0, 1], M[0, 2], M[1, 2] = -O[2], O[1], -O[0]
    M[1, 0], M[2, 0], M[2, 1] = O[2], -O[1], O[0]
    M[0:3, 3] = x[3:, 0]
    return M


def zero(M):
    return all(sp.cancel(sp.expand(e)) == 0 for e in M)


# ---------------- Part 1 ----------------
a, b = el('a'), el('b')
report("1a bracket (Om x Om', Om x w' - Om' x w) = commutator of hats", zero(hat(br(a, b)) - (hat(a)*hat(b) - hat(b)*hat(a))))
x1, x2 = sp.symbols('x1 x2', real=True)
X = sp.Matrix([x1, x2, 0])
e3 = sp.Matrix([0, 0, 1])
A1, A2, A3, B1, B2, B3 = sp.symbols('A1 A2 A3 B1 B2 B3', real=True)
eps = sp.Matrix([A1, A2, 0, 0, 0, A3])
eta = sp.Matrix([B1, B2, 0, 0, 0, B3])
l_eps = A3 + A1*x2 - A2*x1
l_eta = B3 + B1*x2 - B2*x1
report("1b p acts on Pi0 by eta x = l^eta(x) e3, l^eta = w3 + Om1 x2 - Om2 x1", zero(act(eta, X) - l_eta*e3))
grad = lambda f: sp.Matrix([sp.diff(f, x1), sp.diff(f, x2), 0])
v_br = act(br(eps, eta), X)
report("1c [eps, eta] acts on Pi0 as l^eps grad l^eta - l^eta grad l^eps (in-plane)",
       zero(v_br - (l_eps*grad(l_eta) - l_eta*grad(l_eps))))
# symmetric pair: se(2) = span(Om3, w1, w2), p = span(Om1, Om2, w3)
C1, C2, C3, D1, D2, D3 = sp.symbols('C1 C2 C3 D1 D2 D3', real=True)
s2a = sp.Matrix([0, 0, C1, C2, C3, 0])
s2b = sp.Matrix([0, 0, D1, D2, D3, 0])
in_se2 = lambda x: all(sp.expand(x[i]) == 0 for i in (0, 1, 5))
in_p = lambda x: all(sp.expand(x[i]) == 0 for i in (2, 3, 4))
report("1d [se2, se2] in se2, [se2, p] in p, [p, p] in se2",
       in_se2(br(s2a, s2b)) and in_p(br(s2a, eta)) and in_se2(br(eps, eta)))
# l1 grad l2 - l2 grad l1 is the rotation about the common zero of l1, l2 with rate A1 B2 - A2 B1 (sign as printed)
fld = l_eps*grad(l_eta) - l_eta*grad(l_eps)
J = sp.Matrix([[sp.diff(fld[i], v) for v in (x1, x2)] for i in (0, 1)])
report("1e l1 grad l2 - l2 grad l1 is an in-plane Killing field (constant antisymmetric Jacobian)",
       sp.expand(J[0, 0]) == 0 and sp.expand(J[1, 1]) == 0 and sp.expand(J[0, 1] + J[1, 0]) == 0)
sol0 = sp.solve([l_eps, l_eta], [x1, x2], dict=True)
report("1f it vanishes at the common zero of l1, l2", len(sol0) == 1 and zero(fld.subs(sol0[0])))

# ---------------- Part 2 ----------------
t, h, om0, p1, p2, y1, y2 = sp.symbols('t h omega0 p1 p2 y1 y2', real=True)
T = sp.Matrix([sp.cos(t), sp.sin(t), 0])
n = e3.cross(T)
Av, Bv = vec('P'), vec('Q')
An, A3_, Bn, B3_ = Av.dot(n), Av[2], Bv.dot(n), Bv[2]
report("2a det[A, B, h T] = h (A_n B_3 - A_3 B_n), n = e3 x T",
       sp.simplify(sp.Matrix.hstack(Av, Bv, h*T).det() - h*(An*B3_ - A3_*Bn)) == 0)
Y = sp.Matrix([y1, y2, 0])
P0 = sp.Matrix([p1, p2, 0])
xi0 = sp.Matrix([0, 0, om0, om0*p2, -om0*p1, 0])     # rotation omega0 about p: omega0 e3 x (Y - p)
report("2b xi0 = (0,0,omega0; omega0 p2, -omega0 p1, 0) acts as omega0 e3 x (Y - p)",
       zero(act(xi0, Y) - om0*e3.cross(Y - P0)))
report("2c mu = <xi0 Y, n> = omega0 <Y - p, T>", sp.simplify(act(xi0, Y).dot(n) - om0*(Y - P0).dot(T)) == 0)
report("2d <T, xi0 Y> = omega0 <Y - p, T x e3> (so L(xi0) = 1 iff h = omega0 <Y - p, T x e3>)",
       sp.simplify(T.dot(act(xi0, Y)) - om0*(Y - P0).dot(T.cross(e3))) == 0)

# ---------------- Part 3 ----------------
xs = el('z')
cols = []
basis = [sp.Matrix([1 if i == j else 0 for i in range(6)]) for j in range(6)]
adM = sp.Matrix.hstack(*[br(xs, e) for e in basis])
lam = sp.symbols('x')
cp = sp.factor(adM.charpoly(lam).as_expr())
O2sum = xs[0]**2 + xs[1]**2 + xs[2]**2
report("3a char poly of ad_xi = x^2 (x^2 + |Om|^2)^2: %s" % cp, sp.expand(cp - lam**2*(lam**2 + O2sum)**2) == 0)
# a 2-dim non-abelian algebra has a basis with [u, v] = v, so ad_u would have eigenvalue 1: impossible by 3a.

# ---------------- Part 4: Legendrian identity (pointwise in jets) ----------------
Yp, Yt, Ytt = vec('Y'), vec('V'), vec('W')
rho, eta1, deta1 = el('r'), el('e'), el('f')
mu, mut, nu, nut = sp.symbols('mu mu_t nu nu_t', real=True)
u1 = act(eta1, Yp)
Ys = act(rho, Yp) + mu*u1 + nu*Yt
Yst = lin(rho, Yt) + mut*u1 + mu*lin(eta1, Yt) + nut*Yt + nu*Ytt      # d_tau of Y_s
lhs = Yst.dot(u1) + Yt.dot(act(deta1, Yp) + lin(eta1, Ys))           # d_s <Y_tau, eta1 Y>
dtau_pair = Ytt.dot(u1) + Yt.dot(lin(eta1, Yt))                       # d_tau <Y_tau, eta1 Y>
rhs = Yt.dot(act(deta1 - br(rho, eta1), Yp)) + mut*u1.dot(u1) + nut*Yt.dot(u1) + nu*dtau_pair
report("4  d_s<Y_tau, eta1 Y> = <Y_tau,(eta1' - [rho,eta1])Y> + mu_tau|eta1 Y|^2 + d_tau(nu <Y_tau, eta1 Y>)",
       sp.expand(lhs - rhs) == 0)

# ---------------- Part 5: expansions ----------------
u0, u2 = vec('g'), vec('k')
bs, c, d, I, kap = sp.symbols('b_s c d I kappa', real=True)
D = lambda p, q: sp.Matrix.hstack(p, q, Yt).det()
vol = D(bs*u0 + u2 + d*u1, I*u0 + c*u1)
report("5a det[b u0 + u2 + d u1, I u0 + c u1, Y_tau] = (c b - d I) D01 + c D21 + I D20",
       sp.expand(vol - ((c*bs - d*I)*D(u0, u1) + c*D(u2, u1) + I*D(u2, u0))) == 0)
u2d = kap*u0 + mu*u1 + nu*Yt
report("5b u2 = kappa u0 + mu u1 + nu Y_tau gives D21 = kappa D01, D20 = -mu D01",
       sp.expand(D(u2d, u1) - kap*D(u0, u1)) == 0 and sp.expand(D(u2d, u0) + mu*D(u0, u1)) == 0)
x0, x1e = el('m'), el('q')           # xi0, xi1
A0 = c*bs - d*I + c*kap
rh = kap*x0 - x1e
lhs5 = br(bs*x0 + x1e + d*eta1, I*x0 + c*eta1)
rhs5 = A0*br(x0, eta1) + I*br(x1e, x0) - c*br(rh, eta1)
report("5c [b xi0 + xi1 + d eta1, I xi0 + c eta1] = A0 [xi0, eta1] + I [xi1, xi0] - c [rho, eta1], "
       "A0 = c b - d I + c kappa, rho = kappa xi0 - xi1", zero(lhs5 - rhs5))
# planar case B: xi^s = (b/I) xi^sig + kappa  =>  [xi^s, xi^sig] = [kappa, xi^sig]
xsig, kv = el('n'), el('o')
report("5d [(b/I) xi^sig + kappa, xi^sig] = [kappa, xi^sig]", zero(br((bs/I)*xsig + kv, xsig) - br(kv, xsig)))

# ---------------- Part 6: numerical sanity of Lemma K ----------------
def kernel_dim(Yf, Ytf, N=400, tol=1e-9):
    tt = np.linspace(0, 2*np.pi, N, endpoint=False)
    rows = []
    for t_ in tt:
        Yv, Vv = Yf(t_), Ytf(t_)
        G = Vv @ Vv
        # L(e_j): Om_j = unit, w = 0 -> <V, e_j x Y>; w_j unit -> <V, e_j>
        r_ = [np.dot(Vv, np.cross(np.eye(3)[j], Yv))/G for j in range(3)] + [Vv[j]/G for j in range(3)]
        rows.append(r_)
    sv = np.linalg.svd(np.array(rows), compute_uv=False)
    return int(np.sum(sv < tol*sv[0])), sv


def num_d(f, t_, e=1e-6):
    return (f(t_ + e) - f(t_ - e))/(2*e)


gen = lambda t_: np.array([np.cos(t_) + 0.3*np.cos(2*t_), np.sin(t_) + 0.2*np.sin(3*t_), 0.4*np.sin(2*t_) + 0.1*np.cos(t_)])
plan = lambda t_: np.array([np.cos(t_) + 0.3*np.cos(2*t_), 1.5*np.sin(t_) + 0.2*np.sin(3*t_), 0.0])
# Legendrian for the screw Om = e3 through 0, pitch hp: r^2 phi' + hp z' = 0, closed: phi = sin t - 4 sin 2t, r = 2 + cos t
hp = 0.7
rr = lambda t_: 2 + np.cos(t_)
ph = lambda t_: np.sin(t_) - 4*np.sin(2*t_)
php = lambda t_: np.cos(t_) - 8*np.cos(2*t_)


def zz(t_):
    # z = -(1/hp) int_0^t r^2 phi' dt, exact antiderivative of (2 + cos)^2 (cos - 8 cos 2t)
    from scipy.integrate import quad
    return -quad(lambda u: rr(u)**2*php(u), 0, t_)[0]/hp


try:
    import scipy  # noqa: F401
    leg = lambda t_: np.array([rr(t_)*np.cos(ph(t_)), rr(t_)*np.sin(ph(t_)), zz(t_)])
    leg_ok = abs(zz(2*np.pi)) < 1e-9
except ImportError:
    leg = None
    leg_ok = False
res = {}
for name, f in [('generic', gen), ('planar', plan)] + ([('Legendrian', leg)] if leg is not None else []):
    kd, sv = kernel_dim(f, lambda t_, f=f: num_d(f, t_), N=240, tol=1e-7)
    res[name] = kd
    print("   %s: dim ker L = %d, singular values %s" % (name, kd, np.array2string(sv, precision=3)))
report("6  (numerical) dim ker L: generic 0, planar 3, closed Legendrian 1 (curve closes: %s)" % leg_ok,
       res.get('generic') == 0 and res.get('planar') == 3 and res.get('Legendrian') == 1 and leg_ok)
print("ALL PASS" if ok_all else "SOME FAILED")
raise SystemExit(0 if ok_all else 1)
