"""R5, K = 2, case A (d = 2, e = 1, Z1 = H2 = 0): the explicit family left by (E1), (E2) and the top Newton modes,

    zeta    = conj(Phi)/conj(kap)^2 w^-2 + A1 w^-1 - Phi,        Phi = Phi(P), kap = kap(psi), A1 = A1(psi)
    zetabar = Phi/kap^2 w^2 + conj(A1) w - conj(Phi)
    z       = H0(psi) + (Phi/kap) w + conj(Phi/kap) w^-1,

in the coordinates (psi, theta, P), T := P_t(psi, P).  Remaining equations (exact):
    (a) T det(X_psi, X_theta, X_P) = 1          (unit Jacobian)
    (b) d_P (T X_P) = X_psi x X_theta           (Newton: X_tt = grad P)
Prints the coefficient (in w) equations of (a), (b).  Conjugates are independent symbols (suffix b).
"""
import sympy as sp

w, P, psi = sp.symbols('w P psi')
I = sp.I
Phi, Phib = sp.Function('Phi')(P), sp.Function('Phib')(P)
kap, kapb = sp.Function('kap')(psi), sp.Function('kapb')(psi)
A1, A1b = sp.Function('A1')(psi), sp.Function('A1b')(psi)
H0 = sp.Function('H0')(psi)
T = sp.Function('T')(psi, P)

ze = Phib/kapb**2/w**2 + A1/w - Phi
zb = Phi/kap**2*w**2 + A1b*w - Phib
zz = H0 + Phi/kap*w + Phib/kapb/w
X = (ze, zb, zz)

def D(f):
    return w*sp.diff(f, w)

def cross(U, V):
    return (I*(U[2]*V[0] - U[0]*V[2]), -I*(U[2]*V[1] - U[1]*V[2]), (U[1]*V[0] - U[0]*V[1])/(2*I))

def dot(U, V):
    return (U[0]*V[1] + U[1]*V[0])/2 + U[2]*V[2]

Xth = tuple(I*D(f) for f in X)
Xps = tuple(sp.diff(f, psi) for f in X)
XP = tuple(sp.diff(f, P) for f in X)

def coeffs(expr):
    e = sp.expand(sp.together(sp.expand(expr))*w**8)
    num, den = sp.fraction(sp.together(e))
    p = sp.Poly(sp.expand(num), w)
    return {m[0] - 8: sp.factor(c/den) for m, c in zip(p.monoms(), p.coeffs())}

if __name__ == '__main__':
    jac = T*dot(Xps, cross(Xth, XP)) - 1
    print('== (a) Jacobian')
    for m, c in sorted(coeffs(jac).items(), reverse=True):
        print(f'  [{m}]', c)
    cr = cross(Xps, Xth)
    names = ('zeta', 'zetabar', 'z')
    for i in range(3):
        res = sp.diff(T*XP[i], P) - cr[i]
        print(f'== (b) {names[i]}')
        for m, c in sorted(coeffs(res).items(), reverse=True):
            print(f'  [{m}]', c)
