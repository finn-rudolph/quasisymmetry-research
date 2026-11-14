"""Lead 1: minimise the Boozer symmetry breaking of exact vacuum fields directly. Vacuum => phi_B = Phi/G; trace
one line per shell with phi_B as time (RK4) together with its tangent-linear sensitivity to the K field modes
(vac.py SVD modes), take |B|(phi_B) samples s and ds/da, and minimise the part of s not explained by the
symmetric modes cos/sin(m (iota - nhel NFP) phi_B), m <= MS (iota re-optimised each step; envelope theorem).
Anchor lam * rms(dB/|B|) on volume points rho <= rho_max. Levenberg-Marquardt by hand.
usage: boz_opt.py NAME NEUFILE K "rho1,rho2,.." transits "lam1,lam2" iters [nhel] [tag]"""
import sys, time, json, numpy as np, jax, jax.numpy as jnp
from vac import *
jax.config.update("jax_enable_x64", True)
name, neu, K = sys.argv[1], sys.argv[2], int(sys.argv[3])
rhos = [float(v) for v in sys.argv[4].split(",")]; ntr = int(sys.argv[5])
lams = [float(v) for v in sys.argv[6].split(",")]; iters = int(sys.argv[7])
nhel = int(sys.argv[8]) if len(sys.argv) > 8 else 0
tag = sys.argv[9] if len(sys.argv) > 9 else ""
MS, NSTEP = 8, 128
import os
MU0 = float(os.environ.get("BOZ_MU0", "1e-2"))
t0 = time.time()
D = load(name); NFP = int(D["NFP"])
S0 = np.load(neu); ys, cN, G = S0["ys"], S0["c"], float(S0["G"])
Ns = ys.shape[0]
msel = np.concatenate([np.where(D["rho"] == r)[0][-150:] for r in np.unique(D["rho"])])
w = 1 / np.linalg.norm(D["B"][msel], axis=1)
A1 = basis_jets(D["X"][msel], ys, NFP, order=1) * w[:, None, None]
_, Ssv, Vt = np.linalg.svd(A1.reshape(-1, Ns), full_matrices=False)
V = Vt[:K].T / Ssv[:K] * np.sqrt(msel.size); del A1
rmax = max(rhos)
anc = np.concatenate([np.where(D["rho"] == r)[0][:200] for r in np.unique(D["rho"]) if r <= rmax + 1e-9])
A1a = basis_jets(D["X"][anc], ys, NFP, order=1)
B0a = G * phi_jets(D["X"][anc])[:, :3] + np.einsum('pcs,s->pc', A1a, cN)
L0 = (np.einsum('pcs,sk->pck', A1a, V) / np.linalg.norm(B0a, axis=1)[:, None, None]).reshape(-1, K) / np.sqrt(3 * anc.size)
del A1a
ims, sg = images(ys, NFP)
Y = jnp.array(ims.reshape(-1, 3)); SG = jnp.array(np.repeat(sg, Ns)); Vj = jnp.array(V)


def field(x, c):
    d = x[None, :] - Y; r2 = jnp.sum(d * d, 1); ir = 1 / jnp.sqrt(r2); ir3 = ir ** 3
    g1 = -d * ir3[:, None]                                            # grad(1/r) per image source
    Wc = SG * jnp.tile(c, 2 * NFP)
    R2 = x[0] ** 2 + x[1] ** 2
    B = jnp.sum(Wc[:, None] * g1, 0) + G * jnp.array([-x[1], x[0], 0.0]) / R2
    h2 = 3 * d[:, :, None] * d[:, None, :] * (ir ** 5)[:, None, None] - jnp.eye(3)[None] * ir3[:, None, None]
    gp = jax.jacfwd(lambda y: jnp.array([-y[1], y[0], 0.0]) / (y[0] ** 2 + y[1] ** 2))(x)
    dB = jnp.sum(Wc[:, None, None] * h2, 0) + G * gp                  # dB[i,j] = d_j B_i
    A1x = (SG[:, None] * g1).reshape(2 * NFP, Ns, 3).sum(0)           # [Ns, 3]
    return B, dB, A1x.T @ Vj                                          # Bp [3, K]


def rhs(x, X, c):
    B, dB, Bp = field(x, c)
    b2 = B @ B
    Mv = G * (jnp.eye(3) / b2 - 2 * jnp.outer(B, B) / b2 ** 2)
    dBX = dB @ X + Bp
    return G * B / b2, Mv @ dBX, jnp.sqrt(b2), (B / jnp.sqrt(b2)) @ dBX


h = 2 * np.pi / NFP / NSTEP
T = ntr * NFP * NSTEP


