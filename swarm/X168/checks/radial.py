"""Check the radial pressure test using physical derivative matrices.

k is the symbol for -i*d_y. No reality restriction on it. The coefficient
calculation is for a general mode W and a general radial pitch Z. The check
of the corrected mode afterwards uses independent scalar A and delta.
"""
import sys

import sympy as sp


I = sp.I
rho, k, n = sp.symbols("rho k n")
Z = sp.Function("Z")(rho)
e1, e2, e3 = sp.eye(3).columnspace()
rot = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
zero = sp.zeros(3, 1)
B = e2/rho + Z*e3
mu = n+rho**2*Z*k
nu = 2*mu-n
disp = k**2*rho**2+nu**2-mu**4
H = 3*mu-2*n-mu**3-2*rho*mu.diff(rho)
checks = 0


def check(expression, name):
    global checks
    for item in list(expression) if isinstance(expression, sp.MatrixBase) else [expression]:
        residual = sp.expand(item)
        if residual != 0:
            residual = sp.cancel(residual)
        if residual != 0:
            print("FAIL", name, residual, flush=True)
            sys.exit(1)
        checks += 1


def grad(vector, mode=True):
    return sp.Matrix.hstack(vector.diff(rho), (rot*vector+(I*n*vector if mode else zero))/rho,
                             I*k*vector if mode else zero)


def scalar_grad(scalar):
    return sp.Matrix([sp.diff(scalar, rho), I*n*scalar/rho, I*k*scalar])


def scaled_strain(W):
    G = grad(W)
    return rho**2*(G+G.T)*B


M = grad(B, False)
C = M*B
Dm = (rot*M-M*rot)/rho**2
lapB = B.diff(rho, 2)+B.diff(rho)/rho+rot**2*B/rho**2
check(Dm-grad(C, False)+M**2, "magnetic derivative of the matrix")

# Start from a general departure W, without any strain or volume conditions.
a, b, c = [sp.Function(name)(rho) for name in ("a", "b", "c")]
W = a*e1+b*e2+c*e3
V = grad(W)*B-M*W
u = C.dot(W)
L = grad(V)*B+M*V+scalar_grad(u)
J = rho*grad(W).trace()
algebraic = sp.Matrix([-mu**2*a-I*nu*b+I*k*rho*c,
                       -mu**2*b+I*nu*a, -mu**2*c-I*k*rho*a])
check(rho**4*L+J*e1-algebraic, "force after divergence elimination")
check(scaled_strain(W)-sp.Matrix([
    rho*b.diff(rho)-b+I*mu*a+rho**2*Z*c.diff(rho),
    2*a+I*(n+mu)*b+I*n*rho*Z*c, I*(rho*k*b+nu*c)]), "three strain components")
check(grad(V).trace()-I*mu/rho**2*(J/rho), "divergence transport")
lapu = grad(scalar_grad(u)).trace()
e = lapu+2*(M*grad(V)).trace()
check(e-grad(L).trace()+(I*mu/rho**2)**2*J/rho, "pressure trace")
d = B.dot(scalar_grad(u))
E1 = (Dm*grad(V)-M*(grad(M*V)+grad(V)*M)).trace()
e5 = (grad(scalar_grad(d)).trace()-4*(M*grad(scalar_grad(u))).trace()
      -lapB.dot(scalar_grad(u))+2*E1)
TL = (M*grad(L)).trace()
check(e5-I*mu/rho**2*e+2*TL, "pressure row five")
check(TL+(L[1].diff(rho)+(I*n*L[0]-L[1])/rho)/rho**2
      -I*k*Z.diff(rho)*L[0], "source trace")
print("ok  general strain, force and two Cartesian pressure rows", flush=True)

# No k inverse in the triangular variables. t and both errors are free.
t, p, v = [sp.Function(name)(rho) for name in ("t", "p", "v")]
Wt = sp.Matrix([I*mu**2*t+p, -nu*t-2*rho*Z*v, rho*k*t+v])
T = scaled_strain(Wt)
D0 = rho*grad(Wt).trace()
check(n*t+Wt[1]+2*rho*Z*Wt[2], "change of variable")
check(T[1]-2*p+I*(n+2*mu)*rho*Z*v, "phi strain")
check(T[2]-I*n*v, "vertical strain")
check(T[0]+rho*mu*t.diff(rho)-H*t-I*mu*p+rho**2*Z*v.diff(rho)
      +2*rho**2*Z.diff(rho)*v, "radial strain")
check(D0+I*mu*T[0]-I*disp*t-rho*p.diff(rho)-(1-mu**2)*p
      -I*rho*(k-2*n*Z-2*rho*mu*Z.diff(rho))*v+I*mu*rho**2*Z*v.diff(rho),
      "dispersion identity")
