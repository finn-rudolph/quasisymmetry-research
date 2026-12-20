"""Direct check of kam.md K1-K2 for lambda = 0: extend a saved trace off the torus and trace field lines.

Input: out/trace_*.npz from trace.py (Boozer parametrisation x(theta,phi) of the torus S, kappa = I/G, G = 1).
The curl-free extension is B = grad Phi, Phi = phi + kappa theta + Phi~, Phi~ = sum_{k>=2} f_k rho^k in the
coordinates y = x(theta,phi) + rho n(theta,phi) (rho > 0 towards n = x_theta x x_phi/|.|), with Laplace's equation
    G^2 Phi_rr + (1/2) G G_r Phi_r + G d_i(adj^ij Phi_j) - (1/2) (d_i G) adj^ij Phi_j = 0,
g_ij(rho) = g_ij - 2 rho h_ij + rho^2 k_ij (first, second, third fundamental forms), G = det g(rho), adj = G g^-1.
The trace is band-limited first (|m| <= Mcut, |n| <= Ncut), products are truncated to the same grid.

Then field lines d(rho,theta)/dphi = (B^rho, B^theta)/B^phi are integrated from (rho0, 0, 0), and for each:
  iota(rho0): weighted Birkhoff average of d theta/d phi;
  psi^ = average of rho |grad psi|(theta,phi) along the line (first-order flux label; |grad psi| from the trace);
  the relative variation of rho |grad psi| along the line (it is O(rho) if the line lies on a torus psi = const);
  the difference of the averages of iota over the two halves of the run (small for a quasi-periodic line).
Twist estimate from the pair +-rho0:  (iota_+ - iota_-)/(psi^_+ - psi^_-), to compare with
T(0) = -2 (G + iota I) <tau_g/|grad psi|^2> computed from the trace.

Usage: swarm/sw run M289 swarm/M289/extend.py <file.npz> [Mcut] [Ncut] [K] [turns]
"""
import sys
import numpy as np
from scipy import ndimage

z = np.load(sys.argv[1])
Mcut = int(sys.argv[2]) if len(sys.argv) > 2 else 20
Ncut = int(sys.argv[3]) if len(sys.argv) > 3 else 3
K = int(sys.argv[4]) if len(sys.argv) > 4 else 10
turns = int(sys.argv[5]) if len(sys.argv) > 5 else 300
u, mA, mC = z['u'], z['mA'], z['mC']
eps, iota, R0, r0, mf, nf = (float(z[k]) for k in ('eps', 'iota', 'R0', 'r0', 'mf', 'nf'))
nA, nC = len(mA), len(mC)
a, c, kappa = u[:2 * nA], u[2 * nA:2 * nA + 2 * nC], u[-1]

Nt = 8 * Mcut
Np = max(16, 8 * Ncut)
th = 2 * np.pi * np.arange(Nt) / Nt
ph = 2 * np.pi * np.arange(Np) / Np
TH, PH = np.meshgrid(th, ph, indexing='ij')
kt = np.fft.fftfreq(Nt, 1.0 / Nt)[:, None]
kp = np.fft.fftfreq(Np, 1.0 / Np)[None, :]
# intermediate products are kept in |m| <= 2 Mcut, |n| <= 2 Ncut
mask = (np.abs(kt) <= 2 * Mcut) & (np.abs(kp) <= max(2 * Ncut, 1))


def synth(modes, coef):
    out = np.zeros_like(TH)
    n = len(modes)
    for k, (m, nn) in enumerate(modes):
        if m > Mcut or abs(nn) > Ncut:
            continue
        arg = m * TH + nn * PH
        out += coef[k] * np.cos(arg) + coef[n + k] * np.sin(arg)
    return out


def filt(f):
    return np.real(np.fft.ifft2(np.fft.fft2(f) * mask))


def dth(f):
    return np.real(np.fft.ifft2(1j * kt * mask * np.fft.fft2(f)))


def dph(f):
    return np.real(np.fft.ifft2(1j * kp * mask * np.fft.fft2(f)))


A, C = synth(mA, a), synth(mC, c)
t, p = TH + A, PH + C
r = r0 * (1 + eps * np.cos(mf * t - nf * p))
rho_c = R0 + r * np.cos(t)
x = np.stack([rho_c * np.cos(p), rho_c * np.sin(p), r * np.sin(t)])
x1 = np.stack([dth(x[i]) for i in range(3)])
x2 = np.stack([dph(x[i]) for i in range(3)])
nv = np.cross(x1, x2, axis=0)
area = np.sqrt(np.sum(nv**2, axis=0))
nv = nv / area
x11 = np.stack([dth(x1[i]) for i in range(3)])
x12 = np.stack([dph(x1[i]) for i in range(3)])
x22 = np.stack([dph(x2[i]) for i in range(3)])
n1 = np.stack([dth(nv[i]) for i in range(3)])
n2 = np.stack([dph(nv[i]) for i in range(3)])
dot = lambda p_, q_: np.sum(p_ * q_, axis=0)
g11, g12, g22 = dot(x1, x1), dot(x1, x2), dot(x2, x2)
h11, h12, h22 = dot(nv, x11), dot(nv, x12), dot(nv, x22)
k11, k12, k22 = dot(n1, n1), dot(n1, n2), dot(n2, n2)

