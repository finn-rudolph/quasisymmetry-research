"""M291: the first-order vacuum transform identity on public design axes, in the BOOZER toroidal measure.

Supersedes torsion.py and elong.py, which integrated in the cylindrical angle: the identity (sigma_sym.py) is in the
Boozer angle phi_B, d phi_B = (B0/G0) dl on the axis, G0 = oint B0 dl / 2 pi, and l'_B = G0/B0.
  (A) sigma equation (QS form, etabar from the b1 slope), written in the cylindrical angle:
        d sigma/d phi_c + J (iota-N)(etabar^4/kappa^4 + 1 + sigma^2) + 2 l'_c tau etabar^2/kappa^2 = 0, J = B0 l'_c/G0.
  (B) identity with the measured cross-section (chi' = 0):
        iota - N = -2 oint tau w dl / oint w (e + 1/e) (B0/G0) dl,   w = |B1|^2/(kappa^2 B0)  or  kappa^-2.
  (C) torsion budget  T* = oint |tau| w dl / oint w (B0/G0) dl  >= |iota0 - N| (QS through degree 1), and the
      elongation factor <(e + 1/e)/2>_w; for single-signed torsion |w0| = T*/<(e+1/e)/2>_w exactly.
Orientation: the identity's iota has the opposite sign to VMEC's (Z -> -Z), so it predicts -(iota0_VMEC) - N'.
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/identity.py > swarm/M291/identity.txt"""
import os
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
# b1/sqrt(s) at the innermost surface, from design.txt (as in torsion.py)
SLOPE = {"QAlp": 0.1105, "QAreac": 0.1105, "QHreac": 0.1655, "HSX": 0.1449, "LS54": 0.0196, "NCSX": 0.1302}
NPRIME = {"QAlp": 0, "QAreac": 0, "QHreac": 4, "HSX": -4, "LS54": -4, "NCSX": 0}   # helicity in the identity's orientation
NPH = 512
ph = 2 * np.pi * np.arange(NPH) / NPH


def deriv(f, k=1):
    w = 1j * np.fft.fftfreq(len(f), 1 / len(f))
    return np.real(np.fft.ifft(np.fft.fft(f) * w ** k))


def load(f):
    d = netcdf_file(os.path.join(PUB, f), "r", mmap=False)
    v = {k: np.array(d.variables[k].data) for k in ("xm", "xn", "rmnc", "zmns", "xm_nyq", "xn_nyq", "bmnc", "iotaf", "phi")}
    v["ns"] = int(d.variables["ns"].data)
    d.close()
    return v


def axis_geom(v):
    sel = v["xm"] == 0
    nn, rc, zs = v["xn"][sel], v["rmnc"][0][sel], v["zmns"][0][sel]
    R = sum(c * np.cos(n * ph) for c, n in zip(rc, nn))
    Z = sum(-s * np.sin(n * ph) for s, n in zip(zs, nn))
    x = np.array([R * np.cos(ph), R * np.sin(ph), Z])
    d1 = np.array([deriv(c) for c in x])
    d2 = np.array([deriv(c, 2) for c in x])
    d3 = np.array([deriv(c, 3) for c in x])
    lp = np.linalg.norm(d1, axis=0)
    cr = np.cross(d1.T, d2.T).T
    kap = np.linalg.norm(cr, axis=0) / lp ** 3
    tau = np.einsum("ij,ij->j", cr, d3) / np.linalg.norm(cr, axis=0) ** 2
    return lp, kap, tau, d1 / lp


