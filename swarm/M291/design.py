"""M291 design table: the two-term residual E_{1,N}(s) of public configurations against the fourth-order floor
measured by M13 in one precise-QA basin, in consistent units.

Part A: M13's validated floor spectra (amplitudes as stored: already divided by b00 in swarm/M13/spec3.py l.87;
        version 1 divided again, review Error 1) -> E at the outermost optimised line (rho in units of Delta, the outboard
        axis-boundary distance at phi=0), E/rho^4 and E/rho^3, and the slope b_{1,N}/rho for the rho <-> sqrt(s)
        calibration.  QA: nfp 2, N = 0.  QH: nfp 4, nhel 1 (N = 4 in full-turn units).
Part B: public boozmn / wout files (M182 data.py; wout through its own VMEC->Boozer transform with checks):
        nfp, N, iota, w0 = iota0 - N, aspect, E(s), off-target |B| rms (M13's statistic), slope b_{1,N}/sqrt(s).
E^2 = sum (N m - n)^2 |(1/b)_mn|^2 / sum |(1/b)_mn|^2 on a 256x256 grid (as brief/escale.py), n full-turn units.
Float64, no error bars; Boozer data near the axis unvalidated (brief).
Run: SW_MEM_GB=2 SW_TIMEOUT=1800 swarm/sw run M291 swarm/M291/design.py > swarm/M291/design.txt"""
import json
import os
import sys
import warnings

import numpy as np
from scipy.io import netcdf_file

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "M182"))
import data  # noqa: E402

warnings.filterwarnings("ignore")


# ------------------------------------------------------------------ part A: M13 spectra
def m13(fname, nfp, nhel):
    N = nfp * nhel
    for line in open(os.path.join(HERE, "..", "M13", fname)):
        d = json.loads(line)
        out = []
        for row in d["rows"]:
            rho, B00 = row["rho"], row["B00"]
            e2 = r2 = 0.0
            for part in ("cos", "sin"):
                for k, c in row.get(part, {}).items():
                    m, n = map(int, k.split(","))
                    nf = nfp * n
                    if nf == N * m:
                        continue
                    b = c
                    e2 += (N * m - nf) ** 2 * b * b / 2
                    r2 += b * b / 2
            slope = row["cos"].get(f"1,{nhel}", 0.0) / rho
            out.append((rho, np.sqrt(e2), np.sqrt(r2), slope, row.get("iota", np.nan)))
        yield d, out


print("# Part A: M13 floors in E (rho in units of Delta)")
for fname, nfp, nhel, rmax in [("spec_B2b.jsonl", 2, 0, 0.3), ("spec_W15b.jsonl", 2, 0, 0.15),
                               ("spec_W075end.jsonl", 2, 0, 0.075), ("spec_W0375end.jsonl", 2, 0, 0.0375),
                               ("spec_QH_H1.jsonl", 4, 1, 0.5), ("spec_QW125.jsonl", 4, 1, 0.125)]:
    for d, out in m13(fname, nfp, nhel):
        inside = [o for o in out if o[0] <= rmax * (1 + 1e-9)]
        if not inside:
            continue
        Emax = max(o[1] for o in inside)
        edge = max(inside, key=lambda o: o[0])
        print(f"{fname:20s} nfp={nfp} N={nfp*nhel} Delta={d['DEL']:.4f} rho_max={rmax:<7} lines_in={len(inside)} "
              f"max_in E={Emax:.3e}  E/rho_max^4={Emax/rmax**4:.3e}  E/rho_max^3={Emax/rmax**3:.3e}  "
              f"E/rms(edge)={edge[1]/edge[2]:.2f}  slope b1/rho={edge[3]:+.4f}  iota={edge[4]:.4f}  "
              f"edge_rho={edge[0]:.4f} E_edge={edge[1]:.3e} eps_edge={abs(edge[3])*edge[0]:.4f}")

# ------------------------------------------------------------------ part B: public files


def E_of(rows, nfp, N, nth=256, nk=256):
    G = np.zeros((nth, nk), complex)
    for m, n, c, s in rows:
        k = -int(round(n)) // nfp
        G[int(m) % nth, k % nk] += (c - 1j * s)
    b = np.real(np.fft.ifft2(G) * G.size)
    v = 1.0 / b
    F = np.fft.fft2(v) / v.size
    m = np.fft.fftfreq(nth, 1 / nth)[:, None]
    k = np.fft.fftfreq(nk, 1 / nk)[None, :]
    n = -k * nfp
    w = (N * m - n) ** 2
    return np.sqrt(np.sum(w * np.abs(F) ** 2) / np.sum(np.abs(F) ** 2)), b.min(), b.max()


