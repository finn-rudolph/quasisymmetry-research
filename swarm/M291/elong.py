"""M291: the transform identity with the measured first-order cross-section (no etabar needed).

With W = g^4/c^2 + 1 + sigma^2 = (g^2/c)(e + 1/e), e = elongation of the first-order cross-section in the plane
normal to the axis, the integrated identity (sigma_sym.py) reads
    (iota0 - N) oint w (e + 1/e) dphi = -2 oint l' tau w dphi - oint chi' w (e + 1/e) dphi,   w = |B1|^2/(kappa^2 B0).
QS through degree 1 (chi' = 0): iota0 - N = -2 oint l' tau w / oint w (e + 1/e).
Here: e(phi) from the m = 1 VMEC modes of small-s surfaces, mapped from the phi = const plane to the normal plane
(projection along the axis tangent), w from the m = 1 Nyquist |B| modes (or the QS weight kappa^-2), compared with
VMEC's iota0 (sign: torsion.py found the identity's orientation opposite to VMEC's, so compare -iota0 + N').
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/elong.py > swarm/M291/elong.txt"""
import os
import warnings

import numpy as np
from scipy.io import netcdf_file

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "..", "M182", "scratch", "public")
FILES = {"QAlp": "wout_LandremanPaul2021_QA_lowres.nc",
         "QAreac": "wout_LandremanPaul2021_QA_reactorScale_lowres_reference.nc",
         "QHreac": "wout_LandremanPaul2021_QH_reactorScale_lowres_reference.nc",
         "HSX": "wout_hsx.nc", "LS54": "wout_LandremanSengupta2019_section5.4_B2_A80_reference.nc",
         "NCSX": "wout_ncsx.nc"}
NPH = 512
ph = 2 * np.pi * np.arange(NPH) / NPH


def deriv(f, k=1):
    w = 1j * np.fft.fftfreq(len(f), 1 / len(f))
    return np.real(np.fft.ifft(np.fft.fft(f) * w ** k))


def load(f):
    d = netcdf_file(os.path.join(PUB, f), "r", mmap=False)
    v = {k: np.array(d.variables[k].data) for k in ("xm", "xn", "rmnc", "zmns", "xm_nyq", "xn_nyq", "bmnc", "iotaf")}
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
    """elongation of the m = 1 ellipse of full-grid surface js, in the plane normal to the axis tangent t."""
    sel = v["xm"] == 1
    nn, rc, zs = v["xn"][sel], v["rmnc"][js][sel], v["zmns"][js][sel]
    AR = sum(c * np.cos(n * ph) for c, n in zip(rc, nn))
    BR = sum(c * np.sin(n * ph) for c, n in zip(rc, nn))
    AZ = sum(-s * np.sin(n * ph) for s, n in zip(zs, nn))
    BZ = sum(s * np.cos(n * ph) for s, n in zip(zs, nn))
    eR = np.array([np.cos(ph), np.sin(ph), 0 * ph])
    eZ = np.array([0 * ph, 0 * ph, 1 + 0 * ph])
    dc = AR * eR + AZ * eZ
    ds = BR * eR + BZ * eZ
    qc = dc - np.einsum("ij,ij->j", dc, t) * t
    qs = ds - np.einsum("ij,ij->j", ds, t) * t
    M = np.stack([qc.T, qs.T], axis=2)          # (NPH, 3, 2)
    sv = np.linalg.svd(M, compute_uv=False)     # (NPH, 2)
    # also the uncorrected phi-plane elongation
    P = np.stack([np.stack([AR, AZ], 1), np.stack([BR, BZ], 1)], axis=2)
    sp_ = np.linalg.svd(P, compute_uv=False)
    return sv[:, 0] / sv[:, 1], sp_[:, 0] / sp_[:, 1]


def b1(v, jh):
    """|B1| shape and B0 on half-grid surface jh."""
    sel1, sel0 = v["xm_nyq"] == 1, v["xm_nyq"] == 0
    c1 = sum(b * np.exp(-1j * n * ph) for b, n in zip(v["bmnc"][jh][sel1], v["xn_nyq"][sel1]))
    B0 = sum(b * np.cos(n * ph) for b, n in zip(v["bmnc"][jh][sel0], v["xn_nyq"][sel0]))
    return np.abs(c1), B0


print("iota_pred = -2 oint l' tau w / oint w (e + 1/e);  'phi-plane' = elongation without the tangent correction")
print(f"{'config':7s} ns   js  <e>_w   e range        iota_pred(w=k^-2)  iota_pred(w=|B1|^2/k^2B0)  "
      f"phi-plane(k^-2)   VMEC iota0   N' = iota_pred - (-iota0)")
for name, f in FILES.items():
    v = load(f)
    lp, kap, tau, t = axis_geom(v)
    ns = v["ns"]
    for js in (1, 2, 4, 8):
        if js >= ns:
            continue
        e, e_phi = elong(v, js, t)
        absB1, B0 = b1(v, max(js, 1))
        for lab, w in (("k", kap ** -2), ("B", absB1 ** 2 / (kap ** 2 * B0))):
            pass
        wk = kap ** -2
        wb = absB1 ** 2 / (kap ** 2 * B0)
        ip_k = -2 * np.sum(lp * tau * wk) / np.sum(wk * (e + 1 / e))
        ip_b = -2 * np.sum(lp * tau * wb) / np.sum(wb * (e + 1 / e))
        ip_phi = -2 * np.sum(lp * tau * wk) / np.sum(wk * (e_phi + 1 / e_phi))
        emean = np.sum(wk * e) / np.sum(wk)
        iota0 = float(v["iotaf"][0])
        print(f"{name:7s} {ns:3d}  {js:2d}  {emean:5.2f}   {e.min():5.2f}-{e.max():5.2f}     {ip_k:+.4f}"
              f"            {ip_b:+.4f}                    {ip_phi:+.4f}          {iota0:+.4f}      "
              f"{ip_k + iota0:+.3f}")