# trace quantities and the twist formula
v = x2 + iota * x1
Y = x1 - kappa * x2
v2 = dot(v, v)
GI = 1 + iota * kappa
sqrtg = v2 / GI
gpsi = area / sqrtg
dvY = np.stack([dph(Y[i]) + iota * dth(Y[i]) for i in range(3)])
tau_g = -dot(nv, dvY) / np.sqrt(v2 * dot(Y, Y))
a1, a2 = np.mean(1 / gpsi**2), np.mean(tau_g / gpsi**2)
T0 = -2 * GI * a2
E1 = np.abs(dot(v, Y)).max() / r0**2
E2 = np.abs(v2 - v2.mean(axis=1, keepdims=True)).max() / r0**2
print("trace %s: eps = %g, band limit |m| <= %d, |n| <= %d, grid %dx%d, normal order K = %d" %
      (sys.argv[1], eps, Mcut, Ncut, Nt, Np, K))
print("band-limited trace: max|E1| = %.2e, max|E2| = %.2e; kappa = %.10f" % (E1, E2, kappa))
print("twist from the trace: T(0) = %.8f  (a1 = %.8f, a2 = %.8f)" % (T0, a1, a2))


# ---- series in rho: lists of arrays, index = power ----
def mul(p_, q_, deg):
    out = [np.zeros_like(TH) for _ in range(deg + 1)]
    for i, pi in enumerate(p_):
        if i > deg:
            break
        for j, qj in enumerate(q_):
            if i + j > deg:
                break
            out[i + j] = out[i + j] + pi * qj
    return out


def add(*ps):
    deg = max(len(p_) for p_ in ps)
    out = [np.zeros_like(TH) for _ in range(deg)]
    for p_ in ps:
        for i, pi in enumerate(p_):
            out[i] = out[i] + pi
    return out


def scal(s, p_):
    return [s * pi for pi in p_]


def dr(p_):
    return [(i + 1) * p_[i + 1] for i in range(len(p_) - 1)] or [np.zeros_like(TH)]


P11, P12, P22 = [g11, -2 * h11, k11], [g12, -2 * h12, k12], [g22, -2 * h22, k22]
Gp = add(mul(P11, P22, 4), scal(-1.0, mul(P12, P12, 4)))
G2 = mul(Gp, Gp, 8)
GGr = mul(Gp, dr(Gp), 7)
dG1 = [dth(q) for q in Gp]
dG2 = [dph(q) for q in Gp]
adj11, adj22, adj12 = P22, P11, scal(-1.0, P12)
zero = np.zeros_like(TH)
f = [zero.copy() for _ in range(K + 1)]


def numer(fl, deg):
    """series of adj^ij Phi_j, i = theta, phi"""
    P1 = [dth(q) for q in fl]
    P2 = [dph(q) for q in fl]
    P1[0] = P1[0] + kappa
    P2[0] = P2[0] + 1.0
    F1 = add(mul(adj11, P1, deg), mul(adj12, P2, deg))
    F2 = add(mul(adj12, P1, deg), mul(adj22, P2, deg))
    return F1, F2


for k in range(0, K - 1):
    F1, F2 = numer(f[:k + 1], k)
    divF = [dth(q1) + dph(q2) for q1, q2 in zip(F1, F2)]
    S = add(scal(0.5, mul(GGr, dr(f[:k + 2]), k)), mul(Gp, divF, k),
            scal(-0.5, mul(dG1, F1, k)), scal(-0.5, mul(dG2, F2, k)))
    acc = S[k].copy()
    for j in range(1, min(k, 8) + 1):
        acc += G2[j] * (k - j + 2) * (k - j + 1) * f[k - j + 2]
    f[k + 2] = filt(-acc / ((k + 2) * (k + 1) * G2[0]))

print("size of the normal coefficients: max|f_k| r0^k:", ["%d:%.1e" % (k, np.abs(f[k]).max() * r0**k)
                                                         for k in range(2, K + 1)])

# ---- field: series of B^rho and of the numerators, denominators ----
F1, F2 = numer(f, K)
Br = dr(f)
fields = [filt(q) for q in Br] + [filt(q) for q in F1] + [filt(q) for q in F2] + list(Gp) + [gpsi]
nBr, nF = len(Br), len(F1)
coefs = [ndimage.spline_filter(q, order=5, mode='grid-wrap') for q in fields]


def interp(q, tt, pp):
    return ndimage.map_coordinates(q, [np.mod(tt, 2 * np.pi) * (Nt / (2 * np.pi)),
                                       np.mod(pp, 2 * np.pi) * (Np / (2 * np.pi))], order=5, mode='grid-wrap',
                                   prefilter=False)


def horner(vals, rr):
    out = np.zeros_like(rr)
    for q in reversed(vals):
        out = out * rr + q
    return out


