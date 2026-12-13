"""Exact symbolic checks of the order-three and order-four projections.

The test is local algebra, not a verification of the PDE estimates.  Complex
signs are treated separately.  No angular mode or value of a background
coefficient is sampled.
"""
import sys

import sympy as sp

I = sp.I
x, y = sp.symbols("x y", real=True)
a, beta, delta, eps, rt, c, qn, gl, E, W = sp.symbols(
    "a beta delta eps R c Q_N G_L E W", real=True)
k = beta+rt
z, zb = x+I*y, x-I*y
lam = a-eps+I*(beta+delta)
lm = sp.conjugate(lam)
total = 0


def zero(expr, tag):
    global total
    residue = sp.expand(expr)
    if residue != 0:
        print("FAIL", tag, residue, flush=True)
        sys.exit(1)
    total += 1


def lap(p):
    return sp.diff(p, x, 2)+sp.diff(p, y, 2)


def shear(p):
    return (a*sp.diff(p, x, 2)+(beta+delta)*sp.diff(p, x, y)
            +eps*sp.diff(p, y, 2))


def curl_pair(v, w):
    return sp.diff(w, x)-sp.diff(v, y)


def braces(v, w):
    return (a*sp.diff(v, x)+beta*sp.diff(w, x)
            +delta*sp.diff(v, y)+eps*sp.diff(w, y))


def row52(v, w, zcomp=0):
    # On the columns with u=0 and p2=0.
    return (gl*lap(zcomp)+qn*lap(v)+2*c*rt*lap(w)
            +2*c*sp.diff(braces(v, w), x)-6*c*shear(v+k*zcomp))


def project(p, degree, dz, dy):
    # Normalized on (x+i*y)^degree.
    assert dz+dy == degree
    for _ in range(dz):
        p = (sp.diff(p, x)-I*sp.diff(p, y))/2
    return sp.expand(sp.diff(p, y, dy)/(sp.factorial(degree)*I**dy))


def pi1(p):
    return project(p, 1, 1, 0)


def pi2(p):
    return project(p, 2, 1, 1)


def pi3(p):
    return project(p, 3, 2, 1)


for n, projector in enumerate([pi1, pi2, pi3], start=1):
    zero(projector(z**n)-1, "normalization")
    zero(projector(zb**n), "kill negative pure")
for projector, n in [(pi2, 2), (pi3, 3)]:
    zero(projector(x**n), "kill real pure")
zero(pi3(z*zb**2), "kill negative width one")

for j in (3, 4, 5):
    for sign, l, L in [(1, z, lam), (-1, zb, lm)]:
        v, w = l**j, sign*I*l**j
        zero(curl_pair(v, w), "curl kills pure pair")
        zero(sp.diff(v, x)+sp.diff(w, y), "divergence of pure pair")
        zero(row52(v, w)+4*c*L*j*(j-1)*l**(j-2), "harmonic coefficient in 52")
        zero(braces(v, w)-L*j*l**(j-1), "braces kill to first order in shear")
        zero(shear(sign*I*l**j/c)-sign*I*L*j*(j-1)*l**(j-2)/c,
             "commutator trace factor in E6")
        other = sp.conjugate(l)
        vh = j*other*l**(j-1)/c
        wh = sign*I*(vh+2*l**j/c)
        zero(sp.diff(vh, x)+sp.diff(wh, y), "lift divergence")
        zero(c*lap(vh)-4*j*(j-1)*l**(j-2), "lift trace")
    stream = row52(-k*E*x**j, W*x**j+j*k*E*x**(j-1)*y, E*x**j)
    r = gl-k*qn+2*c*k*(eps-a)
    expected = j*(j-1)*((2*c*k*W+r*E)*x**(j-2)
                         +2*c*k**2*(j-2)*E*x**(j-3)*y)
    zero(stream-expected, "both real columns")
    if j == 4:
        zero(lap(stream)-24*(2*c*k*W+r*E), "trace detects first real column at four")
        zero(pi2(stream)-48*c*k**2*E*pi2(x*y), "remaining real column at four")
    if j == 5:
        zero(sp.diff(lap(stream), y)-240*c*k**2*E, "second real column at five")
    E5 = sp.diff(lap(E*x**j), x, j-2)/sp.factorial(j)
    W5 = sp.diff(lap(W*x**j+j*k*E*x**(j-1)*y), x, j-2)/sp.factorial(j)
    zero(E5-E, "E trace")
    zero(W5-W, "W trace")
    if j >= 4:
        column = sp.diff(lap(W*x**j+j*k*E*x**(j-1)*y), x, j-3, y, 1)
        zero(column/sp.factorial(j-1)-j*k*E, "Y W[j-1] picks j k E[j]")
print("ok  harmonic and both real columns in degrees 3, 4, 5", flush=True)

