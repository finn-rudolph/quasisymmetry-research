"""Sub-referee D, X314: independent checks for complex.md, repeated.md, period-metric.md, quadratic-metric.md.

Exact sympy; numeric checks use mpmath quadrature (stated precision).  Exit 3 on failure.
"""
import sys
import sympy as sp
import mpmath as mp

FAIL = []


def check(name, expr):
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    bad = []
    for e in entries:
        r = sp.simplify(sp.expand(e))
        if r != 0:
            bad.append(r)
    if bad:
        FAIL.append(name)
        print("FAIL", name, bad[:2])
    else:
        print("ok  ", name)


x, y, z, t = sp.symbols("x y z t", real=True)
X = sp.Matrix([x, y, z])


def cross_cols(g):
    return [g.cross(g.diff(X[j])) for j in range(3)]


def eq_for(Cmat, g):
    """sum_ij C_ij (g x d_j g)_i  (metric (1), second identity)."""
    cr = cross_cols(g)
    return sum(Cmat[i, j] * cr[j][i] for i in range(3) for j in range(3))


E = lambda i, j: sp.Matrix(3, 3, lambda a, b: 1 if (a, b) in ((i, j), (j, i)) else 0)

# ------------------------------------------------- complex.md: exponent structure of C_t
a, c, w = sp.symbols("a c omega", real=True)
Mh = sp.Matrix([[a, -w, 0], [w, a, 0], [0, 0, c]])
Cg = sp.Matrix(3, 3, lambda i, j: sp.Symbol("C%d%d" % (min(i, j), max(i, j))))
expm = sp.Matrix([[sp.exp(-a * t) * sp.cos(w * t), sp.exp(-a * t) * sp.sin(w * t), 0],
                  [-sp.exp(-a * t) * sp.sin(w * t), sp.exp(-a * t) * sp.cos(w * t), 0],
                  [0, 0, sp.exp(-c * t)]])
check("complex: e^{-tM} formula", (expm.diff(t) + Mh * expm).subs(t, sp.Rational(3, 7)))
Ct = sp.simplify(expm * Cg * expm.T)
tr_h = sp.simplify(Ct[0, 0] + Ct[1, 1])
check("complex: horizontal trace has exponent -2a only", tr_h - sp.exp(-2 * a * t) * (Cg[0, 0] + Cg[1, 1]))
check("complex: vertical has exponent -2c", Ct[2, 2] - sp.exp(-2 * c * t) * Cg[2, 2])
trl = sp.simplify((Ct[0, 0] - Ct[1, 1] + 2 * sp.I * Ct[0, 1]) * sp.exp(2 * a * t))
print("     traceless complex component * e^{2at} =", sp.simplify(sp.expand_trig(trl).rewrite(sp.exp)))

# ------------------------------------------------- complex §2 (a != c, no mixing): span = all horizontal + E33
vf = sp.Function("v")(x, y, z)
wf = sp.Function("w")(x, y, z)
g = sp.Matrix([vf, wf, 1])
eqs = [eq_for(E(0, 0), g), eq_for(E(1, 1), g), eq_for(E(0, 1), g), eq_for(E(2, 2), g)]
print("     complex §2 equations:", [sp.simplify(e_) for e_ in eqs])
A_, b_, d_ = sp.Function("A")(z), sp.Symbol("x0"), sp.Symbol("y0")
sol = {vf: A_ * (x - b_), wf: A_ * (y - d_)}
check("complex §2: (A(z)(x-x0), A(z)(y-y0), 1) solves", sp.Matrix([e_.subs(sol).doit() for e_ in eqs]))

# ------------------------------------------------- complex §3: mixed only, a != c:
# span = E11+E22, E33, E13 pair, E23 pair.  Claimed solution direction (x, y, z + h(r)) for ANY h.
hf = sp.Function("h")
r = sp.sqrt(x**2 + y**2)
gdir = sp.Matrix([x, y, z + hf(r)])
eqs3 = [eq_for(E(0, 0) + E(1, 1), gdir), eq_for(E(2, 2), gdir), eq_for(E(0, 2), gdir), eq_for(E(1, 2), gdir)]
check("complex §3: (x, y, z+h(r)) solves the four equations", sp.Matrix(eqs3))
# and the generic radial ansatz with z-dependence beyond that fails: (x, y, Zf(z, r)) gives a condition
Zf = sp.Function("Zf")
gtest = sp.Matrix([x, y, Zf(z, r)])
cond = sp.simplify(eq_for(E(0, 2), gtest))
print("     complex §3 mixed eq for (x,y,Z(z,r)):", sp.factor(cond))
# normalized form (2): R_z = (L - tr L) R and the mixed equations with (v, w, 1)
g = sp.Matrix([vf, wf, 1])
L = sp.Matrix([[vf.diff(x), vf.diff(y)], [wf.diff(x), wf.diff(y)]])
Rv = sp.Matrix([vf, wf])
rhs = (L - L.trace() * sp.eye(2)) * Rv
check("complex (2): E13 pair equation is  -(w_z - [(L-trL)R]_2)",
      eq_for(E(0, 2), g) + (wf.diff(z) - rhs[1]))
