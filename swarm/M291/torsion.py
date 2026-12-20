"""M291: the first-order transform-torsion identity on the axes of public vacuum configurations.

Identity (result.md, derived from the order-r^2 theta-mean of B.d_theta r = 0 in vacuum Boozer coordinates):
    sigma' + (iota - N + chi')(g^4/c^2 + 1 + sigma^2) + 2 l' tau g^2/c = 0,
g = |first-order normal displacement amplitude|, chi = its phase against the target helical angle, c = Bbar/B0(phi).
For QS through degree 1 (chi' = 0, g = etabar/kappa, c = 1) this is the classical sigma equation, and integrating
     |iota0 - N| <= T* := oint l'|tau| kappa^-2 dphi / oint kappa^-2 dphi         (AM-GM: W >= 2 g^2/c).
Here: axis from the wout m=0 modes at js=1, kappa, tau, l'; T*; the signed weighted torsion; and iota0 from solving
the sigma equation with the design's etabar (b1 slope / a_eff, a_eff = sqrt(Phi_edge/(pi B0))), sigma(0)=0.
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/torsion.py > swarm/M291/torsion.txt"""
import os
import sys
import warnings

import numpy as np
from scipy.io import netcdf_file
from scipy.optimize import fsolve

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "..", "M182", "scratch", "public")
FILES = {"QAlp": "wout_LandremanPaul2021_QA_lowres.nc",
         "QAreac": "wout_LandremanPaul2021_QA_reactorScale_lowres_reference.nc",
         "QHreac": "wout_LandremanPaul2021_QH_reactorScale_lowres_reference.nc",
         "HSX": "wout_hsx.nc", "LS54": "wout_LandremanSengupta2019_section5.4_B2_A80_reference.nc",
         "NCSX": "wout_ncsx.nc"}
NPH = 512


def axis(f):
    d = netcdf_file(os.path.join(PUB, f), "r", mmap=False)
    v = d.variables
    xm, xn = np.array(v["xm"].data), np.array(v["xn"].data)
    rmnc, zmns = np.array(v["rmnc"].data), np.array(v["zmns"].data)
    nfp = int(v["nfp"].data)
    sel = xm == 0
    nn = xn[sel]
    rc, zs = rmnc[0][sel], zmns[0][sel]
    # B0 on axis and edge flux
    bmnc = np.array(v["bmnc"].data)
    xmn, xnn = np.array(v["xm_nyq"].data), np.array(v["xn_nyq"].data)
    B00 = float(bmnc[1][(xmn == 0) & (xnn == 0)][0])
    phi_edge = abs(float(np.array(v["phi"].data)[-1]))
    iota0 = float(np.array(v["iotaf"].data)[0])
    d.close()
    ph = 2 * np.pi * np.arange(NPH) / NPH
    R = sum(c * np.cos(n * ph) for c, n in zip(rc, nn))
    Z = sum(-s * np.sin(n * ph) for s, n in zip(zs, nn))
    return ph, R, Z, nfp, B00, phi_edge, iota0


def deriv(f, k=1):
    F = np.fft.fft(f)
    w = 1j * np.fft.fftfreq(len(f), 1 / len(f))
    return np.real(np.fft.ifft(F * w ** k))


def geom(ph, R, Z):
    x, y = R * np.cos(ph), R * np.sin(ph)
    d1 = np.array([deriv(x), deriv(y), deriv(Z)])
    d2 = np.array([deriv(x, 2), deriv(y, 2), deriv(Z, 2)])
    d3 = np.array([deriv(x, 3), deriv(y, 3), deriv(Z, 3)])
    lp = np.linalg.norm(d1, axis=0)
    cr = np.cross(d1.T, d2.T).T
    kap = np.linalg.norm(cr, axis=0) / lp ** 3
    tau = np.einsum("ij,ij->j", cr, d3) / np.linalg.norm(cr, axis=0) ** 2
    # helicity N: winding of the normal vector about the axis direction, counted against a fixed frame
    t = d1 / lp
    nvec = (d2 - np.einsum("ij,ij->j", d2, t) * t)
    nvec /= np.linalg.norm(nvec, axis=0)
    # project the normal onto (e_R, e_Z) roughly and count its winding
    eR = np.array([np.cos(ph), np.sin(ph), 0 * ph])
    ez = np.array([0 * ph, 0 * ph, 1 + 0 * ph])
    ang = np.unwrap(np.arctan2(np.einsum("ij,ij->j", nvec, ez), np.einsum("ij,ij->j", nvec, eR)))
    Nwind = int(np.round((ang[-1] - ang[0] + (ang[1] - ang[0])) / (2 * np.pi)))
    return lp, kap, tau, Nwind


def sigma_solve(lp, kap, tau, etabar, Nh, iguess):
    """sigma' + (iota-N)(etabar^4/kap^4 + 1 + sigma^2) + 2 lp tau etabar^2/kap^2 = 0, sigma(0)=0 (sym)."""
    n = len(lp)

    def res(z):
        sig = z.copy()
        io = sig[0]
        sig[0] = 0.0
        return deriv(sig) + (io - Nh) * (etabar ** 4 / kap ** 4 + 1 + sig ** 2) + 2 * lp * tau * etabar ** 2 / kap ** 2

    z0 = np.zeros(n)
    z0[0] = iguess
    z, info, ier, msg = fsolve(res, z0, full_output=True, xtol=1e-12)
    return z[0], np.max(np.abs(res(z))), ier


print(f"{'config':8s} nfp  N(normal winding)  iota0(VMEC)  w0      T*(|tau| wtd)  signed wtd   |w0|/T*   "
      f"etabar*R  iota0(sigma eq.)  max|res|")
for name, f in FILES.items():
    ph, R, Z, nfp, B00, phe, iota0 = axis(f)
    lp, kap, tau, Nw = geom(ph, R, Z)
    w = kap ** -2
    Tstar = np.sum(np.abs(tau) * lp * w) / np.sum(w)
    Tsig = -np.sum(tau * lp * w) / np.sum(w)
    Rmaj = np.mean(R)
    # etabar from the b1 slope in design.txt (b1/sqrt(s) at the innermost surface) / a_eff
    slope = {"QAlp": 0.1105, "QAreac": 0.1105, "QHreac": 0.1655, "HSX": 0.1449, "LS54": 0.0196, "NCSX": 0.1302}[name]
    a_eff = np.sqrt(phe / (np.pi * B00))
    etabar = slope / a_eff
    Nh = -Nw if iota0 < 0 else Nw
    sgn = 1.0
    io_sig, r, ier = sigma_solve(lp, kap, tau, etabar, 0.0, 0.0)
    w0 = iota0 - (np.sign(iota0) * abs(Nw) if abs(Nw) else 0)
    print(f"{name:8s} {nfp:3d}  {Nw:+3d}               {iota0:+.4f}     {w0:+.4f}  {Tstar:.4f}         "
          f"{Tsig:+.4f}      {abs(w0)/Tstar:.3f}    {etabar*Rmaj:.3f}     {io_sig:+.4f}          {r:.1e} (ier {ier})")
    sys.stdout.flush()
