"""M13 copy of swarm/M5/boz3.py (M5: as boz2.py, but the traced lines start at fixed distances from the ACTUAL magnetic axis (boz2 / L1 used points
fixed in space; the optimiser then moved the axis outward, into the middle of the traced lines, which shrinks the
sampled surfaces: an artefact). Start points: x0_i = (R_ax + rho_i Delta, 0, Z_ax) on the plane phi = 0, with
(R_ax, Z_ax) the axis of the current field (axis.py, Newton on the field-period map) and Delta = R_bdy - R_axis of
DESC at phi = 0 (fixed). The Jacobian includes the motion of the start points with the axis (implicit function
theorem on the period map, tangent-linear w.r.t. x0). Also prints the (1,0) symmetric amplitude per line (~ radius).
usage: boz3.py NAME REF START K "rho1,rho2,.." transits nhel lam iters tag
env as boz2 (BZ_RMAX, BZ_NSTEP, BZ_MS, BZ_CHECK, BZ_OUT, BZ_MAXSTEP, BZ_MOMENTUM, BZ_VERBOSE)"""
import os, sys, time, json, numpy as np, jax, jax.numpy as jnp
from vac import load, images, basis_jets, phi_jets, fourier_surface
from axis import make_axis_finder
jax.config.update("jax_enable_x64", True)
name, reff, startf, K = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
ss = [float(v) for v in sys.argv[5].split(",")]; ntr = int(sys.argv[6]); nhel = int(sys.argv[7])
lam = float(sys.argv[8]); iters = int(sys.argv[9]); tag = sys.argv[10] if len(sys.argv) > 10 else ""
NSTEP = int(os.environ.get("BZ_NSTEP", "128")); MS = int(os.environ.get("BZ_MS", "8"))
RMAX = float(os.environ.get("BZ_RMAX", str(max(ss)))); MAXSTEP = float(os.environ.get("BZ_MAXSTEP", "1e9")); OUTD = os.environ.get("BZ_OUT", "swarm/M13")
t0 = time.time()
D = load(name); NFP = int(D["NFP"])
R0 = np.load(reff); ys, cR, G = R0["ys"], R0["c"], float(R0["G"]); Ns = ys.shape[0]
S0 = np.load(startf); assert np.allclose(S0["ys"], ys); cS = S0["c"]
# field modes (as L1): SVD of the charge -> B/|B| map on 150 DESC points per shell (all shells)
msel = np.concatenate([np.where(D["rho"] == r)[0][-150:] for r in np.unique(D["rho"])])
w = 1 / np.linalg.norm(D["B"][msel], axis=1)
A1 = basis_jets(D["X"][msel], ys, NFP, order=1) * w[:, None, None]
_, Ssv, Vt = np.linalg.svd(A1.reshape(-1, Ns), full_matrices=False)
V = Vt[:K].T / Ssv[:K] * np.sqrt(msel.size); del A1
# anchor / distance: rms (B - B_ref)/|B_ref| on 200 DESC points per shell, shells rho <= RMAX (and all shells)


def dmap(rsel):
    idx = np.concatenate([np.where(D["rho"] == r)[0][:200] for r in np.unique(D["rho"]) if r <= rsel + 1e-9])
    A = basis_jets(D["X"][idx], ys, NFP, order=1)
    Bref = G * phi_jets(D["X"][idx])[:, :3] + np.einsum('pcs,s->pc', A, cR)
    return (A / np.linalg.norm(Bref, axis=1)[:, None, None]).reshape(-1, Ns) / np.sqrt(3 * idx.size)


Lin = dmap(RMAX); Lall = dmap(1.0)
L0 = Lin @ V; ra0 = Lin @ (cS - cR)                      # anchor residual lam (ra0 + L0 a)
ims, sg = images(ys, NFP)
Y = jnp.array(ims.reshape(-1, 3)); SG = jnp.array(np.repeat(sg, Ns)); Vj = jnp.array(V)
h = 2 * np.pi / NFP / NSTEP; T = ntr * NFP * NSTEP
NC = 128 if T % 128 == 0 else NFP * NSTEP                 # steps per Jacobian chunk


def Bonly(x, Wc):
    d = x[None, :] - Y; ir = jax.lax.rsqrt(jnp.sum(d * d, 1)); ir3 = ir * ir * ir
    R2 = x[0] ** 2 + x[1] ** 2
    return -(Wc * ir3) @ d + G * jnp.array([-x[1], x[0], 0.0]) / R2


