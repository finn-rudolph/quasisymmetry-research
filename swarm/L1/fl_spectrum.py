"""Secondary QS check without surfaces fitting: in a vacuum field B = grad Phi, Phi = G phi + chi, the Boozer toroidal
angle is phi_B = Phi/G. Trace field lines with phi_B as time (dx/dphi_B = G B/|B|^2, RK4); along a line on an
irrational surface theta_B = theta0 + iota phi_B, so |B|(phi_B) = sum_mn b_mn cos((m iota - n NFP) phi_B + phase).
Fit iota (refined) and the amplitudes |b_mn| by least squares; breaking = max_{n != 0} |b_mn| / b_00 (QA helicity
M=1,N=0; for QH the symmetric modes are those with n = m * N_hel, given by argument).
usage: fl_spectrum.py NAME SOLFILE [rho list] [transits] [nhel]"""
import sys, numpy as np
from vac import load, images
name, solf = sys.argv[1], sys.argv[2]
rhos = [float(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0.2, 0.5, 0.8]
ntr = int(sys.argv[4]) if len(sys.argv) > 4 else 200
nhel = int(sys.argv[5]) if len(sys.argv) > 5 else 0       # symmetric modes: n = nhel * m (QA: 0; QH: -1 or 1, found by a scan if 9)
D = load(name); NFP = int(D["NFP"])
S = np.load(solf)
G = float(S["G"]); ys = S["ys"]
c = S["c"] if "c" in S.files else S["cN"] + S["V"] @ S["a"]
ims, sg = images(ys, NFP)
Y = ims.reshape(-1, 3); W = (sg[:, None] * c[None]).ravel()


def Bfield(x):                         # x [L,3]
    d = x[:, None, :] - Y[None]
    r = np.sqrt(np.sum(d * d, -1))
    Bc = -np.einsum('lsc,ls->lc', d, W[None] / r ** 3)
    R2 = x[:, 0] ** 2 + x[:, 1] ** 2
    return Bc + G * np.stack([-x[:, 1] / R2, x[:, 0] / R2, 0 * R2], 1)


def rhs(x):
    B = Bfield(x)
    return G * B / np.sum(B * B, 1)[:, None], B


# starting points: DESC (rho, theta=0, zeta=0) points
from vac import fourier_surface
x0 = []
for r in rhos:
    m = np.where(D["rho"] == r)[0]
    j = m[np.argmin(D["zeta"][m])]
    x0.append(D["X"][j])
x = np.array(x0)
nstep = 128                            # per field period in phi_B
h = 2 * np.pi / NFP / nstep
T = ntr * NFP * nstep
Bs = np.zeros((T, len(rhos)))
for t in range(T):
    k1, B = rhs(x)
    Bs[t] = np.linalg.norm(B, axis=1)
    k2, _ = rhs(x + 0.5 * h * k1); k3, _ = rhs(x + 0.5 * h * k2); k4, _ = rhs(x + h * k3)
    x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
ph = h * np.arange(T)
win = np.sin(np.pi * np.arange(T) / T) ** 2


def fit(sig, iota, M=6, Nn=4):
    cols, lab = [np.ones_like(ph)], [(0, 0)]
    for m in range(0, M + 1):
        for n in range(-Nn, Nn + 1):
            if m == 0 and n <= 0:
                continue
            om = m * iota - n * NFP
            cols += [np.cos(om * ph), np.sin(om * ph)]; lab += [(m, n), (m, n)]
    A = np.array(cols).T
    co, *_ = np.linalg.lstsq(A * win[:, None], sig * win, rcond=None)
    res = np.sqrt(np.mean(((A @ co - sig) * win) ** 2))
    amp = {}
    for (m, n), v in zip(lab, co):
        amp[(m, n)] = amp.get((m, n), 0) + v * v
    return {k: np.sqrt(v) for k, v in amp.items()}, res


for i, r in enumerate(rhos):
    sig = Bs[:, i]
    # iota from the largest FFT peak of the m=1 symmetric line, refined by minimising the fit residual
    # iota: coarse scan of the fit residual over (0, 2), then refinement
    F = np.abs(np.fft.rfft((sig - sig.mean()) * win)); frq = 2 * np.pi * np.fft.rfftfreq(T, h)
    pk = frq[np.argsort(F)[::-1][:4]]
    cand = [s * f + k * NFP for f in pk for s in (1, -1) for k in range(-3, 4)]
    cand = [cc for cc in cand if 0.02 < cc < NFP / 2]
    io = cand[np.argmin([fit(sig, cc, 2, 2)[1] for cc in cand])]
    for dd in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8):
        cand = io + dd * np.arange(-10, 11)
        io = cand[np.argmin([fit(sig, cc, 3, 2)[1] for cc in cand])]
    amp, res = fit(sig, io)
    b00 = amp[(0, 0)]
    nh = nhel
    if nhel == 9:
        nh = max((-1, 1), key=lambda q: amp[(1, q)])
    sym = {k: v for k, v in amp.items() if k[1] == nh * k[0] and k != (0, 0)}
    brk = {k: v for k, v in amp.items() if k[1] != nh * k[0]}
    kb = max(brk, key=brk.get)
    print(f"rho {r}: helicity n=%d*m, iota {io:.8f}" % nh + f" B00 {b00:.5f} | largest symmetric {max(sym.values())/b00:.2e} | breaking max {brk[kb]/b00:.2e} at (m,n)={kb}"
          f" | fit residual {res/b00:.1e}", flush=True)
    top = sorted(brk, key=brk.get)[::-1][:5]
    print("    top breaking (m,n): amp/B00 [omega = m iota - n NFP]: " + ", ".join("(%d,%d): %.1e [%.2f]" % (k[0], k[1], brk[k] / b00, k[0] * io - k[1] * NFP) for k in top), flush=True)