def rhs(rr, tt, pp):
    vals = [interp(q, tt, pp) for q in coefs[:-1]]
    br = horner(vals[:nBr], rr)
    b1 = horner(vals[nBr:nBr + nF], rr)
    b2 = horner(vals[nBr + nF:nBr + 2 * nF], rr)
    Gv = horner(vals[nBr + 2 * nF:], rr)
    return br * Gv / b2, b1 / b2          # d rho/d phi, d theta/d phi


steps = 128
for a_ in sys.argv:
    if a_.startswith("steps="):
        steps = int(a_[6:])
print("RK4 steps per toroidal turn: %d" % steps)
hph = 2 * np.pi / steps
rho0 = np.array([0.003, -0.003, 0.006, -0.006, 0.012, -0.012])
scan = [a_[5:] for a_ in sys.argv if a_.startswith("scan=")]
if scan:
    lo, hi, nsc = scan[0].split(",")
    rho0 = np.linspace(float(lo), float(hi), int(nsc))
rr, tt = rho0.copy(), np.zeros_like(rho0)
pp = 0.0
nst = turns * steps
tw = (np.arange(nst) + 0.5) / nst
w = np.exp(-1.0 / (tw * (1 - tw)))
w /= w.sum()
nh = nst // 2
twh = (np.arange(nh) + 0.5) / nh
wh = np.exp(-1.0 / (twh * (1 - twh)))
wh /= wh.sum()
iot = np.zeros_like(rho0)
iot_a = np.zeros_like(rho0)
iot_b = np.zeros_like(rho0)
psih = np.zeros_like(rho0)
lab_min = np.full_like(rho0, np.inf)
lab_max = np.full_like(rho0, -np.inf)
rmin, rmax = rho0.copy(), rho0.copy()
for s in range(nst):
    pv = np.full_like(rr, pp)
    k1r, k1t = rhs(rr, tt, pv)
    k2r, k2t = rhs(rr + 0.5 * hph * k1r, tt + 0.5 * hph * k1t, pv + 0.5 * hph)
    k3r, k3t = rhs(rr + 0.5 * hph * k2r, tt + 0.5 * hph * k2t, pv + 0.5 * hph)
    k4r, k4t = rhs(rr + hph * k3r, tt + hph * k3t, pv + hph)
    dthe = hph * (k1t + 2 * k2t + 2 * k3t + k4t) / 6
    lab = rr * interp(coefs[-1], tt, pv)
    iot += w[s] * dthe / hph
    if s < nh:
        iot_a += wh[s] * dthe / hph
    elif s < 2 * nh:
        iot_b += wh[s - nh] * dthe / hph
    psih += w[s] * lab
    lab_min, lab_max = np.minimum(lab_min, lab), np.maximum(lab_max, lab)
    rr = rr + hph * (k1r + 2 * k2r + 2 * k3r + k4r) / 6
    tt = tt + dthe
    pp += hph
    rmin, rmax = np.minimum(rmin, rr), np.maximum(rmax, rr)

print("%9s %14s %14s %12s %12s %22s" % ("rho0", "iota", "psi^", "var(label)", "half-half", "rho range"))
for i in range(len(rho0)):
    print("%9.4f %14.10f %14.6e %12.2e %12.1e    [%.5f, %.5f]" %
          (rho0[i], iot[i], psih[i], (lab_max[i] - lab_min[i]) / abs(psih[i]), abs(iot_a[i] - iot_b[i]),
           rmin[i], rmax[i]))
print("(half-half: difference of the weighted averages of iota over the two halves of the run; it is small"
      " for a quasi-periodic line)")
if scan:
    # scan across a rational: a plateau of iota marks an island chain
    print("scan: rho0, iota, iota - 2/3, d iota/d psi^ between neighbours, half-half")
    for i in range(len(rho0)):
        sl = (iot[i] - iot[i - 1]) / (psih[i] - psih[i - 1]) if i > 0 else float('nan')
        print("%.7f %.10f %+.3e %10.4f %.1e" % (rho0[i], iot[i], iot[i] - 2.0 / 3, sl, abs(iot_a[i] - iot_b[i])))
    sys.exit(0)
ok = True
est = []
for i in range(0, len(rho0), 2):
    Te = (iot[i] - iot[i + 1]) / (psih[i] - psih[i + 1])
    mid = 0.5 * (iot[i] + iot[i + 1])
    est.append(Te)
    print("pair rho0 = +-%.4f: twist estimate %.6f (formula %.6f, ratio - 1 = %.2e); mean iota - iota_S = %.2e" %
          (rho0[i], Te, T0, Te / T0 - 1, mid - iota))
# Richardson in rho0^2 from the two smallest pairs
Tx = (4 * est[0] - est[1]) / 3
print("extrapolated to rho0 = 0 (error O(rho0^2) assumed): %.6f, ratio to the formula - 1 = %.2e" % (Tx, Tx / T0 - 1))
ok = abs(Tx / T0 - 1) < 5e-3
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 3)
