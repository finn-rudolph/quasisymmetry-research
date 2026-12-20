"""Referee F: independent checks for finite.md, two.md (Theorems B, C, Lemma 2, Corollary).

Written independently of swarm/X314/finite_check.py (different parametrization where possible).
"""
import sys
import random
import sympy as sp

I = sp.I
zz = sp.symbols("zz", nonzero=True)  # z = e^{i theta}
fails = []


def ok(cond, label):
    print(("ok   " if cond else "FAIL ") + label, flush=True)
    if not cond:
        fails.append(label)


def is0(e):
    return sp.simplify(sp.expand(e)) == 0


def dth(f):
    return I*zz*sp.diff(f, zz)


def vec(name):
    return sp.Matrix(sp.symbols(name + "_0:3"))


# ---------------------------------------------------------------- A. mode formula (2), arbitrary support
def mode_formula(S):
    hh = sp.symbols("hh")
    coef, dcoef = {}, {}
    coef[0], dcoef[0] = vec("c"), vec("dc")
    for kk in S:
        coef[kk], dcoef[kk] = vec(f"a{kk}"), vec(f"da{kk}")
        coef[-kk], dcoef[-kk] = vec(f"ab{kk}"), vec(f"dab{kk}")
    X = sum((coef[m]*zz**m for m in coef), sp.zeros(3, 1))
    dX = sum((dcoef[m]*zz**m for m in dcoef), sp.zeros(3, 1))
    V = dth(X)
    expr = sp.expand(dth(V).dot(dX) - V.dot(dth(dX)) - hh*V.dot(V))
    good = True
    mx = 2*max(S)
    for N in range(-mx, mx + 1):
        lhs = expr.coeff(zz, N) if N != 0 else expr.subs(zz, 0) if False else None
        poly = sp.Poly(expr*zz**mx, zz)
        lhs = poly.coeff_monomial(zz**(N + mx))
        rhs = 0
        for i in coef:
            j = N - i
            if j in coef:
                rhs += i*(j - i)*coef[i].dot(dcoef[j]) + hh*i*j*coef[i].dot(coef[j])
        good = good and is0(lhs - rhs)
    return good


ok(mode_formula([1, 3, 4]), "finite (2): mode identity for support {1,3,4}")
ok(mode_formula([1, 2]), "finite (2): mode identity for support {1,2}")

# ---------------------------------------------------------------- B. determinant (5)
V1, V2, q1, q2, U1, U2, sg, lam, w = sp.symbols("V1 V2 q1 q2 U1 U2 sg lam w")
Vv = sp.Matrix([V1, V2, 0])
Xy = sp.Matrix([-sg*q2, sg*q1, lam])  # sigma J q + lambda n
Xs = sp.Matrix([U1, U2, w])
det = sp.Matrix.hstack(Vv, Xy, Xs).det()
ok(is0(det - (sg*(V1*q1 + V2*q2)*w - lam*(V1*U2 - V2*U1))), "finite (5): H = sigma (V.q) w - lambda det(V,U)")

# ---------------------------------------------------------------- C. finite Section 3 order m+1 test (direct)
a0, b0 = sp.symbols("a0 b0", positive=True)
th = sp.symbols("th", real=True)
q = sp.Matrix([a0*(zz + 1/zz)/2, b0*(zz - 1/zz)/(2*I)])
Vq = dth(q)
for m in (2, 3, 4):
    Um = sp.Matrix(sp.symbols(f"Um{m}_0:2"))
    Ubm = sp.Matrix(sp.symbols(f"Ubm{m}_0:2"))
    U = Um*zz**m + Ubm*zz**(-m)
    force = sp.expand(dth(Vq).dot(U) - Vq.dot(dth(U)))
    q1v = sp.Matrix([a0, -I*b0])/2
    c = sp.Poly(sp.expand(force*zz**(m + 1)), zz).coeff_monomial(zz**(2*m + 2))
    ok(is0(c - (m - 1)*q1v.dot(Um)), f"finite Section 3: force coefficient at order {m+1} is (m-1) q1.U_m (m={m})")
    detVU = sp.expand(Vq[0]*U[1] - Vq[1]*U[0])
    c2 = sp.Poly(sp.expand(detVU*zz**(m + 1)), zz).coeff_monomial(zz**(2*m + 2))
    ok(is0(c2 - (I*q1v[0]*Um[1] - I*q1v[1]*Um[0])), f"finite Section 3: det(V,U) at order {m+1} is det(i q1, U_m) (m={m})")
ok(is0(sp.Matrix([a0, -I*b0]).dot(sp.Matrix([a0, -I*b0]))/4 - (a0**2 - b0**2)/4), "q1.q1 = (a^2-b^2)/4 != 0")