def BdB(x, Wc):
    d = x[None, :] - Y; r2 = jnp.sum(d * d, 1); ir = jax.lax.rsqrt(r2); ir3 = ir * ir * ir; ir5 = ir3 * ir * ir
    R2 = x[0] ** 2 + x[1] ** 2
    B = -(Wc * ir3) @ d + G * jnp.array([-x[1], x[0], 0.0]) / R2
    gp = jnp.array([[2 * x[0] * x[1], -R2 + 2 * x[1] ** 2, 0.0], [R2 - 2 * x[0] ** 2, -2 * x[0] * x[1], 0.0], [0.0, 0.0, 0.0]]) / R2 ** 2
    dB = 3 * (d.T * (Wc * ir5)) @ d - jnp.eye(3) * jnp.sum(Wc * ir3) + G * gp     # dB[i,j] = d_j B_i
    return B, dB


def wc(c):
    return SG * jnp.tile(c, 2 * NFP)


@jax.jit
def trace_s(x0, c):
    Wc = wc(c)
    f = lambda x: (lambda B: (G * B / (B @ B), B))(Bonly(x, Wc))
    def step(x, _):
        k1, B = f(x); k2, _ = f(x + 0.5 * h * k1); k3, _ = f(x + 0.5 * h * k2); k4, _ = f(x + h * k3)
        return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), jnp.sqrt(B @ B)
    return jax.lax.scan(step, x0, None, length=T)[1]


trace_many = jax.jit(jax.vmap(trace_s, in_axes=(0, None)))
import threading


def par_map(fn, n):
    out = [None] * n
    def run(i):
        out[i] = fn(i)
    th = [threading.Thread(target=run, args=(i,)) for i in range(n)]
    [t.start() for t in th]; [t.join() for t in th]
    return out


def par_trace(x0s_, c):                                   # one thread per line (XLA releases the GIL)
    return np.array(par_map(lambda i: np.array(trace_s(jnp.array(x0s_[i]), c)), len(x0s_)))


@jax.jit
def trace_full(x0, c):
    Wc = wc(c)
    def step(x, _):
        B1, d1 = BdB(x, Wc); k1 = G * B1 / (B1 @ B1); x2 = x + 0.5 * h * k1
        B2, d2 = BdB(x2, Wc); k2 = G * B2 / (B2 @ B2); x3 = x + 0.5 * h * k2
        B3, d3 = BdB(x3, Wc); k3 = G * B3 / (B3 @ B3); x4 = x + h * k3
        B4, d4 = BdB(x4, Wc); k4 = G * B4 / (B4 @ B4)
        return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), (jnp.stack([x, x2, x3, x4]), jnp.stack([B1, B2, B3, B4]), jnp.stack([d1, d2, d3, d4]))
    return jax.lax.scan(step, x0, None, length=T)[1]


@jax.jit
def bp_chunk(P):                                          # [n,3] -> d B / d a  [n, 3, K]
    d = P[:, None, :] - Y[None]
    ir = jax.lax.rsqrt(jnp.sum(d * d, -1))
    g = -d * (SG * ir * ir * ir)[..., None]
    g = g.reshape(P.shape[0], 2 * NFP, Ns, 3).sum(1)
    return jnp.einsum('nsc,sk->nck', g, Vj)


@jax.jit
def tl_chunk(X, Bs, dBs, Bp):                             # Bs [nc,4,3], dBs [nc,4,3,3], Bp [nc,4,3,K]
    b2 = jnp.sum(Bs * Bs, -1)
    M = G * (jnp.eye(3) / b2[..., None, None] - 2 * Bs[..., :, None] * Bs[..., None, :] / b2[..., None, None] ** 2)
    A = M @ dBs; F = M @ Bp
    def step(X, inp):
        A, F, bh, d1, p1 = inp
        ds = bh @ (d1 @ X + p1)
        K1 = A[0] @ X + F[0]; K2 = A[1] @ (X + 0.5 * h * K1) + F[1]
        K3 = A[2] @ (X + 0.5 * h * K2) + F[2]; K4 = A[3] @ (X + h * K3) + F[3]
        return X + h / 6 * (K1 + 2 * K2 + 2 * K3 + K4), ds
    bh = Bs[:, 0] / jnp.sqrt(b2[:, 0])[:, None]
    return jax.lax.scan(step, X, (A, F, bh, dBs[:, 0], Bp[:, 0]))


