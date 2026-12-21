"""Check of the shear identity (S1) of shear.md on an axisymmetric equilibrium with pressure (Solov'ev).

psi_p = R^4/8 + z^2/2 - R^2/4, s = psi_p + 1/8 >= 0, axis at (R,z) = (1,0).
B = grad s x grad phi + F grad phi, F^2 = F0^2 - 2 s, p' (s) = -1.   (Delta* s = R^2 + 1 = -R^2 p' - F F'.)

Conventions of shear.md: (psi, theta_B, phi_B) right-handed, psi = toroidal flux / 2 pi increasing outward,
phi_B along the toroidal field. Then B = grad psi x grad theta + iota grad phi x grad psi gives
iota = -1/psi'(s) here, and n = grad s/|grad s|.

(S1):  iota'(psi)/(G + iota I) = < (J.B/|B|^2 - 2 tau_g)/|grad psi|^2 >,  mean over Boozer angles,
tau_g = II(b, n x b), II(X,Z) = n . d_X d_Z x = -X.Hess(s).Z/|grad s| on a level set of s.

Usage: swarm/sw run M289 swarm/M289/s1_torus.py
"""
import sys
import numpy as np
from scipy.optimize import brentq

F0 = 2.0
NT = 256


def s_fun(R, z):
    return R**4 / 8 + z**2 / 2 - R**2 / 4 + 1.0 / 8


def grad_hess(R, z):
    sR = R**3 / 2 - R / 2
    sz = z
    sRR = 1.5 * R**2 - 0.5
    szz = np.ones_like(R)
    sRz = np.zeros_like(R)
    return sR, sz, sRR, szz, sRz


def surface(s1):
    t = 2 * np.pi * np.arange(NT) / NT
    r = np.array([brentq(lambda rr: s_fun(1 + rr * np.cos(tt), rr * np.sin(tt)) - s1, 1e-9, 0.9, xtol=1e-15, rtol=1e-15) for tt in t])
    k = np.fft.fftfreq(NT, 1.0 / NT)
    rp = np.real(np.fft.ifft(1j * k * np.fft.fft(r)))
    R = 1 + r * np.cos(t)
    z = r * np.sin(t)
    dl = np.sqrt(r**2 + rp**2) * (2 * np.pi / NT)
    return R, z, dl


def quantities(s1):
    R, z, dl = surface(s1)
    F = np.sqrt(F0**2 - 2 * s1)
    Fp = -1.0 / F
    sR, sz, sRR, szz, sRz = grad_hess(R, z)
    gs = np.sqrt(sR**2 + sz**2)
    # psi'(s) = (1/2pi) oint (F/R) dl/|grad s|
    psip = np.sum(F / R * dl / gs) / (2 * np.pi)
    # Cartesian components at phi = 0: (e_R, e_phi, e_z)
    B = np.stack([-sz / R, F / R, sR / R], axis=1)
    B2 = np.sum(B**2, axis=1)
    n = np.stack([sR / gs, 0 * R, sz / gs], axis=1)
    bh = B / np.sqrt(B2)[:, None]
    nxb = np.cross(n, bh)
    # Hessian of s in Cartesian coordinates at y = 0
    H = np.zeros((NT, 3, 3))
    H[:, 0, 0] = sRR
    H[:, 1, 1] = sR / R
    H[:, 2, 2] = szz
    H[:, 0, 2] = H[:, 2, 0] = sRz
    tau_g = -np.einsum('ni,nij,nj->n', bh, H, nxb) / gs
    # J = F'(s) grad s x grad phi - (Delta* s) grad phi
    J = np.stack([-Fp * sz / R, -(R**2 + 1) / R, Fp * sR / R], axis=1)
    JB = np.sum(J * B, axis=1)
    # check of force balance: J x B = p' grad s = -grad s
    res = np.cross(J, B) + np.stack([sR, 0 * R, sz], axis=1)
    w = B2 * R * dl / gs                      # Boozer weight
    GI = np.sum(w) / (2 * np.pi * psip)       # G + iota I
    gpsi2 = (psip * gs) ** 2
    rhs = np.sum(w * (JB / B2 - 2 * tau_g) / gpsi2) / np.sum(w)
    iota = -1.0 / psip
    # independent value of G + iota I: G = F, I = (1/2pi) oint B.dl along increasing theta_B (clockwise in (R,z))
    I = -np.sum(gs / R * dl) / (2 * np.pi)
    return dict(psip=psip, iota=iota, GI=GI, GI2=F + iota * I, rhs=rhs, force=np.abs(res).max(),
                tau_g_range=(tau_g.min(), tau_g.max()), jb=np.sum(w * JB / B2 / gpsi2) / np.sum(w),
                tg=np.sum(w * tau_g / gpsi2) / np.sum(w))


def main():
    ok = True
    print("Solov'ev equilibrium, F0 = %g, %d points per surface" % (F0, NT))
    print("%8s %14s %14s %14s %10s %10s" % ("s", "lhs", "rhs", "lhs-rhs", "GI-check", "force"))
    for s1 in [0.002, 0.005, 0.01, 0.02]:
        q0 = quantities(s1)

        def cd(h):
            return (quantities(s1 + h)['iota'] - quantities(s1 - h)['iota']) / (2 * h)

        h = 2e-4
        diota_ds = (4 * cd(h / 2) - cd(h)) / 3          # Richardson, error O(h^4)
        lhs = diota_ds / q0['psip'] / q0['GI']
        d = lhs - q0['rhs']
        print("%8.4f %14.8f %14.8f %14.2e %10.1e %10.1e" % (s1, lhs, q0['rhs'], d, q0['GI'] - q0['GI2'], q0['force']))
        print("         iota = %.8f, current term %.8f, torsion term (-2 tau_g) %.8f" %
              (q0['iota'], q0['jb'], -2 * q0['tg']))
        if abs(d) > 1e-8 * max(1.0, abs(lhs)) or abs(q0['GI'] - q0['GI2']) > 1e-9 or q0['force'] > 1e-12:
            ok = False
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 3)


if __name__ == "__main__":
    main()
