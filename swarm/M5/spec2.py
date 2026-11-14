"""Validation of the Boozer breaking of an exact vacuum field B = G grad(phi) + grad(chi) (vac.py sources) on
independent field lines (M5; adapted from swarm/L1/fl_spectrum.py).  Vacuum => phi_B = Phi/G; lines are traced
with phi_B as time (RK4, NSTEP steps per field period) and |B|(phi_B) is fitted by
sum_mn b_mn cos((m iota - n NFP) phi_B + phase), m <= M, |n| <= N (iota refined to 1e-9).
Start points (env SPEC_AXIS=1: relative to the actual magnetic axis, axis.py): phi = PHI0 (default 0), outboard, R = R_axis + s (R_bdy - R_axis), Z = 0 for PHI0 = 0, otherwise the
point at fraction s on the segment from the axis to the boundary point at theta = 0 of the plane phi = PHI0.
Prints per line: iota, max breaking / B00, rms breaking (sqrt of the sum of squares of all non-symmetric amplitudes)
/ B00, top modes, fit residual.  Appends a json line to OUT if given.
usage: spec2.py NAME FILE "s1,s2,.." transits nhel [NSTEP] [PHI0] [OUT]"""
import sys, json, time, numpy as np
from vac import load, images, fourier_surface
name, solf = sys.argv[1], sys.argv[2]
ss = [float(v) for v in sys.argv[3].split(",")]
ntr = int(sys.argv[4]); nhel = int(sys.argv[5])
NSTEP = int(sys.argv[6]) if len(sys.argv) > 6 else 128
PHI0 = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
OUT = sys.argv[8] if len(sys.argv) > 8 else None
t0 = time.time()
D = load(name); NFP = int(D["NFP"])
S = np.load(solf)
G = float(S["G"]); ys = S["ys"]; c = S["c"]
ims, sg = images(ys, NFP)
Y = ims.reshape(-1, 3); W = (sg[:, None] * c[None]).ravel()


def Bfield(x):
    d = x[:, None, :] - Y[None]
    r = np.sqrt(np.sum(d * d, -1))
    Bc = -np.einsum('lsc,ls->lc', d, W[None] / r ** 3)
    R2 = x[:, 0] ** 2 + x[:, 1] ** 2
    return Bc + G * np.stack([-x[:, 1] / R2, x[:, 0] / R2, 0 * R2], 1)


def rhs(x):
    B = Bfield(x)
    return G * B / np.sum(B * B, 1)[:, None], B


def axis_RZ(phi):
    m = D["Ra_modes"][:, 2]; R = np.sum(D["Ra_n"] * np.where(m >= 0, np.cos(np.abs(m) * NFP * phi), np.sin(np.abs(m) * NFP * phi)))
    m = D["Za_modes"][:, 2]; Z = np.sum(D["Za_n"] * np.where(m >= 0, np.cos(np.abs(m) * NFP * phi), np.sin(np.abs(m) * NFP * phi)))
    return R, Z


Ra, Za = axis_RZ(PHI0)
(Rb,), (Zb,) = fourier_surface(D, np.zeros(1), np.full(1, PHI0))
import os
if os.environ.get("SPEC_AXIS") and PHI0 == 0:            # lines relative to the actual magnetic axis (axis.py)
    import jax.numpy as jnp
    from axis import make_axis_finder
    find, _ = make_axis_finder(jnp.array(Y), jnp.array(np.repeat(sg, ys.shape[0])), ys.shape[0], NFP, G)
    p_, ares_, _ = find(jnp.array(c), [Ra, 0.0])
    print(f"actual axis at phi=0: R {p_[0]:.8f} Z {p_[1]:.1e} (shift {(p_[0] - Ra) / (Rb[0] - Ra):+.4f} Delta); lines at R_ax + s Delta", flush=True)
    Rb = Rb + (p_[0] - Ra); Ra, Za = p_[0], p_[1]
x = np.array([[(Ra + s * (Rb[0] - Ra)) * np.cos(PHI0), (Ra + s * (Rb[0] - Ra)) * np.sin(PHI0), Za + s * (Zb[0] - Za)] for s in ss])
h = 2 * np.pi / NFP / NSTEP
T = ntr * NFP * NSTEP
Bs = np.zeros((T, len(ss)))
for t in range(T):
    k1, B = rhs(x)
    Bs[t] = np.linalg.norm(B, axis=1)
    k2, _ = rhs(x + 0.5 * h * k1); k3, _ = rhs(x + 0.5 * h * k2); k4, _ = rhs(x + h * k3)
    x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
ph = h * np.arange(T)
win = np.sin(np.pi * np.arange(T) / T) ** 2


def fit(sig, iota, M=8, Nn=5):
    cols, lab = [np.ones_like(ph)], [(0, 0)]
    for m in range(0, M + 1):
        for n in range(-Nn, Nn + 1):
            if m == 0 and n <= 0:
                continue
            om = m * iota - n * NFP
            cols += [np.cos(om * ph), np.sin(om * ph)]; lab += [(m, n), (m, n)]
    A = np.array(cols).T
    co, *_ = np.linalg.lstsq(A * win[:, None], sig * win, rcond=None)
    res = np.sqrt(np.sum(((A @ co - sig) * win) ** 2) / np.sum(win ** 2))
    amp = {}
    for (m, n), v in zip(lab, co):
        amp[(m, n)] = amp.get((m, n), 0) + v * v
    return {k: np.sqrt(v) for k, v in amp.items()}, res


rows = []
for i, s in enumerate(ss):
    sig = Bs[:, i]
    F = np.abs(np.fft.rfft((sig - sig.mean()) * win)); frq = 2 * np.pi * np.fft.rfftfreq(T, h)
    pk = frq[np.argsort(F)[::-1][:4]]
    cand = [sg_ * f + k * NFP for f in pk for sg_ in (1, -1) for k in range(-3, 4)]
    cand = [cc for cc in cand if 0.02 < cc < NFP / 2]
    io = cand[np.argmin([fit(sig, cc, 2, 2)[1] for cc in cand])]
    for dd in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9):
        cand = io + dd * np.arange(-10, 11)
        io = cand[np.argmin([fit(sig, cc, 3, 2)[1] for cc in cand])]
    amp, res = fit(sig, io)
    b00 = amp[(0, 0)]
    brk = {k: v for k, v in amp.items() if k[1] != nhel * k[0]}
    kb = max(brk, key=brk.get)
    rmsb = np.sqrt(sum(v * v for v in brk.values())) / b00
    top = sorted(brk, key=brk.get)[::-1][:4]
    print(f"s {s:.3f}: iota {io:.9f} B00 {b00:.6f} | breaking max {brk[kb]/b00:.2e} {kb} rms {rmsb:.2e} | fit res {res/b00:.1e} | "
          + ", ".join("(%d,%d) %.1e [%.2f]" % (k[0], k[1], brk[k] / b00, k[0] * io - k[1] * NFP) for k in top), flush=True)
    rows.append(dict(s=s, iota=io, maxb=brk[kb] / b00, mode=list(kb), rmsb=rmsb, res=res / b00,
                     amp={"%d,%d" % k: float(v / b00) for k, v in amp.items() if v / b00 > 1e-10}))
print(f"[{time.time()-t0:.0f}s, transits {ntr}, NSTEP {NSTEP}, PHI0 {PHI0}]", flush=True)
if OUT:
    with open(OUT, "a") as fh:
        fh.write(json.dumps(dict(file=solf, ntr=ntr, nstep=NSTEP, phi0=PHI0, rows=rows)) + "\n")
