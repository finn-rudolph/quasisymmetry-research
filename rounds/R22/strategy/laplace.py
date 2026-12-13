"""Internal algebra check, S6. Degree four of div v=0, sym(Dv) B=0.
Run at repository root with
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run S6 rounds/R22/strategy/laplace.py
"""
import sympy as S

x, y, z, K, a, b, c, d, cx, cy = S.symbols("x y z K a b c d cx cy")
X = S.Matrix([x, y])
M = S.Matrix([[a, b], [c, d]])
N = S.Matrix(2, 2, S.symbols("n:4"))
k = S.Matrix([K, 0])
C = S.Matrix([cx, cy])
P = M * X
t = P + z*k
t2 = S.Matrix(S.symbols("tx ty")) + z*N*X + z**2*C
sigma = a-d + S.I*(b+c)
Gamma = 2*cy + K*(b+c)
w = x+S.I*y
ell = S.Matrix([1, S.I])


def grad(h):
    return S.Matrix([h.diff(x), h.diff(y)])


def div(v):
    return v.jacobian(X).trace()


def lap(h):
    return h.diff(x, 2)+h.diff(y, 2)


def shear(v):
    J = v.jacobian(X)
    return J+J.T


def zero(h):
    assert S.cancel(S.expand(h)) == 0, S.factor(h)


def poisson(h):
    # Right inverse on cubics
    u = S.integrate(S.integrate(S.expand(h), x), x)
    u -= S.integrate(S.integrate(u.diff(y, 2), x), x)
    zero(lap(u)-h)
    return u


def check(name, H, U):
    L = grad(H).jacobian(X)
    E = shear(U)
    H1 = poisson(-div(E*P))
    W = U-z*grad(H)
    W1 = -z*(grad(H1)+E*P)+z**2*(L*P-E*k/2)+S.Rational(2,3)*z**3*L*k
    zero(lap(H))
    zero(div(W))
    zero(div(W1))
    for entry in W1.diff(z)+grad(H1)+shear(W)*t:
        zero(entry)
    h6z = t.dot(W.jacobian(X)*t)
    h6 = S.integrate(S.expand(h6z), z)
    R = S.expand(-lap(h6)-div(shear(W1)*t+shear(W)*t2)+h6z.diff(z))
    R2 = R.coeff(z, 2)
    R3 = R.coeff(z, 3)
    zero(R3+S.Rational(2,3)*K*S.trace(M.T*L).diff(x))
    if name == "stream":
        zero(R2-24*K*sigma*w**2)
    if name == "real":
        zero(R2+6*Gamma*x**2)
    if name == "longitudinal":
        conformal = {d:a, c:-b}
        zero((R2-S.trace((2*N-3*k*k.T).T*L)).subs(conformal))
        zero(lap(R2).subs(conformal))
        for entry in W:
            zero((lap(entry)+entry.diff(z, 2)).subs(conformal))
        print("longitudinal Delta_X R2 =", S.factor(lap(R2), extension=S.I))
        print("longitudinal R3 =", S.simplify(R3))
    else:
        print(name, "R2 =", S.simplify(R2))
    print(name, "PASS")


if __name__ == "__main__":
    check("real", S.Integer(0), S.Matrix([0, x**4]))
    check("stream", S.Integer(0), ell*w**4)
    f = sigma*(x-S.I*y)*w**4/(2*S.I*K)
    check("longitudinal", w**4, S.Matrix([f.diff(y), -f.diff(x)]))
    print("PASS. Coefficients are symbolic. Conjugate columns follow by reality.")
