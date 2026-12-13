"""M182 inputs: Boozer spectra of public equilibria, one surface at a time.

Surface record: dict(name, s, iota, nfp, N, rows) with rows [m, n, C, S] for
C cos(m th - n ph) + S sin(m th - n ph), n in full-turn units, Boozer angles.

boozmn files are read directly. wout files go through an own VMEC->Boozer
transform (vmec_boozer) with two checks: roundtrip of |B| and the Boozer
Jacobian identity sqrt(g_B) = (G + iota I)/B^2 (with psi = toroidal flux/2pi).
"""
import hashlib
import warnings
from pathlib import Path

import numpy as np
from scipy.io import netcdf_file

HERE = Path(__file__).resolve().parent
PUB = HERE / "scratch" / "public"

CONFIGS = {
    # name: (file, set, kind)
    "NCSX": ("boozmn_li383_1.4m_manySurfs.nc", "F", "boozmn"),
    "LSP53": ("boozmn_LandremanSenguptaPlunk_section5p3.nc", "F", "boozmn"),
    "QAasym": ("boozmn_50_surfs_QA_asym_sims_booz_20.nc", "F", "boozmn"),
    "HSX": ("wout_hsx.nc", "F", "wout"),
    "QHb5": ("wout_20220102-01-053-003_QH_nfp4_aspect6p5_beta0p05_iteratedWithSfincs_reference.nc", "F", "wout"),
    "LS54": ("wout_LandremanSengupta2019_section5.4_B2_A80_reference.nc", "F2", "wout"),
    "LPQA": ("boozmn_128_surfs_precise_QA_sims_booz_25.nc", "A", "boozmn"),
    "NCSXw": ("wout_ncsx.nc", "check", "wout"),
}
S_T = (0.2, 0.5, 0.8)
S_H = (0.1, 0.35, 0.65, 0.95)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _open(name):
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    return netcdf_file(PUB / CONFIGS[name][0], "r", mmap=False)


def _val(v, key):
    x = v[key].data
    return x.item() if np.ndim(x) == 0 else np.array(x)


def helicity(rows, nfp):
    """Signed N from the largest m=1 wave; QA if (1,0) dominates."""
    best = max((r for r in rows if r[0] == 1), key=lambda r: np.hypot(r[2], r[3]))
    n = int(best[1])
    if n % nfp:
        raise ValueError("first harmonic off the period lattice")
    return n


def make_rows(xm, xn, bc, bs, tol=0.0):
    rows = []
    for m, n, c, s in zip(xm, xn, bc, bs):
        m, n = int(m), int(n)
        if m == 0 and n < 0:          # fold to the frozen convention: m>0, or m=0 with n>=0
            n, s = -n, -s
        if m == 0 and n == 0:
            s = 0.0
        if abs(c) <= tol and abs(s) <= tol and (m or n):
            continue
        rows.append([m, n, float(c), float(s)])
    # merge duplicates produced by folding
    acc = {}
    for m, n, c, s in rows:
        a = acc.setdefault((m, n), [0.0, 0.0])
        a[0] += c
        a[1] += s
    return [[m, n, c, s] for (m, n), (c, s) in sorted(acc.items())]


# ---------------------------------------------------------------- boozmn

def boozmn_surfaces(name):
    d = _open(name)
    v = d.variables
    ns = int(_val(v, "ns_b"))
    nfp = int(_val(v, "nfp_b"))
    jl = np.array(_val(v, "jlist")).astype(int)
    xm = np.array(_val(v, "ixm_b"))
    xn = np.array(_val(v, "ixn_b"))
    bmnc = np.array(_val(v, "bmnc_b"))
    bmns = np.array(_val(v, "bmns_b")) if "bmns_b" in v else np.zeros_like(bmnc)
    iota = np.array(_val(v, "iota_b"))
    out = []
    for i, js in enumerate(jl):
        s = (js - 1.5) / (ns - 1)
        rows = make_rows(xm, xn, bmnc[i], bmns[i])
        out.append(dict(name=name, s=float(s), js=int(js), iota=float(iota[js - 1]), nfp=nfp, rows=rows))
    d.close()
    return out


# ---------------------------------------------------------------- wout -> Boozer

