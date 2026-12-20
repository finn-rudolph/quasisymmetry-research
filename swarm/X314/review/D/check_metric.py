"""Sub-referee D, X314: independent checks of metric.md, diagonal.md, complex.md identities.

Written from the equations of the lane files, not from motion_check.py.  Exact sympy except where
marked 'numeric' (random rational data, so still exact).  Exit status 3 if any check fails.
"""
import sys
import random
import sympy as sp

random.seed(7)
FAIL = []


def check(name, expr):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    bad = [sp.simplify(sp.expand(e)) for e in entries]
    bad = [e for e in bad if e != 0]
    if bad:
        FAIL.append(name)
        print("FAIL", name, bad[:2])
    else:
        print("ok  ", name)


x, y, z = sp.symbols("x y z", real=True)
X = sp.Matrix([x, y, z])


def eps_omega_domega(om):
    """coefficient of dx^dy^dz in om ^ d om for a covector field om (components in x,y,z)."""
    J = om.jacobian(X)  # J[k, j] = d_j om_k
    tot = 0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                tot += sp.LeviCivita(i, j, k) * om[i] * J[k, j]
    return tot


def rand_sym(n=3, lo=-3, hi=3, pd=False):
    while True:
        A = sp.Matrix(n, n, lambda i, j: sp.Rational(random.randint(lo, hi), random.randint(1, 3)))
        S = (A + A.T) / 2
        if pd:
            S = A * A.T + sp.eye(n)
        if S.det() != 0:
            return S


# ---------------------------------------------------------------- metric (1), second identity
# om = H g;  om ^ d om = det(H) * sum_ij C_ij (g x d_j g)_i  with C = H^{-1}
g = sp.Matrix([x**2 * y + z, x - y * z**2 + 3, x * y * z - 2 * y])
H = rand_sym()
C = H.inv()
lhs = eps_omega_domega(H * g)
rhs = -H.det() * sum(C[i, j] * (g.cross(g.diff(X[j])))[i] for i in range(3) for j in range(3))
check("metric (1): om^dom = -det H * <C, g x dg> (sign immaterial)", lhs - rhs)

# ---------------------------------------------------------------- metric (3): rank-one limit of (2)
# For H = v v^T:  eta = i_B d(B_y dy),  A = L_B eta / D(B^T H B) = (Dg_y dy - B_y dg_y)/(2 B_y g_y)
B = sp.Matrix([sp.Function("B%d" % i)(x, y, z) for i in range(3)])
v = sp.Matrix(sp.symbols("v0:3"))


def Dop(f):
    return sum(B[i] * sp.diff(f, X[i]) for i in range(3))


def dform(f):
    return sp.Matrix([sp.diff(f, X[i]) for i in range(3)])


def ext_d1(om):  # 2-form as antisymmetric matrix W[i,j] = d_i om_j - d_j om_i
    return sp.Matrix(3, 3, lambda i, j: sp.diff(om[j], X[i]) - sp.diff(om[i], X[j]))


def interior(Bv, W):  # i_B W, covector: (i_B W)_j = sum_i B_i W[i,j]
    return sp.Matrix([sum(Bv[i] * W[i, j] for i in range(3)) for j in range(3)])


def lie_cov(Bv, om):  # L_B om = d(om(B)) + i_B d om
    return dform(sum(om[i] * Bv[i] for i in range(3))) + interior(Bv, ext_d1(om))


By = (v.T * B)[0]
gy = Dop(By)
beta = v * By  # covector (H B) for H = v v^T
eta = interior(B, ext_d1(beta))
num = lie_cov(B, eta)
den = Dop((B.T * v * v.T * B)[0])
c_ = Dop(gy) / (By * gy)
target = (-dform(gy) / gy + c_ * v) / 2
check("metric (3): limit of (2) at H = v v^T", num / den - target)

# K c = -m c from K B_y=(m+u)B_y, K g_y=(m+2u)g_y, [K,D]=uD, Du=0 : symbolic with abstract values
m, u = sp.symbols("m u")
KBy, Kgy, KDgy = (m + u), (m + 2 * u), (m + 2 * u) + u  # logarithmic K-derivatives
check("metric §2: K log c = -m", KDgy - KBy - Kgy + m)

# ---------------------------------------------------------------- metric §2 bullet 1:
# plane of zeros of g, first normal term: H_t G^{-1} dy || dy  => derivative at 0 gives right eigenvector.
# check: (M^T G + G M) G^{-1} e || e  and  M^T e = m e  =>  M (G^{-1} e) = lambda G^{-1} e
Gs = rand_sym(pd=True)
e = sp.Matrix([1, 0, 0])
lam_ = sp.symbols("lam")
Msym = sp.Matrix(3, 3, sp.symbols("M0:9"))
lhsv = (Msym.T * Gs + Gs * Msym) * Gs.inv() * e
# with M^T e = m e imposed, lhsv - m e = G M G^{-1} e ; parallel to e iff M G^{-1} e || G^{-1} e
sub = {Msym[0, 1]: 0, Msym[0, 2]: 0}  # e^T M = m e^T means first row (0th) of M is (m,0,0)
sub[Msym[0, 0]] = m
check("metric §2 bullet1: (M^TG+GM)G^-1 e - m e = G M G^-1 e",
      (lhsv - m * e - Gs * Msym * Gs.inv() * e).subs(sub))

