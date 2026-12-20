"""M291: geometry of the public files (major radius, minor radius, outboard axis-boundary distance Delta at phi=0)
to fix the unit of M13's rho (rho in units of Delta, M5 NOTES l.88: Delta = 0.0854 for the DESC precise QA).
Run: SW_MEM_GB=1 swarm/sw run M291 swarm/M291/geom.py"""
import sys, os, warnings
import numpy as np
from scipy.io import netcdf_file
warnings.filterwarnings("ignore")
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "M182", "scratch", "public")

def val(v, k):
    x = v[k].data
    return x.item() if np.ndim(x) == 0 else np.array(x)

for f in sorted(os.listdir(PUB)):
    if not f.endswith(".nc"):
        continue
    d = netcdf_file(os.path.join(PUB, f), "r", mmap=False); v = d.variables
    if f.startswith("wout"):
        xm, xn = val(v, "xm"), val(v, "xn"); rmnc = val(v, "rmnc"); zmns = val(v, "zmns")
        ns = int(val(v, "ns")); nfp = int(val(v, "nfp"))
        R = lambda js, th, ph: np.sum(rmnc[js] * np.cos(xm * th - xn * ph))
        Z = lambda js, th, ph: np.sum(zmns[js] * np.sin(xm * th - xn * ph))
        Rax0 = R(0, 0.0, 0.0); Rb0 = R(ns - 1, 0.0, 0.0); Rbi = R(ns - 1, np.pi, 0.0)
        # vertical half-height at phi=0
        th = np.linspace(0, 2 * np.pi, 721)
        zz = np.array([Z(ns - 1, t, 0.0) for t in th])
        iot = val(v, "iotaf")
        print(f"{f[:60]:60s} nfp={nfp} Rmaj={val(v,'Rmajor_p'):.4f} amin={val(v,'Aminor_p'):.4f} "
              f"A={val(v,'aspect'):.2f} Rax(0)={Rax0:.4f} Delta_out={Rb0-Rax0:.4f} Delta_in={Rax0-Rbi:.4f} "
              f"halfZ={0.5*(zz.max()-zz.min()):.4f} iota0={iot[0]:+.4f} iota1={iot[-1]:+.4f} "
              f"Delta/R={ (Rb0-Rax0)/val(v,'Rmajor_p'):.4f} amin/R={val(v,'Aminor_p')/val(v,'Rmajor_p'):.4f}")
    else:
        keys = [k for k in v if k in ("rmnc_b", "zmns_b", "aspect_b", "rmax_b", "rmin_b")]
        print(f"{f[:60]:60s} boozmn vars with geometry: {keys} nfp={int(val(v,'nfp_b'))}")
        if "rmnc_b" in v:
            xm, xn = val(v, "ixm_b"), val(v, "ixn_b"); rb = val(v, "rmnc_b"); jl = val(v, "jlist")
            Rs = [np.sum(rb[i] * np.cos(0.0)) for i in range(len(jl))]
            R00 = rb[:, (xm == 0) & (xn == 0)].ravel()
            print(f"    R(th=0,ph=0) first/last surface: {Rs[0]:.4f} {Rs[-1]:.4f}  R00 first/last {R00[0]:.4f} {R00[-1]:.4f}")
    d.close()
