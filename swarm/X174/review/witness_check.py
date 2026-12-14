"""Referee's independent exact check of the example fields behind the X174 witnesses.

Run from the checkout root:
  SW_CORES=0-3 SW_MEM_GB=3 swarm/sw run X174 swarm/X174/review/witness_check.py

Everything is in Cartesian coordinates, from the Lean definitions as written
(QS/Defs/FillingExamples.lean, RankExamples.lean, Space.lean, AxialData.lean,
OrbitDisk.lean, NormalJets.lean, RankEstimates.lean). The lane's own check
(swarm/X174/check_examples.py) is cylindrical; nothing is shared with it.
Exits 1 on the first identity that does not simplify to zero.
"""
import sys
import sympy as sp

x, y, z, t, v, C, c = sp.symbols("x y z t v C c", real=True)
w1, w2, w3 = sp.symbols("w1 w2 w3", real=True)
X3 = sp.Matrix([x, y, z])
q = x**2 + y**2
s = (q - 1)**2 + q*z**2
count = 0


def zero(label, *terms):
    global count
    for term in terms:
        r = sp.simplify(sp.together(term))
        if r != 0:
            r = sp.simplify(sp.trigsimp(sp.expand(r)))
        if r != 0:
            print("FAIL", label, r)
            sys.exit(1)
        count += 1


def grad(f):
    return sp.Matrix([sp.diff(f, a) for a in (x, y, z)])


def jac(F):
    return F.jacobian(X3)          # column j is the derivative in direction e_j


def curl(F):                        # QS.curl, Space.lean
    D = jac(F)                      # D[i, j] = d_j F_i
    return sp.Matrix([D[2, 1] - D[1, 2], D[0, 2] - D[2, 0], D[1, 0] - D[0, 1]])


def div(F):
    return sum(sp.diff(F[i], X3[i]) for i in range(3))


north = sp.Matrix([0, 0, 1])
K = north.cross(X3)                 # cross north x = (-y, x, 0)
axis = {x: sp.cos(t), y: sp.sin(t), z: 0}
eR = sp.Matrix([sp.cos(t), sp.sin(t), 0])
ez = north

resonant = sp.Matrix([-y/q, x/q, 0])
varying = sp.Matrix([-2*x*z - y/q, -2*y*z + x/q, 4*(q - 1) + 2*z**2])
vertical = ((q - 1)**4 + (q/2 - 24*q*(q - 1)**2)*z**2
            + (48*q**2 - 32*q)*z**4 - 64*q*z**6/5)
radial = ((q - 1)**2/8
          + sp.Rational(3, 2)*((q**2/2 + q)*sp.log(q) - 5*q**2/4 + q + sp.Rational(1, 4))
          - 3*(q*sp.log(q) - q + 1)*z**2 + z**4)


def rank_one_field(Psi):            # RankExamples.rankOneField
    return (K.cross(grad(Psi)) + K)/q


def example(name, B, p, label, Psi, A, a_of_label, Psi0, curlB, hess_axis, lam_times_F):
    F = B.dot(B)
    # equilibrium and label
    zero(name + " div", div(B))
    zero(name + " force", *(curl(B).cross(B) - grad(p)))
    zero(name + " curl", *(curl(B) - curlB))
    zero(name + " tangent", B.dot(grad(label)))
    # regular action fields (AngularAction.lean) for rotation about e_z
    zero(name + " pairing", B.dot(K) - A)
    zero(name + " primitive", *(B.cross(K) - grad(Psi)))
    zero(name + " speed", *(grad(Psi) - a_of_label*grad(label)))
    zero(name + " decomposition", *(F*K - (A*B + a_of_label*grad(label).cross(B))))
    zero(name + " Ks", K.dot(grad(label)))
    zero(name + " KF", K.dot(grad(F)))
    zero(name + " bracket", *(jac(B)*K - jac(K)*B))      # lieBracket K B = DB K - DK B
    zero(name + " div K", div(K))
    # finite rotation: B(Q_v x) = Q_v B(x)
    Q = sp.Matrix([[sp.cos(v), -sp.sin(v), 0], [sp.sin(v), sp.cos(v), 0], [0, 0, 1]])
    Qx = Q*X3
    zero(name + " equivariance",
         *(B.subs({x: Qx[0], y: Qx[1], z: Qx[2]}, simultaneous=True) - Q*B))
    # axial data (AxialData.lean, CoreAction.lean) with F0 = A0 = 1
    T = B/sp.sqrt(F)
    kappa = jac(T)*T                                      # fieldCurvature
    zero(name + " axis is an orbit of B", *(B.subs(axis) - sp.Matrix([-sp.sin(t), sp.cos(t), 0])))
    zero(name + " F0", F.subs(axis) - 1)
    zero(name + " curvature", *(kappa.subs(axis) + eR))
    zero(name + " grad F", *(grad(F).subs(axis) - 2*kappa.subs(axis)))
    zero(name + " dp axis", *grad(p).subs(axis))
    zero(name + " generator", *((K - B).subs(axis)))
    zero(name + " value", sp.sympify(Psi).subs(axis) - Psi0)
    zero(name + " critical", *grad(Psi).subs(axis))
    H = sp.hessian(Psi, (x, y, z)).subs(axis) if Psi != 0 else sp.zeros(3, 3)
    H = H.applyfunc(sp.simplify)
    zero(name + " Hessian", *(H - hess_axis))
    # current coefficient and the estimates of 06
    lam = curl(B).dot(B)/F
    zero(name + " lambda", lam*F - lam_times_F)
    zero(name + " K lambda (defect zero)", K.dot(grad(lam)))
    zero(name + " d(B.K)", *grad(B.dot(K)))
    zero(name + " B lambda vs B F", grad(lam).dot(B) + lam_times_F*grad(F).dot(B)/F**2)
    # Hamiltonian projection (OrbitDisk.lean) in the product
    # X(v, z1, z2) = Q_v (1 + c z1, 0, c z2); check at v = 0, enough by equivariance
    pt = {x: 1 + c*w1, y: 0, z: c*w2}                    # w1, w2 play z1, z2 here
    Xv = K.subs(pt)                                       # d/dv X = K(X)
    X1 = sp.Matrix([c, 0, 0])
    X2 = sp.Matrix([0, 0, c])
    Y = (B/F).subs(pt)
    M = sp.Matrix.hstack(Xv, X1, X2)
    sol = M.LUsolve(Y)                                    # Y = DX (q, Z1, Z2)
    qd, Z1, Z2 = sol[0], sol[1], sol[2]
    j = (F.subs(pt))*Xv.dot(X1.cross(X2))                 # quotientDensity
    Hd = sp.sympify(Psi).subs(pt)                         # diskPrimitive
    zero(name + " hamiltonian", j*Z1 + sp.diff(Hd, w2), -j*Z2 + sp.diff(Hd, w1))
    zero(name + " q(0)", qd.subs({w1: 0, w2: 0}) - 1, Z1.subs({w1: 0, w2: 0}), Z2.subs({w1: 0, w2: 0}))
    print(name, "ok; axis Hessian rank", H.subs(t, 0).rank(),
          "; j at centre", sp.simplify(j.subs({w1: 0, w2: 0})), flush=True)
    return F, lam


