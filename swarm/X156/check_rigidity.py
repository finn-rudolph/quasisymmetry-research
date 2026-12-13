"""Exact internal algebra checks for rigidity.md. No parameter samples."""

import sys
import traceback

import sympy as s

i = s.I
w, x, y, h, m = s.symbols("w x y h m")
g, lam, C, alpha, beta = s.symbols("g lambda C alpha beta")
p0, p1, p2, p3 = s.symbols("p0 p1 p2 p3")
sigma, mu = -4*lam-8*C, -8*C
nu = 1/w
r = x*x+y*y
E = r+w/4
P = p0+3*p1*m+3*p2*m**2+p3*m**3
Phi = w*(p1+2*p2*m+p3*(m*m+nu**2))-alpha
T_rhs = w*(p0+2*p1*m+p2*(m*m+nu**2))-beta
Xi = w*P+P.diff(m, 2)/(6*w)-beta-alpha*m
R = s.cancel(w*Xi/2)
D = r*h+E*y+lam*r/2
S = r*h+w*y/2
G = g-(h+lam)*S
L = -x*(G+C*w*(h-2*y)/2)-R
base = {w: 2*w*x, x: (2*y-h)*y-w/4, y: (h-2*y)*x, m: 2*y/w}


def check(name, *residuals):
    for expression in residuals:
        diff = s.cancel(expression)
        if diff != 0:
            raise ValueError(f"{name} gave {diff}")
    print("OK", name, flush=True)


def diff(flow, expr):
    return sum(speed*expr.diff(z) for z, speed in flow.items())


def chart():
    h1, h2 = s.symbols("h1 h2")
    flow = {**base, h: h1, h1: h2}

    def prime(f):
        return diff(flow, f)

    N = prime(w)
    Y = 2*w*y
    a = r*h1
    T = nu*G-C*y-m*a
    check("energy, S, a, G from the frame",
          prime(E), x*prime(y)-y*prime(x)+(E+r)*y-S, prime(S)-a,
          g+w*w/16-(prime(x)-2*y*y)**2-(prime(y)+2*x*y)**2-lam*S-G)
    check("(3) and (4) with arbitrary means",
          T_rhs+m*Phi-Xi,
          Phi-w*P.diff(m)/3-p3/w+alpha,
          w*(prime(T)+m*prime(a)-Xi)/2-(L-D*h1))

    def dot(f):
        return s.cancel(-4*prime(f)/N)

    zeta = m-i/w
    e = dot(zeta)
    Y1 = dot(Y)
    A = -i*N*r*dot(Y1)
    J = 16*g+A+Y1*(Y-r*Y1)+sigma*(Y-r*Y1)+mu*r*Y1
    W = (w*P+2*i*P.diff(m)/3-beta-alpha*m).subs(m, zeta)
    check("chart speeds and cubic translation",
          N*N+Y*Y-4*w*w*r, Y1+4*h, dot(r)-1,
          e+4*(Y/N+i)/w**2, W-T_rhs-zeta*Phi)
    check("chart (7)-(8) with free h jets",
          A+16*i*a, J-16*(G-C*Y/2-i*a), dot(A)-64*i*prime(a)/N,
          dot(J/w)+64*(prime(T)+zeta*prime(a))/N-i*e*A)
    # Check the differentiated moment combination before imposing the flow.
    check("all coefficients of (17)",
          prime(Xi/w)-3*prime(m)*Phi/w
          -(2*alpha/w-2*p3/w**2)*prime(m)
          -((beta+alpha*m)/w-P.diff(m, 2)/(3*w**2))*prime(w)/w)


def edge():
    # F=L/D. Clear (r F)'-Phi by w D^3 using h'=L/D. Work in
    # QQ[h,m,w,x,y,...] throughout to check the support without sampling.
    variables = (h, m, w, x, y, lam, g, C, p0, p1, p2, p3, alpha, beta)

    def poly(expr):
        return s.Poly(expr, *variables, domain=s.QQ)

    def Xw(expr):
        return poly(s.cancel(w*diff(base, expr)))

    numerator = ((Xw(r*L)*poly(D)-poly(r*L)*Xw(D))*poly(D)
                 + poly(w*r)*poly(L)*(poly(L.diff(h))*poly(D)-poly(L)*poly(r))
                 - poly(s.cancel(w*Phi))*poly(D)**3)
    reduced_R = R
    for n, remove in ((3, None), (2, p3), (1, p2)):
        if remove is not None:
            numerator = numerator.eval(remove, 0)
            reduced_R = reduced_R.subs(remove, 0)
        lead_R = s.Poly(reduced_R, m).nth(n)
        # At weight 2n for h and 5 for m the only maximal monomials
        # in those variables must be h^5 and m^(2n).
        top = s.Poly.from_dict(
            {powers: coeff for powers, coeff in numerator.terms()
             if 2*n*powers[0]+5*powers[1] >= 10*n},
            *numerator.gens, domain=s.QQ)
        check(f"complete leading edge (6), n={n}",
              top.as_expr()+w*r**4*y*h**5+w*r**2*lead_R**2*m**(2*n),
              2*lead_R/w-w*s.Poly(P, m).nth(n)+(alpha if n == 1 else 0))


