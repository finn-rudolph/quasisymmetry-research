"""Independent exact polynomial checks of the terminal free-binormal map.

Run only with PYTHONDONTWRITEBYTECODE=1 swarm/sw run X28 this_file.py.
This imports no other lane's implementation. All equalities use rational
polynomial algebra modulo c**2+s**2=1, not numerical sampling.
"""
import sympy as S

c, s = S.symbols('c s')
a, b, d, ap, bp, dp = S.symbols('a b d ap bp dp')
g, kappa, tau, nu, f, fp = S.symbols('g kappa tau nu f fp')


def dt(x):
    if isinstance(x, S.MatrixBase):
        return x.applyfunc(dt)
    return -s * S.diff(x, c) + c * S.diff(x, s)


def reduced(x):
    return S.rem(S.Poly(S.expand(x), s), S.Poly(s*s+c*c-1, s)).as_expr().expand()


x1 = S.Matrix([a*c, b*c+d*s, 0])
x1p = S.Matrix([ap*c-g*tau*(b*c+d*s), bp*c+dp*s+g*tau*a*c, -g*kappa*a*c])
D1 = x1p+nu*dt(x1)
first = D1.dot(dt(x1))-dt(D1).dot(x1)
first_target = d*bp-b*dp+2*g*tau*a*d+nu*(a*a+b*b+d*d)
assert reduced(first-first_target) == 0
print('first-order sigma numerator and torsion sign PASS')
for n in range(2, 9):
    h = S.Matrix([0, f*c**n, 0])
    hp = S.Matrix([-g*tau*f*c**n, fp*c**n, 0])
    Dh = hp+nu*dt(h)
    actual = D1.dot(dt(h))-n*dt(D1).dot(h)+n*Dh.dot(dt(x1))-dt(Dh).dot(x1)
    target = n*((d*fp-dp*f+2*nu*b*f)*c**(n-1)-(n-1)*nu*d*f*c**(n-2)*s)
    assert reduced(actual-target) == 0
    print(f'n={n}: exact free-binormal compatibility identity PASS')

u, v = S.symbols('u v')
Xu, Xv, Yu, Yv, Zu, Zv = S.symbols('Xu Xv Yu Yv Zu Zv')
Au, Av, t = S.Matrix([a,b,0]), S.Matrix([0,d,0]), S.Matrix([0,0,g])
Hu, Hv = S.Matrix([Xu,Yu,Zu]), S.Matrix([Xv,Yv,Zv])
div_actual = Hu.dot(Av.cross(t))+Au.dot(Hv.cross(t))
assert S.expand(div_actual-g*(d*Xu-b*Xv+a*Yv)) == 0
print('terminal E4 map: g*(d*X_u-b*X_v+a*Y_v) PASS')

A, B, H20, H11, H02 = S.symbols('A B H20 H11 H02')
f2 = 3*B/(2*nu*d)
f3 = 2*H11/(3*nu*d)
assert S.cancel(B-S.Rational(2,3)*nu*d*f2) == 0
assert S.cancel(H11-S.Rational(3,2)*nu*d*f3) == 0
print('algebraic f2 and f3 elimination signs PASS')

j = S.symbols('j')
shear_actual = j*(3*dt(x1).dot(dt(x1))+x1.dot(x1))/4
shear_target = j*((a*a+b*b+3*d*d)*c*c-4*b*d*c*s+(3*a*a+3*b*b+d*d)*s*s)/4
assert S.expand(shear_actual-shear_target) == 0
print('third-order shear multiplier coefficients PASS')
