"""Debug/validation for jet_indep.py: residual of the exact rigid motions (n = 1) as jets."""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from jet_indep import build, smul, sdt, dth

def series_inv(a):
    K = a.shape[0] - 1
    out = np.zeros_like(a); out[0] = 1 / a[0]
    for k in range(1, K + 1):
        out[k] = -sum(a[i] * out[k - i] for i in range(1, k + 1)) / a[0]
    return out

M, j = int(sys.argv[1]), int(sys.argv[2])
A, chk, geo = build('sol', (1.3, 1.8), 1, M, j, 0.03)
Rs, Zs, D, th, us, ms = geo['Rs'], geo['Zs'], geo['D'], geo['th'], geo['uscale'], geo['ms']
Rt, Zt, Rth, Zth = sdt(Rs), sdt(Zs), dth(Rs), dth(Zs)
iD, iR = series_inv(D), series_inv(Rs)
# translation e^{i phi}(e_R + i e_phi): W_R = 1, W_Z = 0, W_phi = i
# rotation about the x-axis + i about the y-axis: Omega x r with Omega = (1, i, 0): in cylindrical comps e^{i phi}(-i Z ... )
def contra(WR, WZ, Wphi):
    Wt = smul(Zth, WR) - smul(Rth, WZ); Wt = smul(Wt, iD)
    Wh = -smul(Zt, WR) + smul(Rt, WZ); Wh = smul(Wh, iD)
    Wp = smul(Wphi, iR)
    return Wt, Wh, Wp
one = np.zeros_like(Rs); one[0] = 1
zero = np.zeros_like(Rs)
cases = {'translation': (one + 0j, zero + 0j, 1j * one)}
# Omega = e_x + i e_y ; Omega x r, r = (R cos, R sin, Z): (Z*(i), ...) compute in Cartesian then project:
# Omega x r = (Oy Z - Oz y, Oz x - Ox Z, Ox y - Oy x) = (i Z, -Z, y - i x) with x = R cos p, y = R sin p
# e_R comp: cos p (iZ) + sin p (-Z) = i Z e^{i p}... (cos p * i - sin p) Z = i Z (cos p + i sin p) = i Z e^{ip}
# e_phi comp: -sin p (iZ) + cos p (-Z) = -Z (cos p + i sin p) = -Z e^{ip}
# e_Z comp: R sin p - i R cos p = -i R e^{ip}
cases['rotation'] = (1j * Zs + 0j, -1j * Rs + 0j, -Zs + 0j)
for name, (WR, WZ, Wphi) in cases.items():
    comps = contra(WR, WZ, Wphi)
    x = []
    for cc, W in zip('thp', comps):
        for i in range(j + 1):
            coef = np.fft.fft(W[i]) / th.size           # Fourier coefficients
            fm = np.array([coef[m % th.size] for m in ms])
            x.append(fm / us[cc])
    x = np.concatenate(x)
    res = np.linalg.norm(A @ x) / np.linalg.norm(x)
    print(f"{name}: |A x|/|x| = {res:.3e}  (M={M}, j={j}; Fourier tail |x_M|/|x|max = {np.abs(x).reshape(-1, ms.size)[:, [0, -1]].max()/np.abs(x).max():.1e})")
