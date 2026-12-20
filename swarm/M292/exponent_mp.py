"""M292 check 3b (numerical, mpmath 34 digits): Theta = (pi/2)(1 + r0) at two points, one a certified-type
meeting of Gamma_0 (M23's first point, 10-digit input) and one generic.

Theta: SU(2) cell matrix of the one-harmonic frame (Taylor ODE, as in sym.py).
r0:    backward integration of  dU/ds = -2 r, dr/ds = (e^{2s}/2) sinh U  from s = log x to s = -45, then the
       leading tail term  r - r0 = p^2/(2(1-r0)) - q^2/(2(1+r0)).  The neglected terms are O(x^{4-4|r0|}).
"""
import mpmath as mp

mp.mp.dps = 34


def cos_theta(a, b, r):
    def rhs(t, y):
        p11, p12, p21, p22 = y
        s, c = mp.sin(t), mp.cos(t)
        w11 = -0.5j*r; w12 = -0.5j*(b*s - 1j*a*c); w21 = -0.5j*(b*s + 1j*a*c); w22 = 0.5j*r
        return [p11*w11 + p12*w21, p11*w12 + p12*w22, p21*w11 + p22*w21, p21*w12 + p22*w22]
    y = mp.odefun(rhs, 0, [1, 0, 0, 1])(mp.pi)
    # M = Psi(pi) * diag(-i, i)
    return mp.re(-1j*y[0] + 1j*y[3])/2


def r0_of(a, b, r, s0=-45):
    x = mp.sqrt(a*a - b*b); U = mp.log((a + b)/(a - b))
    s1 = mp.log(x)
    # odefun integrates forward: use t = s1 - s
    def rhs(t, y):
        s = s1 - t
        return [2*y[1], -0.5*mp.e**(2*s)*mp.sinh(y[0])]
    y = mp.odefun(rhs, 0, [U, r])(s1 - s0)
    U0, rr = y
    xx = mp.e**s0
    p, q = xx*mp.e**(U0/2)/2, xx*mp.e**(-U0/2)/2
    r0 = rr
    for _ in range(80):
        r0 = rr - p*p/(2*(1 - r0)) + q*q/(2*(1 + r0))
    return r0


def main():
    for A, w, al in [(mp.mpf('1.5694991569'), mp.mpf('0.7200682861'), mp.mpf('0.3608938253')),
                     (mp.mpf('3.7'), mp.mpf('0.61'), mp.mpf('-0.23'))]:
        rho = mp.acosh(A)
        a, b, r = mp.e**(rho/2)/w, mp.e**(-rho/2)/w, al/w
        th = mp.acos(cos_theta(a, b, r))
        r0 = r0_of(a, b, r)
        print(f"A={A} omega={w} alpha={al}: Theta/pi={mp.nstr(th/mp.pi, 28)}  (1+r0)/2={mp.nstr((1+r0)/2, 28)}  "
              f"diff={mp.nstr(abs(th/mp.pi-(1+r0)/2), 3)}")


if __name__ == '__main__':
    main()
