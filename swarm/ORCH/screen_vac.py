"""Surface-free screen on vacuum fields in a solid torus: B = grad(phi + sum_k c_k h_k), h_k the interior toroidal
harmonics sqrt(cosh eta - cos theta) Q^n_{m-1/2}(cosh eta) {cos,sin}(m theta) {cos,sin}(n phi) (the R-separable
potentials, focal ring R = 1).  Each h_k is realised as the potential of point charges on the coordinate torus
eta = 1 with density cos(m theta') cos(n phi') / sqrt(cosh eta' - cos theta') (trapezoid nodes): every member is an
exact harmonic function inside, and equals the toroidal harmonic up to quadrature error (checked below).
Test region: the torus eta >= 2 (centre R = 1.037, minor radius 0.276).
Measure: nu = det(grad F, grad G, grad H) / (|grad F||grad G||grad H|) point by point (the field strength varies
by a large factor over the region once the harmonics are strong, and a globally normalised measure is then
dominated by a few points: a first run with it gave spurious "zeros" of 1e-7 at Killing defect 0.3).
Part 1: single harmonics at three amplitudes.  Part 2: least squares over all coefficients of
nu / (Killing defect), checked on an independent set of points.
usage: screen_vac.py [nstart] [mmax] [nmax]"""
import sys, itertools, numpy as np, jax, jax.numpy as jnp
from scipy.optimize import least_squares
from screen import scalars
jax.config.update("jax_enable_x64", True)
nstart = int(sys.argv[1]) if len(sys.argv) > 1 else 12
MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 2
NMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 3
ETA_S, NQ = 1.0, 40


def nodes(nq):
    th = 2 * np.pi * np.arange(nq) / nq; ph = 2 * np.pi * np.arange(nq) / nq
    TH, PH = np.meshgrid(th, ph, indexing='ij'); TH, PH = TH.ravel(), PH.ravel()
    den = np.cosh(ETA_S) - np.cos(TH)
    R, z = np.sinh(ETA_S) / den, np.sin(TH) / den
    return np.stack([R * np.cos(PH), R * np.sin(PH), z], 1), TH, PH, den


def weights(nq):
    y, TH, PH, den = nodes(nq)
    W, lab = [], []
    for m in range(MMAX + 1):
        for n in range(NMAX + 1):
            for a, b in itertools.product((0, 1), (0, 1)):
                if (m == 0 and a == 1) or (n == 0 and b == 1):
                    continue
                ft = np.sin(m * TH) if a else np.cos(m * TH)
                fp = np.sin(n * PH) if b else np.cos(n * PH)
                W.append(ft * fp / np.sqrt(den) * (2 * np.pi / nq) ** 2); lab.append((m, n, 'cs'[a] + 'cs'[b]))
    return jnp.array(y), jnp.array(np.array(W)), lab


def basis(nq):
    y, W, lab = weights(nq)
    return (lambda x: W @ (1.0 / jnp.linalg.norm(x - y, axis=1))), lab


rng = np.random.default_rng(3)
h, lab = basis(NQ)
nb = len(lab)
iax = np.array([i for i, l in enumerate(lab) if l[1] == 0]); inon = np.array([i for i, l in enumerate(lab) if l[1] > 0])
jets = lambda f: (jax.jacfwd(f), jax.jacfwd(jax.jacfwd(f)), jax.jacfwd(jax.jacfwd(jax.jacfwd(f))), jax.jacfwd(jax.jacfwd(jax.jacfwd(jax.jacfwd(f)))))
phi = lambda x: jnp.arctan2(x[1], x[0])
jh = [jax.jit(jax.vmap(d)) for d in jets(h)]; j0 = [jax.jit(jax.vmap(d)) for d in jets(phi)]
SC = [None]


def local(T1, T2, T3, T4):
    chi = lambda s: T1 @ s + 0.5 * s @ T2 @ s + jnp.einsum('ijk,i,j,k', T3, s, s, s) / 6 + jnp.einsum('ijkl,i,j,k,l', T4, s, s, s, s) / 24
    F, G, H, _ = scalars(jax.grad(chi))
    z = jnp.zeros(3)
    gF, gG, gH = jax.grad(F)(z), jax.grad(G)(z), jax.grad(H)(z)
    return jnp.dot(gF, jnp.cross(gG, gH)) / (jnp.linalg.norm(gF) * jnp.linalg.norm(gG) * jnp.linalg.norm(gH) + 1e-300)