def jac_line(x0, c):
    P, Bs, dBs = trace_full(jnp.array(x0), c)
    X = jnp.concatenate([jnp.zeros((3, K)), jnp.eye(3)], 1); out = []
    for k0 in range(0, T, NC):
        Bp = bp_chunk(P[k0:k0 + NC].reshape(-1, 3)).reshape(NC, 4, 3, K)
        Bp = jnp.concatenate([Bp, jnp.zeros((NC, 4, 3, 3))], 3)
        X, ds = tl_chunk(X, Bs[k0:k0 + NC], dBs[k0:k0 + NC], Bp)
        out.append(ds)
    ds = np.array(jnp.concatenate(out))
    return np.sqrt(np.sum(np.array(Bs[:, 0]) ** 2, 1)), ds[:, :K], ds[:, K:]


hA = 2 * np.pi / NFP / 256
_ca, _sa = np.cos(2 * np.pi / NFP), np.sin(2 * np.pi / NFP)
RinvA = jnp.array([[_ca, _sa, 0.0], [-_sa, _ca, 0.0], [0.0, 0.0, 1.0]])
sym10 = []


def aperiod(p, c):
    Wc = wc(c)
    f = lambda x: (lambda B: G * B / (B @ B))(Bonly(x, Wc))
    def step(x, _):
        k1 = f(x); k2 = f(x + 0.5 * hA * k1); k3 = f(x + 0.5 * hA * k2); k4 = f(x + hA * k3)
        return x + hA / 6 * (k1 + 2 * k2 + 2 * k3 + k4), None
    x0 = jnp.array([p[0], 0.0, p[1]])
    return RinvA @ jax.lax.scan(step, x0, None, length=256)[0] - x0


aper_jac = jax.jit(jax.jacfwd(lambda aa, p, c0: aperiod(p, c0 + Vj @ aa)))


# start points: outboard midplane of phi = 0, R = R_axis + s (R_bdy - R_axis)
Rax = float(np.sum(D["Ra_n"][D["Ra_modes"][:, 2] >= 0]))
(Rb,), _ = fourier_surface(D, np.zeros(1), np.zeros(1))
DEL = Rb[0] - Rax
afind, asens = make_axis_finder(Y, SG, Ns, NFP, G)
axp = [np.array([Rax, 0.0])]                              # current axis (R, Z) at phi = 0


def starts(p):
    return np.array([[p[0] + s * DEL, 0.0, p[1]] for s in ss])


x0s = starts(axp[0])
ph = h * np.arange(T); win = np.sin(np.pi * np.arange(T) / T) ** 2; nwin = np.sqrt(np.sum(win ** 2))


def symmat(io):
    om = [m * (io - nhel * NFP) for m in range(1, MS + 1)]
    return np.array([np.ones(T)] + [f(o * ph) for o in om for f in (np.cos, np.sin)]).T * win[:, None]


def qsres(s, io):
    A = symmat(io); co, *_ = np.linalg.lstsq(A, s * win, rcond=None)
    return s * win - A @ co, A


def best_iota(s, io0=None):
    fresh = io0 is None
    if fresh:
        F = np.abs(np.fft.rfft((s - s.mean()) * win)); frq = 2 * np.pi * np.fft.rfftfreq(T, h)
        cand = [sgn * f + k * NFP for f in frq[np.argsort(F)[::-1][:3]] for sgn in (1, -1) for k in range(-3, 4)]
        cand = [cc for cc in cand if 0.02 < cc < NFP / 2]
        io0 = cand[np.argmin([np.linalg.norm(qsres(s, cc)[0]) for cc in cand])]
    io = io0
    if not fresh:                                         # parabolic polish (falls back to the grid search)
        f = lambda v: np.sum(qsres(s, v)[0] ** 2)
        for dd in (1e-6, 1e-7, 1e-8):
            fm, f0_, fp = f(io - dd), f(io), f(io + dd)
            cur = fp + fm - 2 * f0_
            if cur <= 0:
                break
            step = 0.5 * dd * (fm - fp) / cur
            if abs(step) > 3 * dd:
                break
            io = io + step
        else:
            return io
    for dd in ((1e-2, 1e-3) if fresh else ()) + (1e-4, 1e-5, 1e-6, 1e-7, 1e-8):
        cand = io + dd * np.arange(-6, 7)
        io = cand[np.argmin([np.linalg.norm(qsres(s, cc)[0]) for cc in cand])]
    return io


