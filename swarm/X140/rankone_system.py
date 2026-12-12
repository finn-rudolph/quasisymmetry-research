"""Derive and verify the first differential constraint for the nonzero mixed branch."""
import sys
import sympy as s

u, m, x, y, S, a = state = s.symbols('u m x y S a')
b, al, c, d, g, h0, k0 = constants = s.symbols('b al c d g h0 k0')
r = x*x+y*y
w = 1/u
E = r+w/4
j = (m*m+u*u)/2
h = (S-w*y/2)/r
dx = (2*y-h)*y-w/4+b*w*m*x/(2*r)
dy = (h-2*y)*x+b*w*m*y/(2*r)
dm = 2*u*y+al
du = -2*u*x
dS = a+3*b*(m*w*y-x)
da = w*(c-d*m-g*j-b*(u*r/2+al*y))
motion = [du, dm, dx, dy, dS, da]
dn = h0-6*b*m*m-u*u*(4*S+8*E*y+2*b)
n = s.Symbol('n')


def D(f):
    return sum(s.diff(f, q)*v for q, v in zip(state,motion)) + s.diff(f,n)*dn


p, q = dx-2*y*y, dy+2*x*y
H = s.cancel(2*E*E+w*w/16-p*p-q*q)
P = k0+3*c*m-3*d*m*m/2-g*m**3/2
B = s.cancel(u*(u*D(H)+du*H-2*u*y*a)-P+(d+g*m)*u*u/2
             +b*(-13*m/8+2*m*u*r+2*u*m*dx+2*u*u*dy+3*al*u*x))


def constraint():
    return s.cancel(D(B)+3*b*dn/4)


def check(label, expr):
    val = s.cancel(expr)
    if val != 0:
        raise ArithmeticError(f'{label}: {val}')
    print('PASS', label, flush=True)


def main():
    print('SymPy', s.__version__)
    check('energy', D(E)-b*w*m)
    check('moment', x*q-y*p+w*y/4-S)
    check('H', H-(2*E**2-h*S+b*w*w*m*(x-b*m)/(4*r)))
    # G2=4b XY, G3=A3 X^3+B3 X^2Y+C3 XY^2+D3 Y^3.
    A3, B3, C3, D3 = -8*k0/3, 16*b-8*c, 4*d, 4*g/3
    # X curvature Hessian and the remaining second derivative of Y.
    D11 = 3*w+r-p
    t11 = w*(n-13*m/2-u*u*q)+m*D11
    # m-subtracted Y, evaluated in the Frenet frame at binormal coordinate 0.
    # B^b_2 = (k C_2)11/(2k) - 2ky.
    c211 = D(q)+2*y*(r+p-w)+2*b
    left = w*D(u*(t11-m*D11))/2-4*y+2*u*y*D11+u*c211/2
    # P0 = coefficient of X^3 of Psi
    P0 = (h0-13*al/2)/6
    right = -u*y*D11-4*y+w*(3*P0-3*b*m*m)
    check('n transport', left-right)
    # Use the formulas tested from traces in check_moments.py.
    jlap = -4*D(dS)+8*D(y*D(E))-8*b*dx+6*w*b
    jform = w*(2*B3+4*m*C3+12*j*D3)-16*q*D(E)+4*b*(-2*w+2*r+4*p)
    check('binormal equation', jlap*4-jform)
    T = u*H-m*dS
    comp = D(21*E-4*T-u*(8*x*D(E)+2*D(b*w*m)+8*b*y)-8*m*y*D(E)+8*m*x*b)
    comp += al*(-4*dS+8*y*D(E)-8*x*b)
    nform = w*(6*A3+4*m*B3+4*j*C3)+4*b*(3*t11+m*(9*w+3*r-5*p)-(u-4*m*m*w)*q)
    check('normal equation', (comp*4-nform)*u/16 + B + 3*b*n/4)
    print('B denominator', s.factor(B.as_numer_denom()[1]))
    R = constraint()
    print('constraint denominator', s.factor(R.as_numer_denom()[1]))
    print('coefficients of B by degree in a, S, m')
    for mon, cf in s.Poly(B,a,S,m).terms():
        print(mon, s.factor(cf))
    print('coefficients of constraint by degree in a, S, m')
    for mon, cf in s.Poly(R,a,S,m).terms():
        print(mon, s.factor(cf))
    print('All checks passed.')


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:', exc, file=sys.stderr)
        sys.exit(3)
