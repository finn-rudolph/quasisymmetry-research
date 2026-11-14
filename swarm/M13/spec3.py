"""M13: SIGNED Boozer spectrum of |B| on axis-relative field lines of an exact vacuum field (vac.py sources).
Like swarm/M5/spec2.py with SPEC_AXIS=1, but (i) traced with JAX (all lines at once), (ii) stores the signed cosine
and sine amplitudes. Lines start at x0 = (R_ax + rho Delta, 0, Z_ax) (actual magnetic axis, axis.py; Delta =
R_bdy - R_axis of DESC at phi = 0, fixed, as boz3.py). For a stellarator-symmetric field this point has
theta_B = 0 and phi_B = Phi/G = 0, so |B|(phi_B) = sum b_mn cos((m iota - n NFP) phi_B): the sine parts must
vanish and b_mn carries a sign, which lets one fit b_mn(rho) by powers of rho (radfit.py).
usage: spec3.py NAME FILE "rho1,rho2,.." transits nhel NSTEP OUT [M N]"""
import sys, json, time, numpy as np, jax, jax.numpy as jnp
from vac import load, images, fourier_surface
from axis import make_axis_finder
jax.config.update("jax_enable_x64", True)
name, solf = sys.argv[1], sys.argv[2]
rhos = [float(v) for v in sys.argv[3].split(",")]
ntr, nhel, NSTEP, OUT = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
MM = int(sys.argv[8]) if len(sys.argv) > 8 else 8
NN = int(sys.argv[9]) if len(sys.argv) > 9 else 5
t0 = time.time()
D = load(name); NFP = int(D["NFP"])
S = np.load(solf); G = float(S["G"]); ys = S["ys"]; c = jnp.array(S["c"]); Ns = ys.shape[0]
ims, sg = images(ys, NFP)
Y = jnp.array(ims.reshape(-1, 3)); SG = jnp.array(np.repeat(sg, Ns)); Wc = SG * jnp.tile(c, 2 * NFP)
Rax = float(np.sum(D["Ra_n"][D["Ra_modes"][:, 2] >= 0]))
(Rb,), _ = fourier_surface(D, np.zeros(1), np.zeros(1))
DEL = Rb[0] - Rax
find, _ = make_axis_finder(Y, SG, Ns, NFP, G)
p, ares, _ = find(c, [Rax, 0.0])
h = 2 * np.pi / NFP / NSTEP; T = ntr * NFP * NSTEP


def Bonly(x):
    d = x[None, :] - Y; ir = jax.lax.rsqrt(jnp.sum(d * d, 1)); ir3 = ir * ir * ir
    R2 = x[0] ** 2 + x[1] ** 2
    return -(Wc * ir3) @ d + G * jnp.array([-x[1], x[0], 0.0]) / R2


@jax.jit
def trace(x0):
    f = lambda x: (lambda B: (G * B / (B @ B), B))(Bonly(x))
    def step(x, _):
        k1, B = f(x); k2, _ = f(x + 0.5 * h * k1); k3, _ = f(x + 0.5 * h * k2); k4, _ = f(x + h * k3)
        return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), jnp.sqrt(B @ B)
    return jax.lax.scan(step, x0, None, length=T)[1]


x0 = np.array([[p[0] + r * DEL, 0.0, p[1]] for r in rhos])
Bs = [np.array(trace(jnp.array(x0[i]))) for i in range(len(rhos))]   # sequential (ulimit -v of swarm/sw)
ph = h * np.arange(T); win = np.sin(np.pi * np.arange(T) / T) ** 2


def design(iota, M, Nn):
    cols, lab = [np.ones_like(ph)], [(0, 0, "c")]
    for m in range(0, M + 1):
        for n in range(-Nn, Nn + 1):
            if m == 0 and n <= 0:
                continue
            om = m * iota - n * NFP
            cols += [np.cos(om * ph), np.sin(om * ph)]; lab += [(m, n, "c"), (m, n, "s")]
    return np.array(cols).T, lab


def fit(sig, iota, M=MM, Nn=NN):
    A, lab = design(iota, M, Nn)
    co, *_ = np.linalg.lstsq(A * win[:, None], sig * win, rcond=None)
    res = np.sqrt(np.sum(((A @ co - sig) * win) ** 2) / np.sum(win ** 2))
    return co, lab, res


rows = []
print(f"{solf}: axis R {p[0]:.8f} Z {p[1]:.1e} (shift {(p[0] - Rax) / DEL:+.4f} Delta, res {ares:.0e}); transits {ntr} NSTEP {NSTEP}", flush=True)
for i, r in enumerate(rhos):
    sig = Bs[i]
    F = np.abs(np.fft.rfft((sig - sig.mean()) * win)); frq = 2 * np.pi * np.fft.rfftfreq(T, h)
    pk = frq[np.argsort(F)[::-1][:4]]
    cand = [s_ * f + k * NFP for f in pk for s_ in (1, -1) for k in range(-3, 4)]
    cand = [cc for cc in cand if 0.02 < cc < NFP / 2]
    io = cand[np.argmin([fit(sig, cc, 2, 2)[2] for cc in cand])]
    for dd in (1e-3, 1e-4, 1e-5, 1e-6):
        cc_ = io + dd * np.arange(-10, 11)
        io = cc_[np.argmin([fit(sig, v, 3, 2)[2] for v in cc_])]
    for dd in (1e-7, 1e-8, 1e-9, 1e-8, 1e-9):              # parabolic polish of the fit residual
        fm, f0_, fp = (fit(sig, io + k * dd, 3, 2)[2] ** 2 for k in (-1, 0, 1))
        cur = fp + fm - 2 * f0_
        if cur > 0:
            io = io + float(np.clip(0.5 * dd * (fm - fp) / cur, -3 * dd, 3 * dd))
    co, lab, res = fit(sig, io)
    b00 = co[0]
    cosd = {"%d,%d" % (m, n): float(v / b00) for (m, n, k), v in zip(lab, co) if k == "c" and (m, n) != (0, 0)}
    sind = {"%d,%d" % (m, n): float(v / b00) for (m, n, k), v in zip(lab, co) if k == "s"}
    brk = {k: v for k, v in cosd.items() if int(k.split(",")[1]) != nhel * int(k.split(",")[0])}
    sb = {k: v for k, v in sind.items() if int(k.split(",")[1]) != nhel * int(k.split(",")[0])}
    rmsb = float(np.sqrt(sum(v * v for v in brk.values()) + sum(v * v for v in sb.values())))
    smax = max(abs(v) for v in sb.values())
    top = sorted(brk, key=lambda k: -abs(brk[k]))[:4]
    print(f"rho {r:.3f}: iota {io:.10f} B00 {b00:.8f} | rms breaking {rmsb:.2e} (max |sin| {smax:.0e}) | fit res {res / b00:.0e} | "
          + ", ".join("(%s) %+.1e" % (k, brk[k]) for k in top), flush=True)
    rows.append(dict(rho=r, iota=io, B00=float(b00), rmsb=rmsb, res=float(res / b00), smax=float(smax), cos=cosd, sin=sind))
print(f"[{time.time() - t0:.0f}s]", flush=True)
with open(OUT, "a") as fh:
    fh.write(json.dumps(dict(file=solf, name=name, ntr=ntr, nstep=NSTEP, nhel=nhel, axis=[float(v) for v in p], DEL=DEL, rows=rows)) + "\n")