@jax.jit
def trace(x0, c):
    def step(carry, _):
        x, X = carry
        k1, K1, s, ds = rhs(x, X, c)
        k2, K2, _, _ = rhs(x + 0.5 * h * k1, X + 0.5 * h * K1, c)
        k3, K3, _, _ = rhs(x + 0.5 * h * k2, X + 0.5 * h * K2, c)
        k4, K4, _, _ = rhs(x + h * k3, X + h * K3, c)
        return (x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), X + h / 6 * (K1 + 2 * K2 + 2 * K3 + K4)), (s, ds)
    _, (s, ds) = jax.lax.scan(step, (x0, jnp.zeros((3, K))), None, length=T)
    return s, ds


# start points on the outboard midplane at phi = 0 (a symmetry plane): R = R_axis + s (R_boundary - R_axis), s = "rho"
Rax = float(np.sum(D["Ra_n"][D["Ra_modes"][:, 2] >= 0]))
(Rb,), _ = fourier_surface(D, np.zeros(1), np.zeros(1))
x0s = [np.array([Rax + r * (Rb[0] - Rax), 0.0, 0.0]) for r in rhos]
ph = h * np.arange(T); win = np.sin(np.pi * np.arange(T) / T) ** 2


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
    for dd in ((1e-2, 1e-3) if fresh else ()) + (1e-4, 1e-5, 1e-6, 1e-7, 1e-8):
        cand = io + dd * np.arange(-6, 7)
        io = cand[np.argmin([np.linalg.norm(qsres(s, cc)[0]) for cc in cand])]
    return io


iotas = [None] * len(rhos)


def evaluate(a):
    c = jnp.array(cN + V @ a)
    rs, Js, info = [], [], []
    for i, x0 in enumerate(x0s):
        s, ds = (np.array(v) for v in trace(jnp.array(x0), c))
        iotas[i] = best_iota(s, iotas[i])
        r, A = qsres(s, iotas[i])
        Q, _ = np.linalg.qr(A)
        Jl = ds * win[:, None]; Jl = Jl - Q @ (Q.T @ Jl)
        nrm = np.sqrt(np.sum(win ** 2)) * np.mean(s)
        rs.append(r / nrm); Js.append(Jl / nrm); info.append(float(np.linalg.norm(r) / nrm))
    return np.concatenate(rs), np.vstack(Js), info


print(f"{name} K {K} shells {rhos} transits {ntr} (T={T}) nhel {nhel}; anchor pts {anc.size}; setup {time.time()-t0:.0f}s", flush=True)
a = np.zeros(K)
if os.environ.get("BOZ_INIT"):                    # continue from a saved run with the same K and basis
    a = np.load(os.environ["BOZ_INIT"])["a"]
r, J, info = evaluate(a)
Uj, Sj, _ = np.linalg.svd(J, full_matrices=False)
for rc in (1e-2, 1e-4, 1e-6):
    Uk = Uj[:, Sj > rc * Sj[0]]
    rr = r - Uk @ (Uk.T @ r)
    print(f"  linear model at start: rank(rcond {rc:.0e}) {Uk.shape[1]}, best residual {np.linalg.norm(rr):.2e} vs {np.linalg.norm(r):.2e}", flush=True)
print(f"  start: rms breaking per line " + " ".join("%.2e" % v for v in info) + f" | iota {np.round(iotas, 5).tolist()} | {time.time()-t0:.0f}s", flush=True)
for lam in lams:
    mu = MU0 * np.trace(J.T @ J) / K
    for it in range(iters):
        f0 = r @ r + lam ** 2 * np.sum((L0 @ a) ** 2)
        Hm = J.T @ J + lam ** 2 * L0.T @ L0; gr = J.T @ r + lam ** 2 * L0.T @ (L0 @ a)
        for _ in range(6):
            da = -np.linalg.solve(Hm + mu * np.eye(K), gr)
            r1, J1, info1 = evaluate(a + da)
            f1 = r1 @ r1 + lam ** 2 * np.sum((L0 @ (a + da)) ** 2)
            if f1 < f0:
                a, r, J, info, mu = a + da, r1, J1, info1, mu / 3
                break
            mu *= 4
        db = np.sqrt(np.sum((L0 @ a) ** 2))
        print(f"  lam {lam:.0e} it {it}: rms breaking per line " + " ".join("%.2e" % v for v in info) + f" | dB rms {db:.1e} | mu {mu:.1e} | {time.time()-t0:.0f}s", flush=True)
    out = dict(name=name, K=K, rhos=rhos, ntr=ntr, lam=lam, breaking=info, iota=[float(v) for v in iotas], dB=float(db), secs=round(time.time() - t0))
    with open(f"swarm/L1/boz_{name}.jsonl", "a") as fh:
        fh.write(json.dumps(out) + "\n")
    np.savez(f"swarm/L1/boz_{name}_K{K}_r{rmax}_l{lam:g}{tag}.npz", a=a, c=cN + V @ a, ys=ys, G=G)