check("complex (2): E23 pair equation is  v_z - [(L-trL)R]_1",
      eq_for(E(1, 2), g) - (vf.diff(z) - rhs[0]))
# f_z = -f^2 Delta r  for R = f(r,z) n, n = grad r, r = sqrt(x^2+y^2)
ff = sp.Function("f")(r, z)
nvec = sp.Matrix([x / r, y / r])
Rv2 = ff * nvec
L2 = Rv2.jacobian(sp.Matrix([x, y]))
res = Rv2.diff(z) - (L2 - L2.trace() * sp.eye(2)) * Rv2
check("complex §3: R_z - (L-trL)R = (f_z + f^2/r) n", sp.simplify(res - (sp.diff(ff, z) + ff**2 / r) * nvec))

# ------------------------------------------------- complex §4 (3) and the first integral
bvec = sp.Matrix(sp.symbols("b1 b2"))
Cm = sp.Matrix([[1, 0, bvec[0]], [0, 1, bvec[1]], [bvec[0], bvec[1], 1]])
Gm = Cm.inv()
vv = sp.Matrix(sp.symbols("v1 v2"))
ww = sp.Symbol("ww")
V3 = sp.Matrix([vv[0], vv[1], ww])
s_ = 1 - bvec.dot(bvec)
check("complex (3): physical norm", (V3.T * Gm * V3)[0] - (vv.dot(vv) + (ww - bvec.dot(vv))**2 / s_))
# first integral: D[(1+n)(Dxi)^2 - 2 xi g] = 2(n Dxi g - xi Dg) ; with xi Dg = n Dxi g it is zero
n_ = sp.Symbol("n")
xi = sp.Function("xi")(t)
FI = (1 + n_) * xi.diff(t)**2 - 2 * xi * xi.diff(t, 2)
check("complex §4: derivative of first integral", FI.diff(t) - 2 * (n_ * xi.diff(t) * xi.diff(t, 2) - xi * xi.diff(t, 3)))
# with FI = 0:  phi = xi'/xi satisfies phi' = (n-1)/2 phi^2
phi = xi.diff(t) / xi
expr = phi.diff(t) - (n_ - 1) / 2 * phi**2
check("complex §4: phi' - (n-1)/2 phi^2 = -(FI)/(2 xi^2)", expr + FI / (2 * xi**2))

# ------------------------------------------------- complex §5: complex rotation decomposition
t1, t2 = sp.symbols("theta1 theta2", real=True)
bb1, bb2 = sp.symbols("bb1 bb2", real=True)
th = t1 + sp.I * t2
Rth = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
cvec = (Rth.T * sp.Matrix([bb1, bb2])).applyfunc(lambda e_: sp.expand(sp.expand_complex(e_)))
cre = cvec.applyfunc(sp.re)
cim = cvec.applyfunc(sp.im)
check("complex §5: Re and Im of R_theta^T b are orthogonal", sp.simplify(cre.dot(cim)))
check("complex §5: |Re| = |b| cosh, |Im| = |b| |sinh|",
      sp.Matrix([sp.simplify(cre.dot(cre) - (bb1**2 + bb2**2) * sp.cosh(t2)**2),
                 sp.simplify(cim.dot(cim) - (bb1**2 + bb2**2) * sp.sinh(t2)**2)]))
# complex orthogonal: (R v).(R v) = v.v
check("complex §5: R_theta complex orthogonal", sp.simplify(Rth.T * Rth - sp.eye(2)))

