"""Exact cylindrical point test for X168. Symbolic n,k,m and unconstrained m'."""

import sys

import sympy as sy

r, m, n, k, mp, mpp = sy.symbols("rho m n k mprime msecond")
I = sy.I
vec = sy.Matrix
dispersion = k**2 * r**2 + (2 * m - n)**2 - m**4
rate = -2 * mp / m + (2 * (2 * m - n) - m**3) / (m * r)
checks = 0


def check(name, expression):
    global checks
    terms = list(expression) if isinstance(expression, sy.MatrixBase) else [expression]
    for term in terms:
        residual = sy.cancel(term)
        if residual != 0:
            print("FAIL", name, sy.factor(residual), flush=True)
            sys.exit(1)
    checks += 1
    print("ok", name, flush=True)


def radial(f, mode=False):
    # On a mode the scalar factor c(r) exp(i(n phi+k z)) has been taken out.
    return (sy.diff(f, r) + mp * sy.diff(f, m) + mpp * sy.diff(f, mp)
            + (rate * f if mode else 0))


def gradient(v, mode=False):
    # Rows are physical cylindrical components, columns are derivative slots.
    phi = vec([-v[1], v[0], 0]) + (I*n*v if mode else sy.zeros(3, 1))
    axial = I*k*v if mode else sy.zeros(3, 1)
    return vec.hstack(v.applyfunc(lambda f: radial(f, mode)), phi / r, axial)


def grad(f, mode=False):
    return vec([radial(f, mode), I*n*f/r if mode else 0, I*k*f if mode else 0])


def curl(v, mode=False):
    a = gradient(v, mode)
    return vec([a[2, 1] - a[1, 2], a[0, 2] - a[2, 0], a[1, 0] - a[0, 1]])


def div(v, mode=False):
    return gradient(v, mode).trace()


vertical = (m - n) / (k*r**2)
B = vec([0, 1/r, vertical])
K = vec([0, r, 0])
M = gradient(B)
p = -vertical**2/2
F = B.dot(B)
H = sy.cancel(p + F/2)
A = K.dot(B)
check("background solenoidal, commuting", vec([div(B), div(K), *(gradient(K)*B-M*K)]))
check("background MHD", curl(B).cross(B)-grad(p))
check("background total pressure and pairing", vec([H-1/(2*r**2), A-1]))
check("critical orbit, cross-form", vec([B.dot(grad(H)), *(B.cross(K) - vec([-r*vertical, 0, 0]))]))
N = vec([-1, 0, 0])
L0 = B.cross(N)
check("b times shear", N.dot(M*N))
check("b times shear, second diagonal", L0.dot(M*L0))
check("b times shear, imaginary part", N.dot(M*L0) + L0.dot(M*N) + mp/(k*r**3))
W = vec([I*m**2/(k*r), -(2*m-n)/(k*r), 1])
DW = gradient(W, True)
V = (DW*B-M*W).applyfunc(sy.cancel)
theta = W.dot(B)
U = W-theta*K/A
u = sy.cancel(U.dot(grad(H)))
check("strain system for arbitrary m(r)", (DW+DW.T)*B)
check("mode divergence equals i*dispersion/(k*rho^2)", div(W, True)-I*dispersion/(k*r**2))
check("toroidal mode number", DW*K-gradient(K)*W-I*n*W)
check("theta transport", B.dot(grad(theta, True))-u)
check("gradient-current identity", V+grad(theta, True)-W.cross(curl(B)))
check("U,V algebraic rows", vec([B.dot(U), B.dot(V)+U.dot(grad(F))/2]))
check("U variation transport", gradient(U, True)*B-M*U-V+(u/A)*K)
check("V force transport", gradient(V, True)*B+M*V+grad(u, True))
check("U divergence modulo dispersion", A*div(U, True)-K.dot(V)-U.dot(grad(A))-A*div(W, True))
check("V divergence modulo dispersion", div(V, True)-I*m/r**2*div(W, True))
eps, w = sy.symbols("eps w")
check("scaled polynomial at k=n^2", dispersion.subs({k:n**2,m:n*w})/n**4 -
      (r**2 - w**4+(2*w-1)**2/n**2))
check("implicit root, coefficient at r=1",
      sy.expand((1+eps/4)**4 - 1-eps*(1+eps/2)**2).coeff(eps,1))
check("radial derivative from implicit rule",
      radial(dispersion).subs(mp, k**2*r/(2*(m**3-2*m+n))))
print("PASS", checks, "exact identities.  No small-denominator limit was used.")