# ---------------------------------------------------------------- D. Lemma 2, equation (6)
x, y, Bx, By, Bz, al, be = sp.symbols("x y Bx By Bz al be")
Bv = sp.Matrix([Bx, By, Bz])
Rv = sp.Matrix([-y, x, 0])
D0 = al*Bv + be*Rv
ell = Bv.dot(Rv)
r2 = x**2 + y**2
FB = Bv.dot(Bv)
Iq, Cq = D0.dot(Bv), D0.dot(Rv)
ok(is0((r2*FB - ell**2)*D0[2] - (Iq*r2 - ell*Cq)*Bz), "Lemma 2 (6): (r^2 F - l^2)(D0)_z = (I r^2 - l C) B_z")
ok(is0(r2*FB - ell**2 - Bv.cross(Rv).dot(Bv.cross(Rv))), "r^2F - l^2 = |B x R|^2 > 0")

# ---------------------------------------------------------------- E. two Section 2: Gram matrix in x = b.bbar
Mt, xg = sp.symbols("Mt xg", real=True)
A2r, A2i, B2r, B2i, ABr, ABi, AbBr, AbBi = sp.symbols("A2r A2i B2r B2i ABr ABi AbBr AbBi", real=True)
AA = Mt - 4*xg  # a.abar from fixed mean a.abar + 4 b.bbar
BB = xg
G = sp.zeros(4, 4)
G[0, 0] = (AA + A2r)/2; G[1, 1] = (AA - A2r)/2; G[0, 1] = G[1, 0] = A2i/2
G[2, 2] = (BB + B2r)/2; G[3, 3] = (BB - B2r)/2; G[2, 3] = G[3, 2] = B2i/2
G[0, 2] = G[2, 0] = (ABr + AbBr)/2   # Re a . Re b
G[1, 3] = G[3, 1] = (AbBr - ABr)/2   # Im a . Im b
G[0, 3] = G[3, 0] = (ABi + AbBi)/2   # Re a . Im b
G[1, 2] = G[2, 1] = (ABi - AbBi)/2   # Im a . Re b
# cross-check the bilinear dictionary on random real vectors
rnd = random.Random(1)
vals = [sp.Rational(rnd.randint(-9, 9), rnd.randint(1, 5)) for _ in range(12)]
Ra, Ia, Rb, Ib = (sp.Matrix(vals[3*i:3*i + 3]) for i in range(4))
av, bv = Ra + I*Ia, Rb + I*Ib
sub = {Mt: (av.dot(av.conjugate()) + 4*bv.dot(bv.conjugate())), xg: bv.dot(bv.conjugate()),
       A2r: sp.re(av.dot(av)), A2i: sp.im(av.dot(av)), B2r: sp.re(bv.dot(bv)), B2i: sp.im(bv.dot(bv)),
       ABr: sp.re(av.dot(bv)), ABi: sp.im(av.dot(bv)), AbBr: sp.re(av.conjugate().dot(bv)),
       AbBi: sp.im(av.conjugate().dot(bv))}
Gtrue = sp.Matrix(4, 4, lambda i, j: [Ra, Ia, Rb, Ib][i].dot([Ra, Ia, Rb, Ib][j]))
ok(all(is0(e) for e in (G.subs(sub) - Gtrue)), "two Section 2: Gram matrix dictionary")
dG = G.diff(xg)
ok(dG == sp.diag(-2, -2, sp.Rational(1, 2), sp.Rational(1, 2)), "two Section 2: dG/dx = diag(-2,-2,1/2,1/2)")
lc = sp.Poly(sp.expand(G.det()), xg).LC()
ok(lc == 1, f"two Section 2: det G quartic in x with leading coefficient {lc}")

# ---------------------------------------------------------------- F. two Section 4: a_y and (10)
sgm, p1, p2, v3 = sp.symbols("sgm p1 p2 v3")
qq = sp.Matrix([a0*(zz + 1/zz)/2, b0*(zz - 1/zz)/(2*I), 0])
Jq = sp.Matrix([-qq[1], qq[0], 0])
lamb = v3 + p1*(zz + 1/zz)/2 + p2*(zz - 1/zz)/(2*I)
Xy3 = sgm*Jq + lamb*sp.Matrix([0, 0, 1])
ay = sp.Matrix([sp.Poly(sp.expand(Xy3[i]*zz), zz).coeff_monomial(zz**2) for i in range(3)])
ok(all(is0(e) for e in (ay - sp.Matrix([I*sgm*b0, sgm*a0, p1 - I*p2])/2)), "two Section 4: a_y in the moving frame")
av3 = sp.Matrix([a0, -I*b0, 0])/2
ok(is0(av3.dot(ay)), "two Section 4: a.a_y = 0")
ok(is0(4*ay.dot(ay) - (sgm**2*(a0**2 - b0**2) + (p1 - I*p2)**2)), "two Section 4: 4 a_y.a_y = (10)")