def chart_remainders():
    K, s0, u0 = s.symbols("K sigma mu")
    t, z, b, b1, j, r0, E0 = s.symbols("t z b b1 j r E")
    Y, Y1, Y2, A, A1 = s.symbols("Y Y1 Y2 A A1")
    J = K+A+Y1*(Y-r0*Y1)+s0*(Y-r0*Y1)+u0*r0*Y1
    W = 4*(E0-r0)
    B = K+(Y1+s0)*(Y-r0*Y1)+u0*E0*Y1
    flow = {Y: Y1, Y1: Y2, r0: 1, A: A1}
    check("affine derivative (12)",
          diff(flow, B)-(Y-2*r0*Y1+u0*E0-s0*r0)*Y2,
          J-(A+B)+u0*(E0-r0)*Y1,
          diff(flow, (A+B-J)/W)-u0*Y2/4)

    # t = sqrt(r), b = Z Zdot, j = N/(iY).
    def dot(expr):
        return diff({t: 1/(2*t), z: b/z, b: b1}, expr)

    yt = t*z
    yt1 = dot(yt)
    at = -i*(i*yt*j)*t*t*dot(yt1)
    jt = J.subs({Y: yt, Y1: yt1, A: at, r0: t**2})
    w_sq = (1-j**2)*z**2/4
    lead_e = -4*(1/(i*j)+i)/w_sq
    quad = t**4*b**2/z**2
    check("square-root equations (13)",
          at+z**2/4-w_sq/(1+j)-j*(t**2*b+t**4*b1-quad),
          jt-K-w_sq/(1+j)-j*(t**2*b+t**4*b1)+(1+j)*quad
          -(s0+u0)*yt/2-(u0-s0)*t**3*b/z,
          s.cancel(i*lead_e*(-z**2/4)).subs(j, 1)-2)

    def operator(expr):
        return (r0*expr+r0**2*expr.diff(r0)).diff(r0)-expr/2

    exponent = s.Symbol("exponent")
    B0 = 32*E0-32*r0/7
    J0 = K+W**2/2+r0*B0+r0**2*B0.diff(r0)
    check("Euler operator and cancellation in (15)",
          s.simplify(operator(r0**exponent)/r0**exponent)-(exponent+1)**2+s.Rational(1, 2),
          operator(B0)-4*W,
          (J0/W).diff(r0)-s.Rational(2, 7)-4*J0.subs(r0, E0)/W**2)


def principal_parts():
    # Check the arithmetic with formal leading monomials. The inequalities
    # deciding which terms can contribute are proved in rigidity.md.
    time, j, E0 = s.symbols("time j E0")
    # w vanishing as time^j at a regular or ramified finite time.
    finite = {time: 1, w: j*w/time}
    for root in (i, -i):
        fx, fy = j/(2*time), root*j/(2*time)
        fh = 2*fy + diff(finite, fy)/fx
        fs, fm = E0*fh, -root/w
        ft = -fh*fs/w - fm*diff(finite, fs)
        check(f"finite-time w zero with j>2, sign {root}",
              fh-root*(j-1)/time, ft-E0*j*(j-1)/(w*time**2))

    # w increasing as time^j with a higher pole of the time form.
    pole = {time: 1, w: j*w/time, y: j*y/(2*time)}
    hx = j/(2*time)
    hh = 2*y + diff(pole, y)/hx
    hs = -w*y/4
    hg = -hh*hs
    ds = diff(pole, hs)
    dm = 2*y/w

    def on_energy(expr):
        return s.cancel(expr).subs(y**2, -w/4)

    first = on_energy(diff(pole, hg/w)/w)
    second = on_energy(dm*ds/w)
    left = diff(pole, first-second)
    right = on_energy(3*dm*diff(pole, ds)/w)
    check("higher pole coefficients (16)-(17)",
          hh-3*y, on_energy(hg)+3*w**2/16,
          first+3*j/(16*time), second-3*j/(16*time),
          left-3*j/(8*time**2),
          right-s.Rational(3, 8)*(3*j/2)*(3*j/2-1)/time**2,
          right-left-3*j*(9*j-10)/(32*time**2))


if __name__ == "__main__":
    try:
        chart()
        edge()
        chart_remainders()
        principal_parts()
        print("PASS rigidity algebra")
    except Exception:
        traceback.print_exc()
        print("INCOMPLETE", file=sys.stderr)
        sys.exit(3)
