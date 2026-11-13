"""Linearised surface-free screen at a symmetric vacuum seed: which harmonic perturbations h keep
det(grad F, grad G, grad H) = 0 to first order?   F = |grad chi|^2, G = B.grad F, H = B.grad G.
Perturbation space: all harmonic polynomials of degree <= K about the base point, plus the non-polynomial
symmetric directions (rigid motions of the seed, the helical direction phi d_z chi0, and phi for seed 2).
Symmetric directions: axisymmetric polynomials (K), translations along x, y and rotations about x, y (4),
helical (1) [+ phi (1)].  If the kernel has exactly that dimension the screen alone is infinitesimally rigid
at the seed, within harmonic polynomials of degree <= K.  float64, sampled in a ball; singular values printed.
usage: screen_lin.py K [seed 1|2]"""
import sys, numpy as np, jax, jax.numpy as jnp
from screen import scalars
jax.config.update("jax_enable_x64", True)
K = int(sys.argv[1]); SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
x0 = np.array([1.0, 0.0, 0.2]); rad = 0.35
rng = np.random.default_rng(0)
P = 900
v = rng.normal(size=(P, 3)); v *= (rad * rng.random(P) ** (1 / 3) / np.linalg.norm(v, axis=1))[:, None]
pts = jnp.array(x0 + v)
phi = lambda x: jnp.arctan2(x[1], x[0])
axi = lambda x: x[2] ** 3 - 1.5 * x[2] * (x[0] ** 2 + x[1] ** 2)
chi0 = (lambda x: x[2] + 0.3 * axi(x)) if SEED == 1 else (lambda x: phi(x) + 0.4 * axi(x))
g0 = jax.grad(chi0)
extras = [lambda x: g0(x)[0], lambda x: g0(x)[1],                                   # translations x, y
          lambda x: jnp.dot(jnp.cross(jnp.array([1.0, 0, 0]), x), g0(x)),             # rotation about x
          lambda x: jnp.dot(jnp.cross(jnp.array([0, 1.0, 0]), x), g0(x)),             # rotation about y
          lambda x: phi(x) * g0(x)[2]]                                                # towards helical symmetry
if SEED == 2:
    extras.append(phi)


def over(x):                         # overcomplete set of harmonic polynomials of degree 1..K about x0
    s = x - x0; out = []
    for l in range(1, K + 1):
        t = 2 * jnp.pi * jnp.arange(2 * l + 1) / (2 * l + 1)
        w = (s[2] + 1j * (s[0] * jnp.cos(t) + s[1] * jnp.sin(t))) ** l / rad ** l
        out += [jnp.real(w), jnp.imag(w)]
    return jnp.concatenate(out)


full = lambda x: jnp.concatenate([over(x), jnp.array([e(x) for e in extras])])
G = np.array(jax.jit(jax.vmap(jax.jacfwd(full)))(pts))                                # [P, nover, 3]
A = G.transpose(0, 2, 1).reshape(3 * P, -1)
npoly = K * K + 2 * K
U, S, Vt = np.linalg.svd(A[:, :-len(extras)], full_matrices=False)
assert S[npoly - 1] / S[0] > 1e-9 and S[npoly] / S[0] < 1e-11, (S[npoly - 1] / S[0], S[npoly] / S[0])
Qp = Vt[:npoly].T / S[:npoly]                                                         # polynomial basis, unit rms gradient
E = A[:, -len(extras):]
E = E - U[:, :npoly] @ (U[:, :npoly].T @ E)                                           # extras, polynomial part removed
Ue, Se, Vte = np.linalg.svd(E, full_matrices=False)
print("K = %d, seed %d: %d harmonic polynomials + %d extra directions (their non-polynomial parts: %s)"
      % (K, SEED, npoly, len(extras), " ".join("%.1e" % s for s in Se / np.linalg.norm(A[:, -len(extras):], axis=0).max())))
n = npoly + len(extras)
Q = np.zeros((A.shape[1], n)); Q[:-len(extras), :npoly] = Qp
Q[:, npoly:] = np.vstack([-(Qp @ (U[:, :npoly].T @ A[:, -len(extras):])), np.eye(len(extras))]) @ Vte.T / Se
Q = jnp.array(Q)


def local(T1, T2, T3, T4):
    chi = lambda y: T1 @ y + 0.5 * y @ T2 @ y + jnp.einsum('ijk,i,j,k', T3, y, y, y) / 6 + jnp.einsum('ijkl,i,j,k,l', T4, y, y, y, y) / 24
    F, Gf, H, _ = scalars(jax.grad(chi))
    z = jnp.zeros(3)
    gF, gG, gH = jax.grad(F)(z), jax.grad(Gf)(z), jax.grad(H)(z)
    nn = jax.lax.stop_gradient(jnp.linalg.norm(gF) * jnp.linalg.norm(gG) * jnp.linalg.norm(gH))
    return jnp.dot(gF, jnp.cross(gG, gH)) / nn


