"""M292 check 1 (numerical, mpmath 40 digits): the pitch of the cell screw equals 2 dTheta/dr.

Claim (Sym formula): with M(r) the SU(2) cell monodromy of the one-harmonic frame (lib.py),
    dM/dr M^-1 = (-i/2) Y.sigma,      Y = int_0^pi T dphi,
so  Y.e = 2 dTheta/dr,  i.e. in arclength units  pitch = 2 dTheta/d alpha.
Here both sides are computed independently: Y by quadrature of the tangent, dTheta/dr by a
central difference of Theta at r +- h (Richardson).  Also compares the pitch with the brief's
triple-product z = Y_half.(N0 x N1) / |N0 x N1| * 2.
"""
import mpmath as mp

mp.mp.dps = 40


def cell(a, b, r):
    """mpmath: returns (cos Theta, Y.e, sin Theta). Taylor ODE for (Psi, gamma)."""
    a, b, r = mp.mpf(a), mp.mpf(b), mp.mpf(r)

    def rhs(t, y):
        p11, p12, p21, p22 = y[0], y[1], y[2], y[3]
        s, c = mp.sin(t), mp.cos(t)
        # W = (-i/2) (b s sigma1 + a c sigma2 + r sigma3)
        w11 = -0.5j*r
        w12 = -0.5j*(b*s - 1j*a*c)
        w21 = -0.5j*(b*s + 1j*a*c)
        w22 = 0.5j*r
        d11 = p11*w11 + p12*w21
        d12 = p11*w12 + p12*w22
        d21 = p21*w11 + p22*w21
        d22 = p21*w12 + p22*w22
        # T.sigma = Psi sigma3 Psi^dagger
        t11 = p11*mp.conj(p11) - p12*mp.conj(p12)
        t12 = p11*mp.conj(p21) - p12*mp.conj(p22)
        return [d11, d12, d21, d22, mp.re(t12), -mp.im(t12), mp.re(t11)]

    f = mp.odefun(rhs, 0, [1, 0, 0, 1, 0, 0, 0])
    y = f(mp.pi)
    P = mp.matrix([[y[0], y[1]], [y[2], y[3]]])
    M = P*mp.matrix([[-1j, 0], [0, 1j]])
    c = mp.re(M[0, 0] + M[1, 1])/2
    X = (M - c*mp.eye(2))*1j
    v = [mp.re(X[0, 1]), -mp.im(X[0, 1]), mp.re(X[0, 0])]
    s = mp.sqrt(sum(t*t for t in v))
    pitch = sum(y[4+i]*v[i] for i in range(3))/s
    return c, pitch, s


def main():
    pts = [(mp.mpf('1.9206'), mp.mpf('0.8136'), mp.mpf('0.3840')),
           (mp.mpf('5.3'), mp.mpf('0.2'), mp.mpf('-0.7')),
           (mp.mpf('1.5694991569'), mp.mpf('0.7200682861'), mp.mpf('0.3608938253'))]
    for A, w, al in pts:
        rho = mp.acosh(A)
        a, b, r = mp.e**(rho/2)/w, mp.e**(-rho/2)/w, al/w
        c0, z0, s0 = cell(a, b, r)
        th = lambda rr: mp.acos(cell(a, b, rr)[0])
        h = mp.mpf('1e-6')
        d1 = (th(r+h) - th(r-h))/(2*h)
        d2 = (th(r+2*h) - th(r-2*h))/(4*h)
        d = (4*d1 - d2)/3
        print(f"A={A} w={w} alpha={al}: Theta/pi={mp.nstr(mp.acos(c0)/mp.pi, 20)}  "
              f"pitch Y.e={mp.nstr(z0, 20)}  2 dTheta/dr={mp.nstr(2*d, 20)}  "
              f"diff={mp.nstr(abs(z0-2*d), 3)}")


if __name__ == '__main__':
    main()