def build(P, check=False):
    rr, tt, pp = 0.27 * np.sqrt(rng.random(P)), 2 * np.pi * rng.random(P), 2 * np.pi * rng.random(P)
    Rp = 1 / np.tanh(2.0) + rr * np.cos(tt)
    pts = jnp.array(np.stack([Rp * np.cos(pp), Rp * np.sin(pp), rr * np.sin(tt)], 1))
    Jh = [np.array(d(pts)) for d in jh]; J0 = [jnp.array(d(pts)) for d in j0]
    if SC[0] is None:                 # normalise each harmonic to rms |grad h| = 1 on the first point set
        SC[0] = np.sqrt(np.mean(np.sum(Jh[0] ** 2, axis=2), axis=0))
    if check:
        h2, _ = basis(NQ + 16)
        g2 = np.array(jax.jit(jax.vmap(jax.jacfwd(h2)))(pts))
        print("quadrature: max |grad h(%d nodes) - grad h(%d nodes)| / rms = %.1e" % (NQ, NQ + 16, np.max(np.abs(Jh[0] - g2)) / np.sqrt(np.mean(g2 ** 2))))
    Jh = [jnp.array(J / SC[0].reshape((1, -1) + (1,) * (J.ndim - 2))) for J in Jh]

    def parts(c):
        T = [J0[i] + jnp.einsum('pk...,k->p...', Jh[i], c) for i in range(4)]
        nu = jax.vmap(local)(*T)
        Bv, dB = T[0], T[1]
        cols = [dB[:, :, i] for i in range(3)]
        for i in range(3):
            e = jnp.eye(3)[i]
            cols.append(jnp.einsum('pij,pj->pi', dB, jnp.cross(jnp.broadcast_to(e, pts.shape), pts)) - jnp.cross(jnp.broadcast_to(e, Bv.shape), Bv))
        A = jnp.stack([cc.reshape(-1) for cc in cols], axis=1)
        ev = jnp.linalg.eigvalsh(A.T @ A)
        bmag = jnp.linalg.norm(Bv, axis=1)
        return nu, jnp.sqrt(jnp.abs(ev[0]) / ev[-1]), jnp.max(bmag) / jnp.min(bmag)
    return parts


parts = build(320, check=True)
parts2 = jax.jit(build(400))
print("basis: %d harmonics (m <= %d, n <= %d), %d axisymmetric" % (nb, MMAX, NMAX, len(iax)))
parts_j = jax.jit(parts)
res = jax.jit(lambda c: (lambda r, k, q: r / k)(*parts(c)))
jac = jax.jit(jax.jacfwd(lambda c: (lambda r, k, q: r / k)(*parts(c))))


def gl(c, pj=None):
    r, k, q = (pj or parts_j)(jnp.array(c))
    r = np.array(r)
    return float(np.sqrt(np.mean(r ** 2))), float(k), float(np.median(np.abs(r))), float(q)


print("\nPart 1: phi + eps * (one toroidal harmonic), normalised so that rms |grad h| = 1 on the region")
print("  (m, n, phase)      rms nu at eps = 0.03, 0.1, 0.3      Killing defect at eps = 0.03, 0.1, 0.3")
for i, l in enumerate(lab):
    if l[2] not in ('cc',) or l[1] == 0:
        continue
    row = [gl(np.eye(nb)[i] * e) for e in (0.03, 0.1, 0.3)]
    print("  %-16s  %s      %s" % (str(l), " ".join("%.2e" % r[0] for r in row), " ".join("%.2e" % r[1] for r in row)), flush=True)
ax = [gl(np.eye(nb)[i] * 0.3) for i in iax]
print("  axisymmetric harmonics alone (eps 0.3): max rms nu %.1e, max defect %.1e" % (max(a[0] for a in ax), max(a[1] for a in ax)))

print("\nPart 2: least squares of nu / defect over all %d coefficients, |c_k| <= 1, %d starts per scale" % (nb, nstart))
print("  columns: ratio = rms nu / defect; fresh = the same minimiser on 400 independent points; Bmax/Bmin over the points")
for scale in (0.05, 0.2, 0.5):
    out = []
    for s in range(nstart):
        c0 = np.clip(rng.normal(size=nb) * scale, -0.95, 0.95)
        sol = least_squares(lambda c: np.array(res(jnp.array(c))), c0, jac=lambda c: np.array(jac(jnp.array(c))), bounds=(-1, 1), max_nfev=150)
        g, k, med, q = gl(sol.x); g0, k0, _, _ = gl(c0); g2, k2, med2, _ = gl(sol.x, parts2)
        out.append((g / k, g, k, g0 / k0, np.linalg.norm(sol.x[inon]), np.linalg.norm(sol.x[iax]), g2, k2, med2, q))
    out.sort()
    print("  start scale %.2f: ratio before (median) %.2e | after: min %.2e median %.2e max %.2e" % (scale, np.median([o[3] for o in out]), out[0][0], np.median([o[0] for o in out]), out[-1][0]), flush=True)
    for o in out[:4]:
        print("     ratio %.2e rms nu %.2e defect %.2e | fresh: rms nu %.2e median |nu| %.2e defect %.2e | |c_nonaxi| %.2f |c_axi| %.2f Bmax/Bmin %.1f" % (o[0], o[1], o[2], o[6], o[8], o[7], o[4], o[5], o[9]))