# ---------------------------------------------------------------- G. oscillator (11) in Cartesian coordinates
X1, X2, X3 = sp.symbols("X1 X2 X3", real=True)
c0, alp, bet = sp.symbols("c0 alp bet", positive=True)
s = X1**2 + X2**2
rr = sp.sqrt(s)
vz = 2*(s - c0 - alp*X3)/bet          # B_z
Bs = alp*vz - 2*bet*X3                # d(r^2)/dtheta
ur = Bs/(2*rr)                        # B_r
En = X3**2 + vz**2/4
mom2 = c0**2 - (alp**2 + bet**2)*En
ellf = sp.sqrt(mom2)
Bc = sp.Matrix([ur*X1/rr - ellf*X2/s, ur*X2/rr + ellf*X1/s, vz])
coords = (X1, X2, X3)
divB = sum(Bc[i].diff(coords[i]) for i in range(3))
acc = sp.Matrix([sum(Bc[j]*Bc[i].diff(coords[j]) for j in range(3)) for i in range(3)])
target = sp.Matrix([-X1, -X2, -4*X3])
# numeric-exact check at rational points inside the domain (mom2 > 0)
pts = [(sp.Rational(11, 10), sp.Rational(1, 7), sp.Rational(1, 13)), (sp.Rational(9, 10), sp.Rational(-1, 5), sp.Rational(-1, 20)),
       (sp.Rational(1, 3), sp.Rational(23, 25), sp.Rational(1, 30))]
pars = {c0: 1, alp: sp.Rational(1, 3), bet: sp.Rational(1, 2)}
good = True
for P in pts:
    sb = dict(zip(coords, P)); sb.update(pars)
    m2 = mom2.subs(sb)
    if not m2 > 0:
        print("point outside domain", P, m2); good = False; continue
    good = good and sp.simplify(divB.subs(sb)) == 0
    good = good and all(sp.simplify(e) == 0 for e in (acc - target).subs(sb))
ok(good, "oscillator (11): div B = 0 and (B.grad)B = -(x,y,4z) = grad Q at sample points (exact)")
# symbolic check of div and acceleration
ok(sp.simplify(divB) == 0, "oscillator (11): div B = 0 symbolically")
ok(all(sp.simplify(e) == 0 for e in (acc - target)), "oscillator (11): (B.grad)B = grad(-(r^2+4z^2)/2) symbolically")
# first integrals: B.grad(B.R) = 0 and B.grad(E) = 0
Lr = -X2*Bc[0] + X1*Bc[1]
ok(sp.simplify(sum(Bc[i]*Lr.diff(coords[i]) for i in range(3))) == 0, "oscillator: B.R first integral")
ok(sp.simplify(sum(Bc[i]*En.diff(coords[i]) for i in range(3))) == 0, "oscillator: E first integral")
# pressure p = Q - |B|^2/2 = -c0 - 2E (Q0 = 0)
pr = -(s + 4*X3**2)/2 - Bc.dot(Bc)/2
ok(sp.simplify(pr - (-c0 - 2*En)) == 0, "oscillator: p = Q0 - c0 - 2E")
# squared momentum on the axis s = 0: equals -((alp^2+bet^2) z + alp c0)^2/bet^2
zt = sp.symbols("zt")
m2axis = (c0**2 - (alp**2 + bet**2)*(zt**2 + (2*(-c0 - alp*zt)/bet)**2/4))
ok(is0(m2axis + ((alp**2 + bet**2)*zt + alp*c0)**2/bet**2), "oscillator: l^2 at s=0 is minus a square")

# ---------------------------------------------------------------- H. two Section 5 Jacobian
t, mu = sp.symbols("t mu")
c0f, af, bf, df = [sp.Function(nm)(mu) for nm in ("c0f", "af", "bf", "df")]
sf = c0f + af*sp.cos(t) + bf*sp.sin(t)
zf = df*sp.cos(t)
jac = sp.diff(sf, t)*sp.diff(zf, mu) - sp.diff(sf, mu)*sp.diff(zf, t)
claim = (c0f.diff(mu)*df*sp.sin(t) + (df*af.diff(mu) - af*df.diff(mu))*sp.sin(t)*sp.cos(t)
         + bf*df.diff(mu)*sp.cos(t)**2 + df*bf.diff(mu)*sp.sin(t)**2)
ok(is0(jac - claim), "two Section 5: Jacobian formula")

if fails:
    print("FAILED:", fails)
    sys.exit(3)
print("All finite/two checks passed.")