jf = lambda f: [jax.jacfwd(f), jax.jacfwd(jax.jacfwd(f)), jax.jacfwd(jax.jacfwd(jax.jacfwd(f))), jax.jacfwd(jax.jacfwd(jax.jacfwd(jax.jacfwd(f))))]
chunks = [pts[i:i + 100] for i in range(0, P, 100)]
Jb = [np.concatenate([np.einsum('pf...,fn->pn...', np.array(jax.jit(jax.vmap(d))(ch)), np.array(Q)) for ch in chunks]) for d in jf(full)]
J0 = [np.concatenate([np.array(jax.jit(jax.vmap(d))(ch)) for ch in chunks]) for d in jf(chi0)]
c0 = jnp.zeros(n)
one = lambda c, t0, tb: local(*[t0[i] + jnp.einsum('n...,n->...', tb[i], c) for i in range(4)])
val = jax.jit(jax.vmap(lambda t0, tb: one(c0, t0, tb)))
dfun = jax.jit(jax.vmap(lambda t0, tb: jax.jacfwd(lambda c: one(c, t0, tb))(c0)))
base, J = [], []
for i in range(0, P, 100):
    t0 = [jnp.array(a[i:i + 100]) for a in J0]; tb = [jnp.array(a[i:i + 100]) for a in Jb]
    base.append(np.array(val(t0, tb))); J.append(np.array(dfun(t0, tb)))
base, J = np.concatenate(base), np.concatenate(J)
_, s, Vt2 = np.linalg.svd(J, full_matrices=True)
sa = s / np.sqrt(P)                                    # absolute: rms change of nu per unit rms |grad h|
print("  absolute responses (rms d nu per unit rms |grad h|): largest %.1e; the %d just above the kernel: %s"
      % (sa[0], 8, " ".join("%.1e" % t for t in sa[n - (K + 5 + (SEED == 2)) - 8:n - (K + 5 + (SEED == 2))])))
s = np.concatenate([s, np.zeros(max(0, n - len(s)))]) / s[0]
nsym = K + 5 + (SEED == 2)
print("  seed screen (max |nu|) %.1e; unknowns %d, conditions %d; symmetric directions %d" % (np.abs(base).max(), n, J.shape[0], nsym))
print("  smallest singular values (relative), the last %d should vanish:" % nsym)
print("   ", " ".join("%.1e" % t for t in s[-(nsym + 6):]))
gap = [(s[i] / max(s[i + 1], 1e-300), i) for i in range(n - 1) if s[i + 1] < 1e-6]
print("  kernel dimension by the largest gap: %d (gap %.1e between %.1e and %.1e)" % (n - 1 - max(gap)[1], max(gap)[0], s[max(gap)[1]], s[max(gap)[1] + 1]) if gap else "  no singular value below 1e-6")
# the small non-zero singular values: are their directions nearly axisymmetric (polynomial approximations of
# axisymmetric harmonic functions that are singular on the axis, which is outside the ball)?
g = np.einsum('pni,kn->kpi', Jb[0], Vt2)                                # gradient of each singular direction at the points
hh = np.einsum('pnij,kn->kpij', Jb[1], Vt2)                             # and its Hessian
xp = np.array(pts); X, Y = xp[None, :, 0], xp[None, :, 1]
# L_{d_phi} applied to the FIELD grad h (zero also for h = phi, whose field is axisymmetric): grad(d_phi h)
lie = np.stack([-Y * hh[..., 0, 0] + X * hh[..., 0, 1] + g[..., 1], -Y * hh[..., 0, 1] + X * hh[..., 1, 1] - g[..., 0],
                -Y * hh[..., 0, 2] + X * hh[..., 1, 2]], -1)
asym = np.sqrt(np.mean(np.sum(lie ** 2, -1), axis=1) / np.mean(np.sum(g ** 2, axis=2), axis=1))
k0 = n - nsym
print("  next directions above the kernel: singular value / non-axisymmetry of the field (rms |grad d_phi h| / rms |grad h|):")
print("   ", "  ".join("%.0e/%.0e" % (s[i], asym[i]) for i in range(max(0, k0 - 8), k0)))
print("  typical direction (median over the rest): non-axisymmetry %.2f" % np.median(asym[:max(1, k0 - 8)]))