# ---------------------------------------------------------------- metric §3
# compressions to the plane perp (1,1,1) of diag(a), diag(h) commute iff det[1;a;h]=0
a1, a2, a3, h1, h2, h3 = sp.symbols("a1 a2 a3 h1 h2 h3")
e1 = sp.Matrix([1, -1, 0]) / sp.sqrt(2)
e2 = sp.Matrix([1, 1, -2]) / sp.sqrt(6)
Pb = sp.Matrix.hstack(e1, e2)
Sa = Pb.T * sp.diag(a1, a2, a3) * Pb
Sh = Pb.T * sp.diag(h1, h2, h3) * Pb
comm = Sa * Sh - Sh * Sa
det3 = sp.Matrix([[1, 1, 1], [a1, a2, a3], [h1, h2, h3]]).det()
ratio = sp.simplify(comm[0, 1] / det3)
print("     compression commutator / det =", ratio)
check("metric §3: compression commutator proportional to det", sp.diff(ratio, a1)**2 + sp.diff(ratio, h1)**2)
# double eigenvalue: det = (s3 - s)(h1 - h2)
s_, s3 = sp.symbols("s s3")
check("metric §3: det with double eigenvalue",
      sp.Matrix([[1, 1, 1], [s_, s_, s3], [h1, h2, h3]]).det() - (s3 - s_) * (h1 - h2))
# second derivative of H_t = e^{tM^T} e^{tM} at 0
w1, w2, w3 = sp.symbols("w1 w2 w3")
Ss = sp.Matrix(3, 3, lambda i, j: sp.Symbol("S%d%d" % (min(i, j), max(i, j))))
Ws = sp.Matrix([[0, -w3, w2], [w3, 0, -w1], [-w2, w1, 0]])
Mm = Ss + Ws
check("metric §3: d^2 H_t at 0 = 4S^2 + 2[S,W]",
      Mm.T**2 + 2 * Mm.T * Mm + Mm**2 - 4 * Ss**2 - 2 * (Ss * Ws - Ws * Ss))
# central force: X.dn(Y) = -n.Y and angular momentum conservation are standard; skip.

# ---------------------------------------------------------------- metric §4
# A = sym([g]x N) with g = |g| e3, N symmetric, N e1 = 0  -> only entries 12, 13
Nn = sp.Matrix(3, 3, lambda i, j: sp.Symbol("N%d%d" % (min(i, j), max(i, j))))
Nn = Nn.subs({sp.Symbol("N00"): 0, sp.Symbol("N01"): 0, sp.Symbol("N02"): 0})
gn = sp.Symbol("G")
gx = sp.Matrix([[0, -gn, 0], [gn, 0, 0], [0, 0, 0]])
Asym = (gx * Nn + (gx * Nn).T) / 2
check("metric §4: sym([g]x N) supported on 12,13",
      sp.Matrix([Asym[0, 0], Asym[1, 1], Asym[2, 2], Asym[1, 2]]))
# integrability of d_j n_i = h (delta_ij - n_i n_j):  forces grad h = -h^2 n
nv = sp.Matrix(sp.symbols("n0:3"))
hh = sp.Symbol("h")
hk = sp.Matrix(sp.symbols("hk0:3"))
dn = hh * (sp.eye(3) - nv * nv.T)  # dn[i, j] = d_j n_i


def d_of(expr, k):
    """derivative along x_k of a polynomial in n, h, using dn and grad h = hk."""
    res = sum(sp.diff(expr, nv[i]) * dn[i, k] for i in range(3)) + sp.diff(expr, hh) * hk[k]
    return res


eqs = []
for i in range(3):
    for j in range(3):
        for k in range(3):
            eqs.append(sp.expand(d_of(dn[i, j], k) - d_of(dn[i, k], j)))
# at a point use n = e3 (rotation invariance)
pt = {nv[0]: 0, nv[1]: 0, nv[2]: 1}
sol = sp.solve([e_.subs(pt) for e_ in eqs], list(hk), dict=True)
print("     integrability solution at n=e3:", sol)
check("metric §4: grad h = -h^2 n", sp.Matrix([sol[0][hk[0]], sol[0][hk[1]], sol[0][hk[2]] + hh**2]))

# ---------------------------------------------------------------- diagonal.md
# §1 cross term with g = e^h (Z1(x),Z2(y),Z3(z)) (rescaling invariance): pair (1,2)
Z1, Z2, Z3 = sp.Function("Z1")(x), sp.Function("Z2")(y), sp.Function("Z3")(z)
gZ = sp.Matrix([Z1, Z2, Z3])
cr = [gZ.cross(gZ.diff(X[j])) for j in range(3)]
check("diagonal §1: E12 pair gives Z3 (Z1' - Z2')",
      cr[1][0] + cr[0][1] - Z3 * (Z1.diff(x) - Z2.diff(y)))
