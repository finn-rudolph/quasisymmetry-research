"""Linearised surface-free screen at an axisymmetric vacuum seed IN A SOLID TORUS (not in polynomials).
Seed: phi + 0.4 h_(1,0,c) + 0.25 h_(2,0,s) (toroidal field plus an axisymmetric poloidal part; h = interior toroidal
harmonics, see screen_vac.py).  Perturbations: all toroidal harmonics with toroidal number 1..N and poloidal number
<= M (single-valued, regular in the torus, singular only on the z axis) plus the four rigid motions of the seed
that are not exactly representable.  The symmetric directions in this space are the four rigid motions.
Rows: det(grad F, grad G, grad H) at P points; with argument 1 also det(grad F, grad G, grad K), K = B.grad H.
usage: screen_lin_tor.py M N [0|1]"""
import sys, itertools, numpy as np, jax, jax.numpy as jnp
from screen import scalars
jax.config.update("jax_enable_x64", True)
MMAX, NMAX = int(sys.argv[1]), int(sys.argv[2]); HIGH = len(sys.argv) > 3 and sys.argv[3] == '1'
ETA_S, NQ, ORD = 1.0, 40, (5 if HIGH else 4)
th = 2 * np.pi * np.arange(NQ) / NQ
TH, PH = [a.ravel() for a in np.meshgrid(th, th, indexing='ij')]
den = np.cosh(ETA_S) - np.cos(TH)
ysrc = jnp.array(np.stack([np.sinh(ETA_S) / den * np.cos(PH), np.sinh(ETA_S) / den * np.sin(PH), np.sin(TH) / den], 1))


def wt(m, n, a, b):
    return (np.sin(m * TH) if a else np.cos(m * TH)) * (np.sin(n * PH) if b else np.cos(n * PH)) / np.sqrt(den) * (2 * np.pi / NQ) ** 2


lab = [(m, n, a, b) for n in range(1, NMAX + 1) for m in range(MMAX + 1) for a, b in itertools.product((0, 1), (0, 1)) if not (m == 0 and a == 1)]
W = jnp.array(np.array([wt(*l) for l in lab]))
Wseed = jnp.array(0.4 * wt(1, 0, 0, 0) / 0.05 * 0.05 + 0.25 * wt(2, 0, 1, 0))
inv = lambda x: 1.0 / jnp.linalg.norm(x - ysrc, axis=1)
rng = np.random.default_rng(3); P = 400 if HIGH else 600
rr, tt, pp = 0.27 * np.sqrt(rng.random(P)), 2 * np.pi * rng.random(P), 2 * np.pi * rng.random(P)
Rp = 1 / np.tanh(2.0) + rr * np.cos(tt)
pts = jnp.array(np.stack([Rp * np.cos(pp), Rp * np.sin(pp), rr * np.sin(tt)], 1))
# scale of the seed's poloidal part: normalise so that rms |grad(seed harmonics)| = 0.4 on the region
gs = jax.vmap(jax.grad(lambda x: Wseed @ inv(x)))(pts)
Wseed = Wseed * 0.4 / float(jnp.sqrt(jnp.mean(jnp.sum(gs ** 2, 1))))
chi0 = lambda x: jnp.arctan2(x[1], x[0]) + Wseed @ inv(x)
g0 = jax.grad(chi0)
ex = [lambda x: g0(x)[0], lambda x: g0(x)[1],
      lambda x: jnp.dot(jnp.cross(jnp.array([1.0, 0, 0]), x), g0(x)), lambda x: jnp.dot(jnp.cross(jnp.array([0, 1.0, 0]), x), g0(x))]
full = lambda x: jnp.concatenate([W @ inv(x), jnp.array([e(x) for e in ex])])


def nest(f, k):
    out = []
    for _ in range(k):
        f = jax.jacfwd(f); out.append(f)
    return out


