"""Referee check (M291): E and eps_B on boozmn surfaces, own evaluation (direct sums, no FFT grid reuse).
Usage: python e_boozmn.py <boozmn> <N_full>"""
import sys
import numpy as np
from scipy.io import netcdf_file
d = netcdf_file(sys.argv[1], "r", mmap=False); V = d.variables; Nf = int(sys.argv[2])
xm = np.array(V["ixm_b"].data).astype(float); xn = np.array(V["ixn_b"].data).astype(float)
bm = np.array(V["bmnc_b"].data); jl = np.array(V["jlist"].data); ns = int(np.array(V["ns_b"].data))
nfp = int(np.array(V["nfp_b"].data))
th = 2 * np.pi * np.arange(96) / 96; ph = 2 * np.pi * np.arange(96) / (96 * nfp)
A = xm[:, None, None] * th[None, :, None] - xn[:, None, None] * ph[None, None, :]
C = np.cos(A); S = np.sin(A)
k1 = (xm == 1) & (xn == Nf); k0 = (xm == 0) & (xn == 0)
for i in [0, len(jl) // 4, len(jl) // 2, 3 * len(jl) // 4, len(jl) - 1]:
    s = (jl[i] - 1.5) / (ns - 1)
    B = np.tensordot(bm[i], C, 1)
    KB = np.tensordot(-(Nf * xm - xn) * bm[i], S, 1)   # (N d_th + d_ph) cos(m th - n ph)
    E = np.sqrt(np.mean(KB ** 2 / B ** 4) / np.mean(1 / B ** 2))
    eps = abs(bm[i][k1][0]) / bm[i][k0][0]
    print(f"s={s:.4f}  E={E:.4e}  eps_B={eps:.4f}  E/eps^4={E/eps**4:.3f}  E/eps^3={E/eps**3:.3f}")