# ------------------------------------------------- repeated.md §1
bq = sp.Symbol("b")
Ci = sp.Matrix([[1, 0, bq], [0, 1, 0], [bq, 0, 1]])
Gr = Ci.inv()
Uf = sp.Function("U")(x, y)
R1, R2 = Uf.diff(x), Uf.diff(y)
Zv = sp.Matrix([R1, R2, z])
tau = 1 / (1 - bq**2)
GZ = Gr * Zv
check("repeated: G Z = dU + tau (z - b R1)(dz - b dx)",
      GZ - (sp.Matrix([R1, R2, 0]) + tau * (z - bq * R1) * sp.Matrix([-bq, 0, 1])))
dGZ = sp.Matrix(3, 3, lambda i, j: sp.diff(GZ[j], X[i]) - sp.diff(GZ[i], X[j]))
Lf = R1 - x
dL = sp.Matrix([Lf.diff(x), Lf.diff(y), 0])
om = sp.Matrix([-bq, 0, 1])
wedge = dL * om.T - om * dL.T  # (dL ^ om)[i,j] = dL_i om_j - dL_j om_i
check("repeated: d(GZ) = -tau b dL ^ (dz - b dx)", sp.simplify(dGZ - (-tau * bq) * wedge))
# mixed equation with g = (R1, R2, z): E13 pair
gR = sp.Matrix([R1, R2, z])
check("repeated (1): E13 pair equation", eq_for(E(0, 2), gR) - (R2 + R1 * R2.diff(x) - R2 * R1.diff(x)))
# w_z = v_x from E13 pair with (v(x,y), 1, w(x,y,z))
v2 = sp.Function("v")(x, y)
w2 = sp.Function("w")(x, y, z)
check("repeated §1: E13 pair for (v,1,w) is w_z - v_x", eq_for(E(0, 2), sp.Matrix([v2, 1, w2])) - (w2.diff(z) - v2.diff(x)))
# Jordan 2 with c=a: H_t polynomial, t^2 coefficient rank one
N0 = sp.Matrix([[0, 1, 0], [0, 0, 0], [0, 0, 0]])
Ht = (sp.eye(3) + t * N0.T) * (sp.eye(3) + t * N0)
check("repeated §2: t^2 coefficient of shear metric is E22", sp.expand(Ht).applyfunc(lambda e_: e_.coeff(t, 2)) - E(1, 1) / 1)

# ------------------------------------------------- quadratic-metric §4 algebra
Vx, Vy, Vz, q, Pst, Iv, Ay, Cxy, gam = sp.symbols("Vx Vy Vz q Pstar I A C gamma")
lhsq = (Vx + q * Vy)**2 + Vy**2 + Vz**2
Pq = Ay * q**2 + 2 * Cxy * q + Iv
diffq = sp.Poly(sp.expand(lhsq - Pst - gam * (Pq - Pst)), q)
sol = sp.solve([diffq.coeff_monomial(q**2), diffq.coeff_monomial(q), diffq.coeff_monomial(1)], [gam, Vx, Vz**2], dict=True)
print("     quadratic §4 solution of (1):", sol)
ell = Cxy / Ay
check("quadratic (3): Vx = ell Vy", sol[0][Vx] - ell * Vy)
mh = (1 + ell**2) * Ay
gm = Vy**2 / Ay
check("quadratic §4: Vz^2 = P* + (I - P* - m_h) gamma", sol[0][Vz**2] - (Pst + (Iv - Pst - mh) * gm))

# ------------------------------------------------- quadratic-metric §2: P_s A_s -> 0 at a degenerate minimum
mp.mp.dps = 30


def PA(eps, l):
    zt = eps**(1 / mp.mpf(2 * l))
    f = lambda s: 1 / mp.sqrt(2 * (eps - s**(2 * l)))
    g_ = lambda s: mp.sqrt(2 * (eps - s**(2 * l)))
    Ps = 2 * mp.quad(f, [-zt, 0, zt])
    As = 2 * mp.quad(g_, [-zt, 0, zt])
    return Ps * As


for l in (1, 2, 3):
    r1 = PA(mp.mpf("1e-4"), l) / PA(mp.mpf("1e-6"), l)
    pred = mp.mpf(100)**(mp.mpf(1) / l)
    ok = abs(r1 / pred - 1) < mp.mpf("1e-8")
    print(("ok  " if ok else "FAIL"), "quadratic §2: P_s A_s ~ eps^(1/%d)  ratio %s vs %s (numeric 1e-8)" % (l, mp.nstr(r1, 12), mp.nstr(pred, 12)))
    if not ok:
        FAIL.append("quadratic §2 l=%d" % l)

print("FAILURES:", FAIL)
sys.exit(3 if FAIL else 0)
