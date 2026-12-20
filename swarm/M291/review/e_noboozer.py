"""Referee check (M291): the two-term residual E = ||K(1/B)||/||1/B|| in the Boozer measure, computed from wout
data WITHOUT a Boozer transform. In Boozer coordinates (psi = Phi/2pi), with D = G + iota I:
   B.grad f = (B^2/D)(iota f_th + f_ph),   B x grad psi . grad f = (B^2/D)(G f_th - I f_ph),
so f_th, f_ph follow from two coordinate-free derivatives evaluated in VMEC coordinates (s,u,v):
   B.grad f = B^u f_u + B^v f_v,   B x grad psi . grad f = (psi'/sqrt g)(B_v f_u - B_u f_v),  psi' = <sqrt g B^v>.
K f = N f_th + f_ph; K(1/B) = -K B / B^2. Boozer area element dth_B dph_B = |sqrt g| B^2 / (psi' D) du dv.
E^2 = sum w (K B)^2 / B^4 / sum w / B^2,  w = |sqrt g| B^2.
Usage: python e_noboozer.py <wout> <N_full> [nu nv]"""
import sys
import numpy as np
from scipy.io import netcdf_file

f = sys.argv[1]; Nf = int(sys.argv[2])
nu = int(sys.argv[3]) if len(sys.argv) > 3 else 128
nv = int(sys.argv[4]) if len(sys.argv) > 4 else 128
d = netcdf_file(f, "r", mmap=False); V = d.variables
g = lambda k: np.array(V[k].data)
ns = int(g("ns")); nfp = int(g("nfp"))
xm = g("xm_nyq").astype(float); xn = g("xn_nyq").astype(float)
iotas = g("iotas")
u = 2 * np.pi * np.arange(nu) / nu
v = 2 * np.pi * np.arange(nv) / (nv * nfp)
A = xm[:, None, None] * u[None, :, None] - xn[:, None, None] * v[None, None, :]
C = np.cos(A); S = np.sin(A)
print(f"# {f.split('/')[-1]} ns={ns} nfp={nfp} N={Nf} grid {nu}x{nv} (one period)")
print("#   s        iota      E          I/G        psi'chk   E_QSframe")
for js in list(range(1, ns, max(1, (ns - 1) // 12))) + [ns - 1]:
    s = (js - 0.5) / (ns - 1)
    ev = lambda key: np.tensordot(g(key)[js], C, 1)
    bm = g("bmnc")[js]
    B = np.tensordot(bm, C, 1)
    Bu = np.tensordot(-xm * bm, S, 1)
    Bv = np.tensordot(xn * bm, S, 1)
    sg = ev("gmnc"); Bsu = ev("bsubumnc"); Bsv = ev("bsubvmnc"); Bpu = ev("bsupumnc"); Bpv = ev("bsupvmnc")
    k00 = (xm == 0) & (xn == 0)
    I = float(g("bsubumnc")[js][k00][0]); G = float(g("bsubvmnc")[js][k00][0])
    io = float(iotas[js])
    psip = np.mean(sg * Bpv)
    chk = np.mean(sg * Bpu) / psip / io  # <sqrt g B^u> = iota psi'
    D = G + io * I
    P = D * (Bpu * Bu + Bpv * Bv) / B ** 2           # iota f_th + f_ph
    Q = D * (psip / sg) * (Bsv * Bu - Bsu * Bv) / B ** 2  # G f_th - I f_ph
    fth = (Q + I * P) / D
    fph = P - io * fth
    KB = Nf * fth + fph
    w = np.abs(sg) * B ** 2
    E = np.sqrt(np.sum(w * KB ** 2 / B ** 4) / np.sum(w / B ** 2))
    print(f"  {s:.4f}  {io:+.5f}  {E:.4e}  {I/G:+.2e}  {chk:.6f}")
d.close()