force_t = algebraic.subs({a: Wt[0], b: Wt[1], c: Wt[2]})
check(force_t-sp.Matrix([
    I*disp*t-mu**2*p+I*rho*(k+2*nu*Z)*v,
    I*nu*p+2*mu**2*rho*Z*v, -I*k*rho*p-mu**2*v]), "algebraic force on t,p,v")
check(I*nu*(I*mu*rho*Z)+2*mu**2*rho*Z-n*mu*rho*Z,
      "second radial elimination")
print("ok  polynomial change of variables without dividing by k or mu", flush=True)

# Abstract radial differentiation, treating b,h as general functions.
b0, h0, poly = [sp.Function(name)(rho) for name in ("b0", "h0", "poly")]
F = b0*t.diff(rho)-h0*t
H2 = b0*h0.diff(rho)+(h0-b0.diff(rho))*h0
check(b0*poly.diff(rho)*t-b0*(poly*t).diff(rho)+h0*poly*t+poly*F, "first dispersion")
check(b0**2*t.diff(rho, 2)-H2*t-b0*F.diff(rho)-(h0-b0.diff(rho))*F, "second radial t")
check(b0**2*poly.diff(rho, 2)*t-b0**2*(poly*t).diff(rho, 2)
    +2*h0*b0*poly.diff(rho)*t+2*b0*poly.diff(rho)*F
    +poly*(b0*F.diff(rho)+(h0-b0.diff(rho))*F)+H2*poly*t, "second dispersion")
bpoly = rho*mu**2
hpoly = mu*H
check(sp.degree(disp, k)-4, "dispersion degree")
check(sp.degree(bpoly*disp.diff(rho), k)-6, "first dispersion degree")
check(sp.degree(bpoly**2*disp.diff(rho, 2), k)-8, "second dispersion degree")
check(sp.degree(hpoly, k)-4, "h degree")
check(sp.degree(H2.subs({b0: bpoly, h0: hpoly}).doit(), k)-8, "H2 degree")
print("ok  two radial products, degrees 4,6,8 and H2 degree 8", flush=True)

# Derivatives at the support, with arbitrary pitch before any root conditions.
G = mu**3-2*mu+n
R = rho**2*Z
check(disp.diff(rho)-2*k**2*rho+4*G*k*R.diff(rho), "first dispersion derivative")
check(disp.diff(rho, 2)-2*k**2+4*G*k*R.diff(rho, 2)
      +4*(3*mu**2-2)*k**2*R.diff(rho)**2, "second dispersion derivative")
check(disp.subs(k, -n/(rho**2*Z))-n**2*(1+1/(rho**2*Z**2)), "mu guard")
print("ok  pitch stationarity and guard at mu=0", flush=True)

# Improved high-gradient mode: exact volume, zero radial component of force.
A, delta = [sp.Function(name)(rho) for name in ("A", "delta")]
Wc = sp.Matrix([I*mu**2*A/(k*rho), -nu*A/(k*rho)-rho*Z*delta, A+delta])
Rc = algebraic.subs({a: Wc[0], b: Wc[1], c: Wc[2]})
check(Rc-sp.Matrix([I*disp*A/(k*rho)+I*rho*(k+nu*Z)*delta,
                    mu**2*rho*Z*delta, -mu**2*delta]), "corrected algebraic force")
Tc = scaled_strain(Wc)
rate = -2*mu.diff(rho)/mu+(2*nu-mu**3)/(mu*rho)
dA = rate*A-2*Z*disp*A/(rho*mu*(k+nu*Z))
shift = -disp*A/(k*rho**2*(k+nu*Z))
check(Rc[0].subs(delta, shift), "corrected radial force")
check(grad(Wc).trace().subs(A.diff(rho), dA).subs(delta, shift), "exact divergence")
check((Tc-sp.Matrix([-R.diff(rho)*delta, -I*mu*rho*Z*delta, I*mu*delta]))
      .subs(A.diff(rho), dA).subs(delta, shift), "corrected strain")
check(Tc.dot(B), "corrected strain annihilates B twice")
Lc = sp.Matrix([0, Rc[1], Rc[2]])/rho**4
check(grad(Lc).trace()+I*mu**2*(k-n*Z)*delta/rho**4, "new pressure trace")
check((M*grad(Lc)).trace()+(Lc[1].diff(rho)-Lc[1]/rho)/rho**2, "new pressure row five")
print("ok  corrected mode keeps the first radial trace but fails the next pressure row")
print("PASS", checks, "exact symbolic checks")