CH = 4 if HIGH else 50                      # order-5 jets through 1600 sources need small chunks (memory)
chunks = [pts[i:i + CH] for i in range(0, P, CH)]
JF = [np.concatenate([np.array(jax.jit(jax.vmap(d))(ch)) for ch in chunks]) for d in nest(full, ORD)]      # [P, nf, 3, ...]
J0 = [np.concatenate([np.array(jax.jit(jax.vmap(d))(ch)) for ch in chunks]) for d in nest(chi0, ORD)]
A = JF[0].transpose(0, 2, 1).reshape(3 * P, -1)
nw = len(lab)
U, S, Vt = np.linalg.svd(A[:, :nw], full_matrices=False)
r = int(np.sum(S / S[0] > 1e-10))
Qp = Vt[:r].T / S[:r]
E = A[:, nw:] - U[:, :r] @ (U[:, :r].T @ A[:, nw:])
Ue, Se, Vte = np.linalg.svd(E, full_matrices=False)
n = r + 4
Q = np.zeros((nw + 4, n)); Q[:nw, :r] = Qp
Q[:, r:] = np.vstack([-(Qp @ (U[:, :r].T @ A[:, nw:])), np.eye(4)]) @ Vte.T / Se
print("M = %d, N = %d: %d toroidal harmonics (numerical rank %d) + 4 rigid motions (parts outside the harmonics: %s); %d points, %s"
      % (MMAX, NMAX, nw, r, " ".join("%.1e" % s for s in Se / np.linalg.norm(A[:, nw:], axis=0).max()), P, "F,G,H and F,G,K" if HIGH else "F,G,H"), flush=True)
JB = [np.einsum('pf...,fn->pn...', J, Q) for J in JF]
fact = [1, 2, 6, 24, 120]


def local(*T):
    def chi(y):
        v = T[0] @ y + 0.5 * y @ T[1] @ y + jnp.einsum('ijk,i,j,k', T[2], y, y, y) / 6 + jnp.einsum('ijkl,i,j,k,l', T[3], y, y, y, y) / 24
        if HIGH:
            v = v + jnp.einsum('ijklm,i,j,k,l,m', T[4], y, y, y, y, y) / 120
        return v
    F, G, H, Kf = scalars(jax.grad(chi))
    z = jnp.zeros(3)
    gF, gG, gH = jax.grad(F)(z), jax.grad(G)(z), jax.grad(H)(z)
    sg = jax.lax.stop_gradient
    out = [jnp.dot(gF, jnp.cross(gG, gH)) / sg(jnp.linalg.norm(gF) * jnp.linalg.norm(gG) * jnp.linalg.norm(gH))]
    if HIGH:
        gK = jax.grad(Kf)(z)
        out.append(jnp.dot(gF, jnp.cross(gG, gK)) / sg(jnp.linalg.norm(gF) * jnp.linalg.norm(gG) * jnp.linalg.norm(gK)))
    return jnp.stack(out)


c0 = jnp.zeros(n)
one = lambda c, t0, tb: local(*[t0[i] + jnp.einsum('n...,n->...', tb[i], c) for i in range(ORD)])
val = jax.jit(jax.vmap(lambda t0, tb: one(c0, t0, tb)))
dfun = jax.jit(jax.vmap(lambda t0, tb: jax.jacfwd(lambda c: one(c, t0, tb))(c0)))
base, J = [], []
for i in range(0, P, 50):
    t0 = [jnp.array(a[i:i + 50]) for a in J0]; tb = [jnp.array(a[i:i + 50]) for a in JB]
    base.append(np.array(val(t0, tb))); J.append(np.array(dfun(t0, tb)))
base, J = np.concatenate(base), np.concatenate(J)                       # [P, nrow], [P, nrow, n]
for name, rows in ([("F,G,H", [0])] + ([("F,G,H and F,G,K", [0, 1])] if HIGH else [])):
    s = np.linalg.svd(J[:, rows, :].reshape(-1, n), compute_uv=False)
    sa = s / np.sqrt(P * len(rows))                    # absolute: rms change of nu per unit rms |grad h|
    print("  %s: absolute responses (rms d nu per unit rms |grad h|): largest %.1e, smallest 12: %s" % (name, sa[0], " ".join("%.1e" % t for t in sa[-12:])))
    s = s / s[0]
    print("  %s: seed max |nu| %.1e; unknowns %d; singular values (relative), smallest 14:" % (name, np.abs(base[:, rows]).max(), n))
    print("    ", " ".join("%.1e" % t for t in s[-14:]))
    print("     number below 1e-10: %d (rigid motions: 4); below 1e-6: %d; below 1e-4: %d" % (np.sum(s < 1e-10), np.sum(s < 1e-6), np.sum(s < 1e-4)), flush=True)