def resid(S, iotas, refine=True):
    rs, info = [], []
    for i in range(len(ss)):
        if refine:
            iotas[i] = best_iota(S[i], iotas[i])
        r, _ = qsres(S[i], iotas[i]); nrm = nwin * np.mean(S[i])
        rs.append(r / nrm); info.append(float(np.linalg.norm(r) / nrm))
    return np.concatenate(rs), info


def evaluate(a, iotas, store=None):                       # axis + primal traces (iotas refined in place)
    c = jnp.array(cS + V @ a)
    p, ares, _ = afind(c, axp[0])
    if store is not None:
        store.append(p)
    return resid(par_trace(starts(p), c), iotas)


def jacobian(a, iotas):
    c = jnp.array(cS + V @ a); Js = []
    p, ares, Jax = afind(c, axp[0]); axp[0] = p
    dp = np.array(aper_jac(jnp.zeros(K), jnp.array(p), jnp.array(cS + V @ a)))                # d res / d a [3, K]
    dp = -np.linalg.lstsq(Jax, dp, rcond=None)[0]                                             # d (R, Z)_axis / d a
    x0n = starts(p); sym10.clear()
    JL = par_map(lambda i: jac_line(x0n[i], c), len(ss))
    for i in range(len(ss)):
        s, ds, dsx = JL[i]
        ds = ds + dsx[:, [0, 2]] @ dp
        _, A = qsres(s, iotas[i]); co = np.linalg.lstsq(A, s * win, rcond=None)[0]; sym10.append(float(np.hypot(co[1], co[2]) / co[0]))
        _, A = qsres(s, iotas[i]); Q, _ = np.linalg.qr(A)
        Jl = ds * win[:, None]; Jl -= Q @ (Q.T @ Jl)
        di = 1e-7; Ji = np.zeros((T, len(ss)))       # iota of each line is an unknown of the GN step too
        Ji[:, i] = (qsres(s, iotas[i] + di)[0] - qsres(s, iotas[i] - di)[0]) / (2 * di)
        Js.append(np.hstack([Jl, Ji]) / (nwin * np.mean(s)))
    return np.vstack(Js)


def dist(a):
    dc = cS - cR + V @ a
    return float(np.linalg.norm(Lin @ dc)), float(np.linalg.norm(Lall @ dc))


