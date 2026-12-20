"""REFEREE COPY (harm_check.py): lane extend.py up to the field set-up, then an independent
Cartesian check that Phi = phi + kappa theta + sum f_k rho^k is harmonic (4th-order finite-difference Laplacian
in Cartesian coordinates, points located by Newton on y = x(theta,phi) + rho n(theta,phi), all surface data
by exact trigonometric interpolation of the grids, without the lane's derivative mask).
Usage: harm_check.py <npz> Mcut Ncut K [turns, unused] [h]
Original docstring follows.

Direct check of kam.md K1-K2 for lambda = 0: extend a saved trace off the torus and trace field lines.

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



# ---- referee addition ----
kt_ = np.fft.fftfreq(Nt, 1.0 / Nt)
kp_ = np.fft.fftfreq(Np, 1.0 / Np)
Xh = [np.fft.fft2(x[i]) / (Nt * Np) for i in range(3)]
Nh = [np.fft.fft2(nv[i]) / (Nt * Np) for i in range(3)]
Fh = [np.fft.fft2(q) / (Nt * Np) for q in f]
spec_tail = max(np.abs(q[np.abs(kt_) >= Nt // 2 - 8, :]).max() for q in Xh + Nh)
spec_tail2 = max(np.abs(q[:, np.abs(kp_) >= Np // 2 - 2]).max() for q in Xh + Nh)
print("largest |coefficient| of x, n within 8 (poloidal) / 2 (toroidal) of the grid Nyquist: %.1e / %.1e"
      % (spec_tail, spec_tail2))


def feval(Fq, th, ph, dt=0, dp=0):
    et = np.exp(1j * kt_ * th) * (1j * kt_)**dt
    ep = np.exp(1j * kp_ * ph) * (1j * kp_)**dp
    return np.real(et @ Fq @ ep)


def vec(Fl, th, ph, dt=0, dp=0):
    return np.array([feval(q, th, ph, dt, dp) for q in Fl])


def locate(y, q0):
    q = np.array(q0, dtype=float)
    for it in range(30):
        r_, t_, p_ = q
        F = vec(Xh, t_, p_) + r_ * vec(Nh, t_, p_) - y
        if np.abs(F).max() < 1e-15:
            break
        Jm = np.column_stack([vec(Nh, t_, p_), vec(Xh, t_, p_, 1, 0) + r_ * vec(Nh, t_, p_, 1, 0),
                              vec(Xh, t_, p_, 0, 1) + r_ * vec(Nh, t_, p_, 0, 1)])
        q = q - np.linalg.solve(Jm, F)
    return q


def Phi(q, kmax):
    r_, t_, p_ = q
    val = p_ + kappa * t_
    for k in range(2, kmax + 1):
        val += feval(Fh[k], t_, p_) * r_**k
    return val


hfd = float(sys.argv[6]) if len(sys.argv) > 6 else 2e-3
print("4th-order Cartesian Laplacian of Phi, h = %.0e; 'scale' = sum_i |d_ii Phi|" % hfd)
print("%7s %7s %8s %12s %12s %12s %12s" % ("theta", "phi", "rho", "Lap(K)", "Lap(K-2)", "Lap(2)", "scale"))
worst = 0.0
for t0 in (0.3, 1.7, 3.1, 4.4):
    for p0 in (0.2, 2.5):
        for r0_ in (0.0, 0.006, -0.006, 0.012, -0.012):
            y0 = vec(Xh, t0, p0) + r0_ * vec(Nh, t0, p0)
            q0 = np.array([r0_, t0, p0])
            out = []
            for kmax in (K, K - 2, 2):
                lap, scale = 0.0, 0.0
                c0 = Phi(q0, kmax)
                for i in range(3):
                    e = np.zeros(3)
                    e[i] = 1.0
                    vals = [Phi(locate(y0 + s_ * hfd * e, q0), kmax) for s_ in (-2, -1, 1, 2)]
                    d2 = (-vals[0] + 16 * vals[1] - 30 * c0 + 16 * vals[2] - vals[3]) / (12 * hfd**2)
                    lap += d2
                    scale += abs(d2)
                out.append((lap, scale))
            worst = max(worst, abs(out[0][0]) / out[0][1])
            print("%7.2f %7.2f %8.4f %12.3e %12.3e %12.3e %12.3e" % (t0, p0, r0_, out[0][0], out[1][0], out[2][0],
                                                                    out[0][1]))
print("largest |Lap(K)|/scale: %.2e" % worst)

# optional: residual on a 24 x 8 angular grid at fixed rho, and its low Fourier modes (argv[7] = rho)
if len(sys.argv) > 7:
    rg = float(sys.argv[7])
    nt_, np_ = 24, 8
    res = np.zeros((nt_, np_))
    for i in range(nt_):
        for j in range(np_):
            t0, p0 = 2 * np.pi * i / nt_, 2 * np.pi * j / np_
            y0 = vec(Xh, t0, p0) + rg * vec(Nh, t0, p0)
            q0 = np.array([rg, t0, p0])
            c0 = Phi(q0, K)
            lap = 0.0
            for d in range(3):
                e = np.zeros(3)
                e[d] = 1.0
                vals = [Phi(locate(y0 + s_ * hfd * e, q0), K) for s_ in (-2, -1, 1, 2)]
                lap += (-vals[0] + 16 * vals[1] - 30 * c0 + 16 * vals[2] - vals[3]) / (12 * hfd**2)
            res[i, j] = lap
    Rh = np.fft.fft2(res) / (nt_ * np_)
    print("grid residual at rho = %g: max %.2e, rms %.2e" % (rg, np.abs(res).max(), np.sqrt(np.mean(res**2))))
    for (m, n) in ((0, 0), (1, 0), (2, 0), (2, 1), (3, 2), (1, 1), (4, 2)):
        print("   |mode (m,n) = (%d,%d)| = %.2e" % (m, n, 2 * abs(Rh[m, -n if n else 0]) if (m, n) != (0, 0) else abs(Rh[0, 0])))