def vmec_boozer(name, js, mboz=40, nboz=24, nth=None, nze=None, check=True):
    """Own Boozer transform on VMEC half-grid surface js (1-based, 2..ns)."""
    d = _open(name)
    v = d.variables
    ns = int(_val(v, "ns"))
    nfp = int(_val(v, "nfp"))
    if int(_val(v, "lasym__logical__")):
        raise ValueError("asymmetric wout not supported here")
    xm = np.array(_val(v, "xm"))
    xn = np.array(_val(v, "xn"))
    xmn = np.array(_val(v, "xm_nyq"))
    xnn = np.array(_val(v, "xn_nyq"))
    i = js - 1
    lmns = np.array(_val(v, "lmns"))[i]
    bmnc = np.array(_val(v, "bmnc"))[i]
    bsu = np.array(_val(v, "bsubumnc"))[i]
    bsv = np.array(_val(v, "bsubvmnc"))[i]
    gmnc = np.array(_val(v, "gmnc"))[i]
    iota = float(np.array(_val(v, "iotas"))[i])
    phi_edge = float(np.array(_val(v, "phi"))[-1])
    d.close()
    s = (js - 1.5) / (ns - 1)
    nth = nth or 4 * mboz + 8
    nze = nze or 4 * nboz + 8
    th = 2 * np.pi * np.arange(nth) / nth
    ze = 2 * np.pi * np.arange(nze) / (nze * nfp)
    TH, ZE = np.meshgrid(th, ze, indexing="ij")

    def series(mm, nn, coef, kind):
        out = np.zeros_like(TH)
        dth = np.zeros_like(TH)
        dze = np.zeros_like(TH)
        for m, n, c in zip(mm, nn, coef):
            if c == 0:
                continue
            a = m * TH - n * ZE
            if kind == "cos":
                out += c * np.cos(a)
                dth += -m * c * np.sin(a)
                dze += n * c * np.sin(a)
            else:
                out += c * np.sin(a)
                dth += m * c * np.cos(a)
                dze += -n * c * np.cos(a)
        return out, dth, dze

    I = float(bsu[(xmn == 0) & (xnn == 0)][0])
    G = float(bsv[(xmn == 0) & (xnn == 0)][0])
    # w: d_th w = B_th - I, d_ze w = B_ze - G, sine series
    wmn = np.zeros_like(bsu)
    for k, (m, n) in enumerate(zip(xmn, xnn)):
        if m != 0:
            wmn[k] = bsu[k] / m
        elif n != 0:
            wmn[k] = -bsv[k] / n
    w, w_t, w_z = series(xmn, xnn, wmn, "sin")
    lam, lam_t, lam_z = series(xm, xn, lmns, "sin")
    B, _, _ = series(xmn, xnn, bmnc, "cos")
    gV, _, _ = series(xmn, xnn, gmnc, "cos")
    den = G + iota * I
    nu = (w - I * lam) / den
    nu_t = (w_t - I * lam_t) / den
    nu_z = (w_z - I * lam_z) / den
    thB = TH + lam + iota * nu
    zeB = ZE + nu
    jac = (1 + lam_t) * (1 + nu_z) + (iota - lam_z) * nu_t
    # Boozer cosine coefficients: (1/area) int B cos(m thB - n zeB) jac dth dze
    wgt = B * jac / (nth * nze)
    modes = [(m, n) for m in range(mboz + 1) for n in range(-nboz, nboz + 1) if m or n >= 0]
    rows = []
    E = np.exp(-1j * zeB * nfp)
    for m in range(mboz + 1):
        em = np.exp(1j * m * thB) * wgt
        for nn in range(-nboz, nboz + 1):
            if m == 0 and nn < 0:
                continue
            val = np.sum(em * E ** nn)
            fac = 1.0 if (m == 0 and nn == 0) else 2.0
            rows.append([m, nn * nfp, float(fac * val.real), float(fac * val.imag)])
    info = dict(name=name, s=float(s), js=int(js), iota=iota, nfp=nfp, G=G, I=I, mboz=mboz, nboz=nboz,
                grid=(nth, nze))
    if check:
        # roundtrip at mapped points
        rec = np.zeros_like(TH)
        for m, n, c, sn in rows:
            a = m * thB - n * zeB
            rec += c * np.cos(a) + sn * np.sin(a)
        info["roundtrip_rel_rms"] = float(np.sqrt(np.mean((rec - B) ** 2)) / np.sqrt(np.mean(B ** 2)))
        # Jacobian identity: |sqrt g_V| / (jac * |dpsi/ds|) = |G + iota I| / B^2, psi = Phi/(2 pi)
        dpsids = abs(phi_edge) / (2 * np.pi)
        lhs = np.abs(gV) / (np.abs(jac) * dpsids)
        rhs = abs(den) / B ** 2
        info["boozer_jac_rel_max"] = float(np.max(np.abs(lhs / rhs - 1)))
        info["sine_max_rel"] = float(max(abs(r[3]) for r in rows) / rows[0][2])
        info["jac_min"] = float(jac.min())
    return rows, info


def wout_surfaces(name, targets, **kw):
    d = _open(name)
    ns = int(_val(d.variables, "ns"))
    d.close()
    shalf = (np.arange(2, ns + 1) - 1.5) / (ns - 1)
    out = []
    for st in targets:
        js = int(2 + np.argmin(abs(shalf - st)))
        rows, info = vmec_boozer(name, js, **kw)
        rows = [[m, n, c, 0.0] for m, n, c, s in rows]   # stellarator symmetric: drop roundoff sines
        out.append(dict(rows=rows, **info))
    return out


def surfaces(name, targets, **kw):
    """Nearest available surface to each target s."""
    kind = CONFIGS[name][2]
    if kind == "boozmn":
        allsurf = boozmn_surfaces(name)
        ss = np.array([x["s"] for x in allsurf])
        res = []
        for st in targets:
            res.append(dict(allsurf[int(np.argmin(abs(ss - st)))]))
    else:
        res = wout_surfaces(name, targets, **kw)
    for r in res:
        r["N"] = helicity(r["rows"], r["nfp"])
        r["config"] = name
    return res


if __name__ == "__main__":
    import json
    import sys
    for name in sys.argv[1:] or list(CONFIGS):
        print(name, CONFIGS[name][0], sha256(PUB / CONFIGS[name][0])[:16])
        try:
            surf = surfaces(name, S_T + S_H)
        except Exception as e:  # report and go on
            print("  FAILED", repr(e))
            continue
        for r in surf:
            extra = {k: r[k] for k in ("roundtrip_rel_rms", "boozer_jac_rel_max", "sine_max_rel", "jac_min") if k in r}
            print(f"  s={r['s']:.4f} iota={r['iota']:+.5f} N={r['N']:+d} modes={len(r['rows'])}", json.dumps(extra))