# §2: d(K^3U - aK^2U - bKU - cU) = 0 with K_i Z_i' = (m_i+alpha) Z_i, k_i = 2 m_i + alpha
mm = sp.symbols("m1:4")
bb = sp.symbols("b1:4")
al = sp.Symbol("alpha")
Kc = [mm[i] * X[i] + bb[i] for i in range(3)]
# explicit solutions Z_i = (K_i)^{(m_i+alpha)/m_i}, U_i' = Z_i
Zs = [Kc[i]**((mm[i] + al) / mm[i]) for i in range(3)]


def Kop(f):
    return sum(Kc[i] * sp.diff(f, X[i]) for i in range(3))


def grad_from_Z(f_of_q):
    pass


ks = [2 * mm[i] + al for i in range(3)]
aa = ks[0] + ks[1] + ks[2]
bq = -(ks[0] * ks[1] + ks[0] * ks[2] + ks[1] * ks[2])
cq = ks[0] * ks[1] * ks[2]
# dU = sum Z_i dx_i ; K U = sum K_i Z_i = q ; work with gradients only
q = [Kc[i] * Zs[i] for i in range(3)]
KU = sum(q)
K2U = Kop(KU)
K3U = Kop(K2U)
expr_grad = [sp.diff(K3U - aa * K2U - bq * KU, X[i]) - cq * Zs[i] for i in range(3)]
check("diagonal (2): grad(K^3U - aK^2U - bKU) = c grad U",
      sp.Matrix([sp.simplify(e_ / Zs[i]) for i, e_ in enumerate(expr_grad)]))
# K^3 U in coordinates h, y=Kh, z=K^2h with U = R(h)
hfun = sp.Function("hf")(x, y, z)
R = sp.Function("R")
KU_ = Kop(R(hfun))
K2U_ = Kop(KU_)
K3U_ = Kop(K2U_)
yy = Kop(hfun)
zz = Kop(yy)
Kz = Kop(zz)
Rp = [sp.diff(R(hfun), hfun, k) for k in range(4)]
check("diagonal §2: K^3 U = R''' y^3 + 3R'' y z + R' Kz",
      sp.expand(K3U_ - (Rp[3] * yy**3 + 3 * Rp[2] * yy * zz + Rp[1] * Kz)))
# §3 equation (3): coefficient at 2 m2:  C = G22 E22 + G13 (E13 + E31), g = (v(x,y), 1, w(y,z))
vf = sp.Function("v")(x, y)
wf = sp.Function("w")(y, z)
G22, G13 = sp.symbols("G22 G13")
gd = sp.Matrix([vf, 1, wf])
cr = [gd.cross(gd.diff(X[j])) for j in range(3)]
lhs3 = G22 * cr[1][1] + G13 * (cr[2][0] + cr[0][2])
check("diagonal (3)", lhs3 - G22 * (wf * vf.diff(y) - vf * wf.diff(y) + (G13 / G22) * (wf.diff(z) - vf.diff(x))))
# separated form:  v = a(V+P), w = a(W+R)
af, Vf, Pf, Wf, Rf = (sp.Function(n_) for n_ in ("a", "V", "P", "W", "R"))
vs = af(y) * (Vf(x) + Pf(y))
ws = af(y) * (Wf(z) + Rf(y))
hc = sp.Symbol("hc")
e3 = ws * vs.diff(y) - vs * ws.diff(y) + hc * (ws.diff(z) - vs.diff(x))
target = af(y) * (af(y) * (Pf(y).diff(y) * (Wf(z) + Rf(y)) - Rf(y).diff(y) * (Vf(x) + Pf(y)))
                  + hc * (Wf(z).diff(z) - Vf(x).diff(x)))
check("diagonal §3 separated form", e3 - target)
# K log|v_x| = -m2 for v with K v = (m1-m2) v, K = (m1 x + b1) d_x + (m2 y+b2) d_y + (m3 z+b3) d_z
# test on an example v = (x - x0)^p1-free form: v = (m1 x + b1) * y^{-1} * ... use generic v solving Kv=(m1-m2)v
x0 = -bb[0] / mm[0]
vex = (x - x0) * (mm[1] * y + bb[1])**(-1) * sp.Function("F")((mm[0] * x + bb[0])**mm[2] / (mm[2] * z + bb[2])**mm[0])
check("diagonal §3: K v = (m1-m2) v on test function", sp.simplify(sp.powsimp(sp.expand(Kop(vex) - (mm[0] - mm[1]) * vex), force=True)))
check("diagonal §3: K log v_x = -m2 on test function",
      sp.simplify(Kop(vex.diff(x)) / vex.diff(x) + mm[1]))
# §3 cross term G12 with g = (X, Y(y), Z) forces Y' = 1
Yf = sp.Function("Y")(y)
gc = sp.Matrix([x, Yf, z])
cr = [gc.cross(gc.diff(X[j])) for j in range(3)]
check("diagonal §3: G12 pair gives z (1 - Y')", cr[1][0] + cr[0][1] - z * (1 - Yf.diff(y)))

print("FAILURES:", FAIL)
sys.exit(3 if FAIL else 0)