def elong(v, js, t):
    sel = v["xm"] == 1
    nn, rc, zs = v["xn"][sel], v["rmnc"][js][sel], v["zmns"][js][sel]
    AR = sum(c * np.cos(n * ph) for c, n in zip(rc, nn))
    BR = sum(c * np.sin(n * ph) for c, n in zip(rc, nn))
    AZ = sum(-s * np.sin(n * ph) for s, n in zip(zs, nn))
    BZ = sum(s * np.cos(n * ph) for s, n in zip(zs, nn))
    eR = np.array([np.cos(ph), np.sin(ph), 0 * ph])
    eZ = np.array([0 * ph, 0 * ph, 1 + 0 * ph])
    dc, ds = AR * eR + AZ * eZ, BR * eR + BZ * eZ
    qc = dc - np.einsum("ij,ij->j", dc, t) * t
    qs = ds - np.einsum("ij,ij->j", ds, t) * t
    sv = np.linalg.svd(np.stack([qc.T, qs.T], axis=2), compute_uv=False)
    return sv[:, 0] / sv[:, 1]


def bfield(v, jh):
    sel1, sel0 = v["xm_nyq"] == 1, v["xm_nyq"] == 0
    c1 = sum(b * np.exp(-1j * n * ph) for b, n in zip(v["bmnc"][jh][sel1], v["xn_nyq"][sel1]))
    B0 = sum(b * np.cos(n * ph) for b, n in zip(v["bmnc"][jh][sel0], v["xn_nyq"][sel0]))
    return np.abs(c1), B0


def sigma_solve(lp, kap, tau, etabar, J):
    def res(z):
        sig = z.copy()
        io = sig[0]
        sig[0] = 0.0
        return deriv(sig) + J * io * (etabar ** 4 / kap ** 4 + 1 + sig ** 2) + 2 * lp * tau * etabar ** 2 / kap ** 2

    z, info, ier, msg = fsolve(res, np.zeros(len(lp)), full_output=True, xtol=1e-13)
    return z[0], np.max(np.abs(res(z))), ier


print("all transforms in the identity's orientation; target = -(iota0_VMEC) - N'")
print(f"{'config':7s} N'  target    (A)sigma-eq  err    (B)e,w=k^-2  err    (B)e,w=B1    err    "
      f"T*(k^-2)  |w0|/T*   2/<e+1/e>_w   <e>_w  max|res(A)|")
for name, f in FILES.items():
    v = load(f)
    lp, kap, tau, t = axis_geom(v)
    absB1, B0 = bfield(v, 1)
    G0 = np.sum(B0 * lp) / NPH                 # (1/2pi) oint B0 dl, with dphi = 2pi/NPH
    J = B0 * lp / G0                          # d phi_B / d phi_c
    target = -float(v["iotaf"][0]) - NPRIME[name]
    # (A)
    phe = abs(float(v["phi"][-1]))
    a_eff = np.sqrt(phe / (np.pi * np.mean(B0)))
    etabar = SLOPE[name] / a_eff
    ioA, rA, ier = sigma_solve(lp, kap, tau, etabar, J)
    # (B), (C) with the js = 2 surface
    e = elong(v, 2, t)
    out = []
    for w in (kap ** -2, absB1 ** 2 / (kap ** 2 * B0)):
        out.append(-2 * np.sum(tau * w * lp) / np.sum(w * (e + 1 / e) * B0 / G0 * lp))
    wk = kap ** -2
    Tstar = np.sum(np.abs(tau) * wk * lp) / np.sum(wk * B0 / G0 * lp)
    efac = 2 * np.sum(wk * B0 / G0 * lp) / np.sum(wk * (e + 1 / e) * B0 / G0 * lp)
    emean = np.sum(wk * e * lp) / np.sum(wk * lp)
    err = lambda x: (x - target) / abs(target)
    print(f"{name:7s} {NPRIME[name]:+d}  {target:+.4f}   {ioA:+.4f}     {err(ioA):+.3f}  {out[0]:+.4f}      "
          f"{err(out[0]):+.3f}  {out[1]:+.4f}      {err(out[1]):+.3f}  {Tstar:.4f}    {abs(target)/Tstar:.3f}     "
          f"{efac:.3f}        {emean:.2f}   {rA:.1e} (ier {ier})")
