"""M291 brief first test: two-term residual E_{1,N}(s) on public boozmn files and its
small-radius power law. E^2 = sum (N m - M n)^2 |(1/b)_mn|^2 / sum |(1/b)_mn|^2 (X166 result.md,
'Compare like quantities'), M=1, N from the dominant m=1 wave, n in full-turn units.
Grid synthesis by inverse FFT. Float64, no error bars.
Run: SW_CORES=18-19 SW_MEM_GB=1 swarm/sw run M291 swarm/M291/brief/escale.py LPQA NCSX LSP53 QAasym"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "M182"))
import data  # noqa: E402

def E_of(surf, nth=256, nk=256):
    rows = np.array(surf["rows"], float)
    nfp = surf["nfp"]; N = data.helicity(surf["rows"], nfp)
    G = np.zeros((nth, nk), complex)          # b = Re sum G[m,k] e^{i(m th + k nfp ph)}
    for m, n, c, s in rows:
        k = -int(round(n)) // nfp             # e^{i(m th - n ph)} = e^{i(m th + k nfp ph)}, k = -n/nfp
        G[int(m) % nth, k % nk] += (c - 1j*s)
    b = np.real(np.fft.ifft2(G) * G.size)
    v = 1.0 / b
    F = np.fft.fft2(v) / v.size
    m = np.fft.fftfreq(nth, 1/nth)[:, None]
    k = np.fft.fftfreq(nk, 1/nk)[None, :]
    n = -k*nfp
    w = (N*m - n)**2
    return np.sqrt(np.sum(w*np.abs(F)**2)/np.sum(np.abs(F)**2)), N, b.min(), b.max()

for name in sys.argv[1:]:
    S = data.boozmn_surfaces(name)
    out = []
    for srf in S:
        E, N, bmin, bmax = E_of(srf)
        out.append((srf["s"], srf["iota"], E, bmin, bmax))
    out = np.array(out)
    print(f"# {name}: nfp={S[0]['nfp']} N={N} surfaces={len(S)} rows={len(S[0]['rows'])}")
    for s, io, E, b0, b1 in out[:: max(1, len(out)//12)]:
        print(f"  s={s:.4f} r={np.sqrt(s):.4f} iota={io:.4f} E={E:.3e}  b in [{b0:.3f},{b1:.3f}]")
    r = np.sqrt(out[:, 0]); E = out[:, 2]
    for lo, hi in [(0.0, 0.2), (0.2, 0.4), (0.4, 0.7), (0.7, 1.0)]:
        sel = (r > lo) & (r <= hi) & (E > 0)
        if sel.sum() > 3:
            p = np.polyfit(np.log(r[sel]), np.log(E[sel]), 1)
            print(f"  fit r in ({lo},{hi}]: E ~ {np.exp(p[1]):.3e} r^{p[0]:.2f}  (n={sel.sum()})")
    print(f"  E/r^4 at outermost: {E[-1]/r[-1]**4:.3e}; min over s of E/r^4: {np.min(E/r**4):.3e}")
    sys.stdout.flush()