P_R = eR*eR.T
P_z = ez*ez.T

# 41's two fillings with the actions of 03
F_res, lam_res = example("resonant", resonant, sp.Integer(0), s, sp.Integer(0), 1, 0, 0,
                         sp.zeros(3, 1), sp.zeros(3, 3), 0)
F_var, lam_var = example("varying", varying, -10*s, s, -s, 1, -1, 0,
                         sp.Matrix([10*y, -10*x, 0]), -(8*P_R + 2*P_z), -10)
# S6 rank-one controls, label Psi, a = 1, p = p0 - Psi
example("vertical", rank_one_field(vertical), -vertical, vertical, vertical, 1, 1, 0,
        K, P_z, 1)
example("radial", rank_one_field(radial), -radial, radial, radial, 1, 1, 0,
        K, P_R, 1)

# rank zero data for the resonant field (RankEstimates.HasZeroRankData): all six terms vanish
zero("resonant zero-rank terms", *(resonant/F_res - K), grad(F_res).dot(resonant), lam_res)
# identity transverse return: xi(t) = Q_t (1 + t M) w solves xi' = DB(gamma(t)) xi, gamma(t) = Q_t e_x
Qt = sp.Matrix([[sp.cos(t), -sp.sin(t), 0], [sp.sin(t), sp.cos(t), 0], [0, 0, 1]])
Mnil = sp.Matrix([[0, 0, 0], [-2, 0, 0], [0, 0, 0]])
w = sp.Matrix([w1, w2, w3])
xi = Qt*(sp.eye(3) + t*Mnil)*w
zero("resonant variational equation", *(sp.diff(xi, t) - jac(resonant).subs(axis)*xi))
zero("resonant return", *(xi.subs(t, 2*sp.pi) - w + 4*sp.pi*w1*resonant.subs({x: 1, y: 0, z: 0})))
zero("resonant start", *(xi.subs(t, 0) - w))

# core estimates for the varying field: dp = 10 dPsi
zero("varying dp", *(grad(-10*s) - 10*grad(-s)))

# 05 witness: label s^2, reversed action, Psi* = s + C, A* = -1, a*(u) = 1/(2 sqrt u)
u = sp.symbols("u", positive=True)
a_star = 1/(2*sp.sqrt(u))
S = sp.symbols("S", positive=True)                       # stands for s > 0 on U \ Gamma
zero("squared label speed", a_star.subs(u, S**2)*2*S - 1)     # a*(s^2) grad(s^2) = grad s
zero("psi' = a*", sp.diff(sp.sqrt(u) + C, u) - a_star)
zero("reversed primitive", *(varying.cross(-K) - grad(s + C)))
zero("reversed pairing", varying.dot(-K) + 1)
zero("reversed decomposition", *(F_var*(-K) - (-varying + grad(s).cross(varying))))
# strengths of the varying field at z = 0, q = 1 +- sqrt(s) (plan's nonconstancy test)
r = sp.symbols("r", positive=True)                       # r = sqrt(s), 0 < r < 1/2
for sign in (1, -1):
    zero("varying strengths", F_var.subs({x: sp.sqrt(1 + sign*r), y: 0, z: 0})
         - (16*r**2 + 1/(1 + sign*r)))

print("Passed", count, "exact identities.")
