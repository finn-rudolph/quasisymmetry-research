"""S1: the (ii-a) quantity U(x0) = u_0''(x0) in line functions, checked on explicit helical vacuum fields (mpmath, 30 digits).

M27 / guide eq. (E0): U = -i a'' + 2 i Lam a' + (Lam^2 - Lam')(1 - i a), Lam = k + i h, on the symmetry line l, with the
line functions (M26 Def. linefn; frame of M26: e_par = B0/b, e_perp = e_par x e_x): k = b'/b, h = e_perp.B0'/b,
a = b u.e_perp. At an axis-type point (a = 0, k = 1 in curvature units) this gives, with a' = v/2 (S1 dictionary):
   Re U(x0) = 1 - h^2 - h v - k'(x0),       Im U(x0) = -a''(x0) + v + 2 h - h'(x0),
so (ii-a) (U(x0) = 0, i.e. nr2 = ni2 = 0) reads: k'(x0) = 1 - h^2 - h v (radial curvature of ln|B| along the midplane
line) and a''(x0) = v + 2h - h'(x0) (third radial derivative of the flux, a = -dpsi/dx).
On a Killing (helical) field u restricted to l is affine, U = 0 identically; this script checks a'(x0) = v/2, Re U = 0,
Im U = 0 at the elliptic and hyperbolic helical axes of `helical_check.py` (all lengths in units of 1/kappa).
Run: .venv/bin/python swarm/S1/helical_line_check.py
"""
import mpmath as mp
import sympy as sp
mp.mp.dps = 30
x, y, z = sp.symbols('x y z', real=True)

def build(k, b1, b2):
    rho = sp.sqrt(x**2 + y**2)
    S1 = (y * sp.cos(k * z) - x * sp.sin(k * z)) / rho
    C1 = (x * sp.cos(k * z) + y * sp.sin(k * z)) / rho
    chi = z + b1 / k * sp.besseli(1, k * rho) * S1 + b2 / (2 * k) * sp.besseli(2, 2 * k * rho) * 2 * S1 * C1
    X = (x, y, z)
    B = [sp.diff(chi, v) for v in X]
    H = [[sp.diff(B[i], X[j]) for j in range(3)] for i in range(3)]
    return sp.lambdify(X, B, 'mpmath'), sp.lambdify(X, H, 'mpmath')

def check(k, b1, b2, r0):
    fB, fH = build(k, b1, b2)
    k = mp.mpf(k)
    # refine the axis radius at 30 digits: B parallel to K = (0, k rho, 1) on the x-axis
    yeps = mp.mpf('1e-40')
    r0 = mp.findroot(lambda r: fB(r, yeps, 0)[1] - k * r * fB(r, yeps, 0)[2], mp.mpf(r0))
    B0 = mp.matrix(fB(r0, yeps, 0)); H0 = mp.matrix(fH(r0, yeps, 0))
    F0 = (B0.T * B0)[0]
    gradF = 2 * H0 * B0
    kap = mp.norm(gradF) / (2 * F0)
    nx = mp.sign(gradF[0])                      # l is the x-axis; orient it along grad F (k0 > 0)
    ex = mp.matrix([nx, 0, 0])
    def pt(xi):
        return (r0 + nx * xi, yeps, mp.mpf(0))
    def u_at(p):
        return mp.matrix([-k * p[1], k * p[0], 1])
    def line(xi):
        p = pt(xi)
        Bv = mp.matrix(fB(*p)); Hv = mp.matrix(fH(*p))
        b = mp.norm(Bv)
        epar = Bv / b
        eperp = mp.matrix([epar[1] * ex[2] - epar[2] * ex[1], epar[2] * ex[0] - epar[0] * ex[2], epar[0] * ex[1] - epar[1] * ex[0]])
        dB = Hv * ex                            # B0' = d/dxi B along l
        kk = (Bv.T * dB)[0] / b**2
        hh = (eperp.T * dB)[0] / b
        aa = b * (u_at(p).T * eperp)[0]
        return kk, hh, aa
    kf = lambda xi: line(xi)[0]
    hf = lambda xi: line(xi)[1]
    af = lambda xi: line(xi)[2]
    k0, h0, a0 = line(0)
    k1 = mp.diff(kf, 0); h1 = mp.diff(hf, 0)
    a1 = mp.diff(af, 0); a2 = mp.diff(af, 0, 2)
    # dimensionless (curvature units)
    hd = h0 / kap
    # v from the dictionary relation v = 2 a'/kappa is what we test; take g, v from Hess psi as in helical_check
    Du = k * mp.matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
    u0 = u_at(pt(0))
    Hpsi = mp.matrix(3, 3)
    for j in range(3):
        Hj = H0[:, j]
        c1 = mp.matrix([Hj[1] * u0[2] - Hj[2] * u0[1], Hj[2] * u0[0] - Hj[0] * u0[2], Hj[0] * u0[1] - Hj[1] * u0[0]])
        Dj = Du[:, j]
        c2 = mp.matrix([B0[1] * Dj[2] - B0[2] * Dj[1], B0[2] * Dj[0] - B0[0] * Dj[2], B0[0] * Dj[1] - B0[1] * Dj[0]])
        for i in range(3):
            Hpsi[i, j] = c1[i] + c2[i]
    epar0 = B0 / mp.sqrt(F0)
    eperp0 = mp.matrix([epar0[1] * ex[2] - epar0[2] * ex[1], epar0[2] * ex[0] - epar0[0] * ex[2], epar0[0] * ex[1] - epar0[1] * ex[0]])
    v = -2 * (ex.T * Hpsi * ex)[0] / kap
    g = -2 * (eperp0.T * Hpsi * eperp0)[0] / kap
    ReU = 1 - hd**2 - hd * v - k1 / kap**2
    ImU = -a2 / kap**2 + v + 2 * hd - h1 / kap**2
    print('k=%s b1=%s b2=%s rho0=%s: k(x0)/kappa = %s, a(x0) = %s, (h, g, v) = (%s, %s, %s), g v = %s'
          % (k, b1, b2, mp.nstr(r0, 8), mp.nstr(k0 / kap, 12), mp.nstr(a0, 3), mp.nstr(hd, 10), mp.nstr(g, 10),
             mp.nstr(v, 10), mp.nstr(g * v, 6)))
    print('   a\'(x0)/kappa - v/2 = %s ;  Re U(x0) = %s ;  Im U(x0) = %s'
          % (mp.nstr(a1 / kap - v / 2, 5), mp.nstr(ReU, 5), mp.nstr(ImU, 5)))

for args in ((1, 0.6, 0, 0.339398), (1, 0.6, 0, 1.751021), (1, 0.6, 0.15, 0.386173), (1, 0.6, 0.15, 1.181219),
             (1, 0.6, -0.3, 0.280211)):
    check(*args)