# The negative free lift of u_4 is multiplied a second time by its own shear.
vh = 4*z*zb**3/c
wh = -I*(vh+2*zb**4/c)
zero(pi2(row52(vh, wh))+4*4*3*2*lm*pi2(z*zb), "negative lift in 52")
zero(pi3(sp.diff(vh, x)), "negative lift invisible in gradient X")
zero(pi3(sp.diff(vh, y)), "negative lift invisible in gradient Y")
zero(pi3(3*z*zb**2/c), "negative cubic lift invisible in psi")

# Inverting Delta on a pure negative quadratic and the gradient moving slots
# cannot create a width-two negative output in the cubic projection.
part = z*zb**3/12
zero(lap(part)-zb**2, "negative particular solution")
for d in (x, y):
    zero(pi3(sp.diff(part, d)), "particular gradient")
    for h in (x, y):
        zero(pi3(h*sp.diff(zb**3, d)), "moving slots on the pure pair")
for n in (4, 5):
    for L, sign in ((z, 1), (zb, -1)):
        # An arbitrary harmonic top coefficient in Y E can be removed by
        # a functional on u[n-1], and D on that functional is lower.
        val = sp.diff(L**n, y)
        zero(val/(sign*I*n)-L**(n-1), "trace correction")
print("ok  cubic projector, both lifts, moving slots and Y correction", flush=True)

# Rotate the plane symbol through first order and vary all four entries.
t, h1, h2 = sp.symbols("t h1 h2", real=True)
ax, ay, bx, by, dx, dy, ex, ey, cx, cy = sp.symbols(
    "a_x a_y b_x b_y d_x d_y e_x e_y c_x c_y", real=True)
h = h1*x+h2*y
xv, yv = 1-I*t*h, -I-t*h
aa = a+t*(ax*x+ay*y)
bb = beta+t*(bx*x+by*y)
dd = delta+t*(dx*x+dy*y)
ee = eps+t*(ex*x+ey*y)
cc = c+t*(cx*x+cy*y)
Q = aa*xv**2+(bb+dd)*xv*yv+ee*yv**2
curlterm = (aa-I*bb)*xv+(dd-I*ee)*yv
Lminus = aa-ee-I*(bb+dd)
symbol52 = 2*cc*xv*curlterm-6*cc*Q+(qn-2*I*c*rt)*(xv**2+yv**2)
symbol53 = 4*cc*xv*Q
zero(symbol52+4*cc*xv**2*Lminus, "projected symbol of 52")
zero(symbol53-4*cc*xv**3*Lminus, "projected symbol of 53")
elam = ax-ex+I*(bx+dx)+I*(ay-ey+I*(by+dy))
expected = 4*(c*sp.conjugate(elam)/2+lm*pi1(cx*x+cy*y-3*I*c*h))
zero(pi1(sp.diff(symbol53, t).subs(t, 0))-expected, "opposite derivative uses conjugate e lambda")
zero(pi1(4*c*sp.diff(shear(z**4), x))-4*c*4*3*2*lam, "53 diagonal at four")
zero(pi1(4*c*sp.diff(shear(zb**4), x)), "53 kills opposite free harmonic")
print("ok  first variation of projected symbol and signed Wirtinger derivative", flush=True)

# Check both substitutions and the cancellation H_* wedge H_* in G13.
L, A, At, B, b, bt, p, pc, R0, R1 = sp.symbols("L A At B b bt psi psibar R0 R1")
pe, al, th, tt, R2 = (sp.Matrix(sp.symbols(k+"0:3")) for k in ["e", "al", "th", "tt", "r"])
up = (A*p+At*pc+R0)/L
vp = (B*up+b*p+bt*pc+R1)/L
grad = 4*(pe*vp-al*up)+th*p+tt*pc+R2
H = 4*(B*pe-L*al)
omega = A*H+4*L*b*pe+L**2*th
nu = At*H+4*L*bt*pe+L**2*tt
rest = H*R0+4*L*pe*R1+L**2*R2
for u in L**2*grad-omega*p-nu*pc-rest:
    zero(u, "gradient elimination")
for u in omega.cross(rest):
    zero(u.subs(L, 0), "wedge order zero")
    zero(sp.diff(u, L).subs(L, 0), "wedge order one")
f, g, r = (sp.Matrix(sp.symbols(k+"0:3")) for k in ["f", "g", "res"])
# d of L^2 d psi=omega psi+res.  f=dL, g=domega encoded as vectors.
j = sp.Matrix(sp.symbols("ds0:3"))
dpsi = (omega*p+r)/L**2
left = L**2*(2*L*f.cross(dpsi)-g*p+omega.cross(dpsi)-j)
right = (2*L*f.cross(omega)-L**2*g)*p-(L**2*j-omega.cross(r)-2*L*f.cross(r))
for u in left-right:
    zero(u, "exterior derivative signs")
print("ok  gradient elimination, exact double wedge factor and exterior derivative signs")
print("PASS", total, "symbolic checks")