def stats(rows, nfp, N):
    B00 = [r[2] for r in rows if r[0] == 0 and r[1] == 0][0]
    off = [r for r in rows if not (r[1] == N * r[0])]
    rms = np.sqrt(sum((r[2] ** 2 + r[3] ** 2) / 2 for r in off)) / B00
    b1 = [np.hypot(r[2], r[3]) for r in rows if r[0] == 1 and r[1] == N]
    E, bmin, bmax = E_of(rows, nfp, N)
    return E, rms, (b1[0] / B00 if b1 else np.nan)


def geometry(name):
    f, _, kind = data.CONFIGS[name]
    d = netcdf_file(os.path.join(data.PUB, f), "r", mmap=False)
    v = d.variables
    if kind == "wout":
        R, a = float(v["Rmajor_p"].data), float(v["Aminor_p"].data)
    else:
        A = float(np.array(v["aspect_b"].data))
        xm, xn = np.array(v["ixm_b"].data), np.array(v["ixn_b"].data)
        R = float(np.array(v["rmnc_b"].data)[-1][(xm == 0) & (xn == 0)][0])
        a = R / A
    d.close()
    return R, a


S_TARGETS = (0.01, 0.05, 0.1, 0.25, 0.4, 0.5, 0.75, 0.95)
EXTRA = {"QAlp": ("wout_LandremanPaul2021_QA_lowres.nc", "X", "wout"),
         "QAreac": ("wout_LandremanPaul2021_QA_reactorScale_lowres_reference.nc", "X", "wout"),
         "QHreac": ("wout_LandremanPaul2021_QH_reactorScale_lowres_reference.nc", "X", "wout")}
data.CONFIGS.update(EXTRA)
print("\n# Part B: public configurations")
names = sys.argv[1:] or ["LPQA", "QAlp", "QAreac", "QHreac", "QHb5", "HSX", "NCSX", "LSP53", "QAasym", "LS54"]
for name in names:
    try:
        R, a = geometry(name)
        if data.CONFIGS[name][2] == "boozmn":
            allsurf = data.boozmn_surfaces(name)
            Sall = allsurf
        else:
            Sall = data.wout_surfaces(name, S_TARGETS)
        nfp = Sall[0]["nfp"]
        N = data.helicity(Sall[0]["rows"], nfp)
        res = []
        for srf in Sall:
            E, rms, b1 = stats(srf["rows"], nfp, N)
            res.append((srf["s"], srf["iota"], E, rms, b1, srf.get("roundtrip_rel_rms", np.nan),
                        srf.get("boozer_jac_rel_max", np.nan)))
        res = np.array(res)
        io0 = res[0, 1]
        print(f"## {name}: nfp={nfp} N={N:+d} R={R:.4f} a={a:.4f} A={R/a:.2f} iota(s0)={io0:+.4f} "
              f"iota(edge)={res[-1,1]:+.4f} w0=iota0-N={io0-N:+.4f} surfaces={len(res)}")
        idx = sorted(set(int(np.argmin(abs(res[:, 0] - st))) for st in S_TARGETS))
        for s, io, E, rms, b1, rt, jac in res[idx]:
            print(f"   s={s:.4f} r={np.sqrt(s):.3f} iota={io:+.4f} E={E:.3e} rms_off={rms:.3e} E/rms={E/rms:5.2f} "
                  f"b1/r={b1/np.sqrt(s):.4f}" + (f" [rt {rt:.1e} jac {jac:.1e}]" if np.isfinite(rt) else ""))
        Emin = res[:, 2].min()
        smin = res[np.argmin(res[:, 2]), 0]
        print(f"   E: first {res[0,2]:.3e} (s={res[0,0]:.4f}), min {Emin:.3e} at s={smin:.3f}, last {res[-1,2]:.3e} "
              f"(s={res[-1,0]:.4f}); rms over listed s of E {np.sqrt(np.mean(res[:,2]**2)):.3e}")
        sys.stdout.flush()
    except Exception as e:  # report and go on
        print(f"## {name}: FAILED {e!r}")