iotas = [None] * len(ss)
a = np.zeros(K)
r, info = evaluate(a, iotas)
print(f"{name} K {K} lines s={ss} transits {ntr} (T={T}) nhel {nhel} lam {lam:g} RMAX {RMAX}; setup+eval {time.time()-t0:.0f}s", flush=True)
print(f"  start: rms breaking/line " + " ".join("%.2e" % v for v in info) + " | dB in/all %.1e %.1e" % dist(a) + f" | iota {np.round(iotas, 6).tolist()}", flush=True)
if os.environ.get("BZ_CHECK"):
    t1 = time.time(); J = jacobian(a, iotas)[:, :K]; print(f"  jacobian {time.time()-t1:.1f}s, shape {J.shape}", flush=True)
    for k in (0, 7, K // 2, K - 1):
        e = np.zeros(K); eps = 1e-6; e[k] = eps
        fixed = list(iotas)
        cp_, cm_ = jnp.array(cS + V @ e), jnp.array(cS - V @ e)
        rp, _ = resid(par_trace(starts(afind(cp_, axp[0])[0]), cp_), list(fixed), False)
        rm, _ = resid(par_trace(starts(afind(cm_, axp[0])[0]), cm_), list(fixed), False)
        fd = (rp - rm) / (2 * eps)
        print(f"  FD check col {k}: |J col| {np.linalg.norm(J[:, k]):.3e}  rel err {np.linalg.norm(fd - J[:, k]) / np.linalg.norm(fd):.1e}", flush=True)
    sys.exit()
log = f"{OUTD}/bz3_{name}{tag}.jsonl"
mus = 10.0 ** np.arange(-1, -15, -1); i0 = 0; dprev = None
hist = []
for it in range(iters):
    t1 = time.time()
    J = jacobian(a, iotas)
    tj = time.time() - t1
    nl = len(ss)
    Ja = np.vstack([J, np.hstack([lam * L0, np.zeros((L0.shape[0], nl))])]) if lam > 0 else J
    ra = np.concatenate([r, lam * (ra0 + L0 @ a)]) if lam > 0 else r
    U, Sv, Wt = np.linalg.svd(Ja, full_matrices=False)
    g = U.T @ ra; f0 = ra @ ra
    lin_best = float(np.sqrt(max(f0 - g @ g, 0)))
    best = (f0, None, None, None)
    tried = 0
    for mu in mus[max(0, i0 - 2):]:
        dz = -Wt.T @ (Sv / (Sv ** 2 + mu * Sv[0] ** 2) * g); da = dz[:K]
        if np.linalg.norm(da) > MAXSTEP and best[1] is not None:
            break
        io1 = [v + dv for v, dv in zip(iotas, dz[K:])]; ax1 = []; r1, info1 = evaluate(a + da, io1, ax1); tried += 1
        f1 = r1 @ r1 + (lam ** 2 * np.sum((ra0 + L0 @ (a + da)) ** 2) if lam > 0 else 0)
        if os.environ.get("BZ_VERBOSE"):
            print(f"    mu {mu:.0e}: |da| {np.linalg.norm(da):.1e} predicted {np.linalg.norm(ra + Ja @ dz):.3e} actual {np.sqrt(f1):.3e}", flush=True)
        if f1 < best[0]:
            best = (f1, da, mu, (r1, info1, io1, ax1[0]))
        elif best[1] is not None:
            break                                          # past the best damping on the path
    if best[1] is None:
        print(f"  it {it}: no damping value reduces the objective (linear-model floor {lin_best:.2e}); stop", flush=True)
        break
    f1, da, mu, (r, info, iotas, pbest) = best
    cosp, mom = float("nan"), 0
    if dprev is not None and os.environ.get("BZ_MOMENTUM", "1") == "1":   # extrapolate along the previous step
        cosp = float(da @ dprev / np.linalg.norm(da) / np.linalg.norm(dprev))
        for beta in (np.linalg.norm(da) / np.linalg.norm(dprev), 2 * np.linalg.norm(da) / np.linalg.norm(dprev)):
            dm = da + beta * dprev
            io1 = list(iotas); ax1 = []; r1, info1 = evaluate(a + dm, io1, ax1)
            fm = r1 @ r1 + (lam ** 2 * np.sum((ra0 + L0 @ (a + dm)) ** 2) if lam > 0 else 0)
            if fm < f1:
                f1, da, r, info, iotas, mom, pbest = fm, dm, r1, info1, io1, mom + 1, ax1[0]
            else:
                break
    dprev = da; axp[0] = pbest
    a = a + da; i0 = int(np.argmin(np.abs(np.log(mus / mu))))
    nch = 0
    for _ in range(int(os.environ.get("BZ_CHORD", "0"))):     # chord steps: same SVD, new residual
        rc = np.concatenate([r, lam * (ra0 + L0 @ a)]) if lam > 0 else r
        dz = -Wt.T @ (Sv / (Sv ** 2 + mu * Sv[0] ** 2) * (U.T @ rc))
        io1 = [v + dv for v, dv in zip(iotas, dz[K:])]; r1, info1 = evaluate(a + dz[:K], io1)
        fc = r1 @ r1 + (lam ** 2 * np.sum((ra0 + L0 @ (a + dz[:K])) ** 2) if lam > 0 else 0)
        if fc < f1:
            a, r, info, iotas, f1, nch = a + dz[:K], r1, info1, io1, fc, nch + 1
        else:
            break
    dbi, dba = dist(a)
    print(f"  it {it}: rms breaking/line " + " ".join("%.2e" % v for v in info) + f" | total {np.linalg.norm(r):.3e} (lin floor {lin_best:.2e})"
          f" | axis {(axp[0][0] - Rax) / DEL:+.4f} | b10 " + " ".join("%.4f" % v for v in sym10) + f" | dB in/all {dbi:.2e} {dba:.2e} | |da| {np.linalg.norm(da):.1e} mu {mu:.0e} ({tried} tries, {nch} chord, cos {cosp:.2f}, mom {mom}) | J {tj:.0f}s, {time.time()-t0:.0f}s", flush=True)
    with open(log, "a") as fh:
        fh.write(json.dumps(dict(it=it, K=K, ss=ss, ntr=ntr, lam=lam, breaking=info, total=float(np.linalg.norm(r)), dB_in=dbi,
                                 dB_all=dba, mu=float(mu), axis=[float(v) for v in axp[0]], b10=sym10, iota=[float(v) for v in iotas], secs=round(time.time() - t0))) + "\n")
    hist.append(a.copy())
    np.savez(f"{OUTD}/bz3_{name}_K{K}{tag}.npz", a=a, c=cS + V @ a, ys=ys, G=G, ss=ss, K=K, start=startf, hist=np.array(hist))
print(f"done {time.time()-t0:.0f}s", flush=True)
