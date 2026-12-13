"""Exact highest Cartesian slots in the corrected real trace, (E6).

x,y,t are ambient slots in the orthonormal frame N,L,T.  Keep both
harmonic signs separately and include the two real streams simultaneously.
The lift proportional to lambda*u has already dropped by (57).
"""
import sys

import sympy as sp


I = sp.I
x, y, t = sp.symbols("x y t", real=True)
p = sp.Matrix([x, y, t])
N, L, T = sp.eye(3).columnspace()
b, c, ct = sp.symbols("b c ct", real=True)
mn, ml, ln, ll, bx, by = sp.symbols("mn ml ln ll bx by", real=True)
M = sp.Matrix([[mn, ml, c/b], [ln, ll, 0], [bx, by, ct/b]])
hxx, hxy, hxt, hyy, hyt, htt = sp.symbols("hxx hxy hxt hyy hyt htt", real=True)
H = sp.Matrix([[hxx, hxy, hxt], [hxy, hyy, hyt], [hxt, hyt, htt]])
u, v, E, W, k, cp = sp.symbols("u v E W k cp")
# D_U transport uses K/A. The divergence row is algebraic. Arbitrary
# coefficients suffice for testing which inputs survive a trace.
ka = sp.Matrix(sp.symbols("ka0:3"))
du = sp.Matrix(sp.symbols("du0:3"))
dv = sp.Matrix(sp.symbols("dv0:3"))
total = 0


def zero(expr, name):
    global total
    terms = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    for value in terms:
        r = sp.expand(value)
        if r != 0:
            r = sp.cancel(r)
        if r != 0:
            print("FAIL", name, r, flush=True)
            sys.exit(1)
        total += 1


def lap(f):
    return sum(sp.diff(f, a, 2) for a in p)


def slot(f, j, q):
    # (j-q) fixed N slots, Taylor normalization j!.
    return sp.expand(f).coeff(x, j-q)*sp.factorial(j-q)/sp.factorial(j)


for j in (4, 5):
    for sign in (1, -1):
        e = N+sign*I*L
        zeta = e.dot(p)
        shear = e.dot(M*e)
        eb = T.dot(M*e)
        U = (u/c)*e*zeta**j+E*L*x**j
        V = ((v*e-(eb/c)*u*T)*zeta**j
             -(j*u/b)*e*t*zeta**(j-1)
             -k*E*N*x**j+L*(W*x**j+j*k*E*x**(j-1)*y)-by*E*T*x**j)
        scalar = u*zeta**j
        zero(b*U.diff(t), "longitudinal U slot")
        zero(b*V.diff(t)+sp.Matrix([scalar.diff(a) for a in p]), "longitudinal V slot")
        zero((c*N+ct*T).dot(U)-scalar, "pressure pairing")
        zero(T.dot(V)+(M*U).dot(T), "force pairing")
        zero(V.jacobian(p).trace(), "top divergence V")
        zero(U.jacobian(p).trace(), "top divergence U")
        zero(slot(lap(L.dot(U)), j, 2)-E, "ambient E trace")
        zero(slot(lap(L.dot(V)), j, 2)-W, "ambient W trace")
        # Principal derivative of the transport before applying the trace.
        # Differentiating the frame contractions acts on Delta U above.
        dU = M*U+V-scalar*ka-U.jacobian(p)*(M*p)
        dE = slot(lap(L.dot(dU)), j, 2)
        zero(dE-W-(ll-j*mn)*E+2*sign*I*shear*u/c, "D commutator and real stream")

        # Degree j-1 of the traced projections of the (j+1)-jet using
        # B.U=0, Delta(C.U)=-2 T_V, and div U equal to an algebraic row.
        tc = -lap((M*p).dot(U))/b
        tr = (M*V.jacobian(p)).trace()
        nc = (-2*tr-lap((H*p).dot(U))-ct*tc)/c
        div = lap(du.dot(U)+dv.dot(V))
        yE = slot(div-nc.diff(x)-tc.diff(t), j, 2)
        harmonic = sp.expand(yE).subs({E: 0, W: 0})
        lift = 2*ct*shear*u/(b*c**2)
        expected = 2*(shear*v+(e.dot(H*e)/c-2*eb/b)*u)/c
        zero(harmonic+lift-expected, "Y uncorrected harmonic")
        # Remove multiples of lambda*u and use (52) on the free pair.
        gamma = 2*(cp/(4*c)+e.dot(H*e)/c-2*eb/b)/c
        correction = gamma*slot(scalar.diff(y), j, 1)/(sign*I)
        zero(harmonic+lift-(2/c)*(shear*v-cp*u/(4*c))-correction,
             "Y correction divided by signed i*j")
        zero(gamma.subs({b: 1, c: 1, cp: 2, hxx: 3, hxy: 0, hyy: 0, bx: 1, by: 0})
             -3, "core value")
        # All terms on the two real streams are smooth with no shear inverse.
        real = sp.cancel(yE-harmonic)
        zero(real.diff(E, 2), "linear E")
        zero(real.diff(W, 2), "linear W")
        zero(real.diff(E, W), "no quadratic stream")
        zero(real.diff(u), "no harmonic u in remainder")
        zero(real.diff(v), "no harmonic v in remainder")
        den = sp.denom(real)
        if not den.free_symbols <= {b, c}:
            print("FAIL denominators", den)
            sys.exit(1)
        total += 1
        print("ok  Cartesian trace at degree", j, "sign", sign,
              "including both real inputs", flush=True)
print("PASS", total, "symbolic component checks")
