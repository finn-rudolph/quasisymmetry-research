"""Bifurcation seeds of P_N by variable projection on the manifold of axisymmetric solutions.
slope(z0) = dist(J_n(z0) e_axis, range of the other mode-n columns); Gauss-Newton on the residual vector
rho(z0) = P_perp J_n e_axis along the tangent space of {R0 = 0}, with re-projection onto {R0 = 0}.
usage: bif2.py N n maxit [in.pkl|-] [pp0] [seed] [tag]
"""
import sys, pickle, time, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from nae import NAE, initial_guess, gn_solve, pad

N = int(sys.argv[1]); n = int(sys.argv[2]); maxit = int(sys.argv[3])
inp = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != '-' else None
pp0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.3
seed = int(sys.argv[6]) if len(sys.argv) > 6 else 0
tag = sys.argv[7] if len(sys.argv) > 7 else ''
fix = {('G', None, 0): 0, ('pp', None, 0): 0}
pr0 = NAE(N, 0, nfp=1, fix=fix)
pr1 = NAE(N, 1, nfp=n, fix=fix)
zt = pr1.zeros()
vshape = {'x': [np.zeros((a.shape[0], 2, 3)) for a in zt['x']], 'beta': [np.zeros((a.shape[0], 2)) for a in zt['beta']]}
v0flat, vunravel = ravel_pytree(vshape)
ind = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), vshape); ind['x'][0][0, 0, 0] = 1.0
JAX = int(np.nonzero(np.array(ravel_pytree(ind)[0]) > 0.5)[0][0])
NV = len(v0flat)


def embed(p):
    return {k: ([jnp.concatenate([a, jnp.zeros(a.shape[:1] + (2,) + a.shape[2:])], axis=1) for a in v]
                if isinstance(v, list) else v) for k, v in p.items()}


def vtree(full):
    t = vunravel(full)
    out = jax.tree_util.tree_map(jnp.zeros_like, zt)
    out['x'] = [jnp.concatenate([jnp.zeros((a.shape[0], 1, 3)), a], axis=1) for a in t['x']]
    out['beta'] = [jnp.concatenate([jnp.zeros((a.shape[0], 1)), a], axis=1) for a in t['beta']]
    return out


def make_seed():
    rng = np.random.default_rng(seed)
    g = lambda s: s * rng.standard_normal() * (seed > 0)
    fx = {('B', 0): 0, ('pp', None, 0): 0, ('I', None, 0): 0, ('B', 1, (1, 0)): 0, ('B', 1, (2, 0)): 0, ('G', None, 0): 0}
    p = None
    for M in range(2, N + 1):
        pm = NAE(M, 0, nfp=1, fix=fx)
        if p is None:
            p0 = initial_guess(pm, [1.0], [0.0], etabar=-0.7 + g(0.2))
            a = np.array(p0['pp']); a[0] = pp0; p0['pp'] = jnp.array(a)
            a = np.array(p0['I']); a[0] = 0.2 + g(0.2); p0['I'] = jnp.array(a)
            b = np.array(p0['B'][1]); b[1, 0] = 0.15 + g(0.3); b[2, 0] = 0.05 + g(0.3); p0['B'][1] = jnp.array(b)
        else:
            p0 = pad(p, pm)
        p, res, hist = gn_solve(pm, p0, maxit=200, tol=1e-14)
    return p, res


def main():
    if inp:
        d = pickle.load(open(inp, 'rb'))
        p = pad({k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in d['p'].items()}, pr0)
    else:
        p, res = make_seed()
        print("axisymmetric seed res %.1e" % res, flush=True)
    z = np.array(pr0.pack(p)); n0 = len(z)
    R0 = jax.jit(lambda zz: pr0.residual(pr0.unpack(zz)))
    J0 = jax.jit(jax.jacfwd(lambda zz: pr0.residual(pr0.unpack(zz))))
    R1 = lambda q: pr1.residual(q)
    Afun = jax.jit(lambda zz: jax.jacfwd(lambda vf: jax.jvp(R1, (embed(pr0.unpack(zz)),), (vtree(vf),))[1])(jnp.zeros(NV)))
    rest = np.array([i for i in range(NV) if i != JAX])

    def project(z):
        for _ in range(8):
            r = np.array(R0(z))
            if np.linalg.norm(r) < 1e-13:
                break
            z = z - np.linalg.lstsq(np.array(J0(z)), r, rcond=1e-11)[0]
        return z, float(np.linalg.norm(np.array(R0(z))))

    def rho(z):
        A = np.array(Afun(z))
        w = np.linalg.lstsq(A[:, rest], -A[:, JAX], rcond=1e-11)[0]
        return A[:, rest] @ w + A[:, JAX], w

    z, r0 = project(z)
    r, w = rho(z); nr = np.linalg.norm(r)
    print("start: seed res %.1e slope %.4e  (unknowns %d, mode-n unknowns %d)" % (r0, nr, n0, NV), flush=True)
    t0 = time.time(); h = 1e-6
    for it in range(maxit):
        U, s, Vt = np.linalg.svd(np.array(J0(z)), full_matrices=True)
        rank = int(np.sum(s > 1e-9 * s[0]))
        T = Vt[rank:].T                                  # tangent space of the seed manifold
        Jr = np.stack([(rho(z + h * T[:, k])[0] - rho(z - h * T[:, k])[0]) / (2 * h) for k in range(T.shape[1])], 1)
        Uu, ss, Vv = np.linalg.svd(Jr, full_matrices=False)
        g = Uu.T @ r
        best = None
        for mu in (0, 1e-8, 1e-6, 1e-4, 1e-3, 1e-2, 1e-1, 1, 10, 100):
            dt = -Vv.T @ (ss * g / (ss ** 2 + mu * ss[0] ** 2 + 1e-300))
            z2, e2 = project(z + T @ dt)
            if e2 > 1e-10 or not np.all(np.isfinite(z2)):
                continue
            r2, w2 = rho(z2); n2 = np.linalg.norm(r2)
            if np.isfinite(n2) and (best is None or n2 < best[0]):
                best = (n2, z2, r2, w2, mu)
        if best is None or best[0] >= nr:
            print("no decrease at it %d" % it); break
        nr, z, r, w = best[0], best[1], best[2], best[3]
        print("it %d slope %.3e mu %.0e dimT %d sv(Jr) %s |v| %.1f %ds" % (it, nr, best[4], T.shape[1], np.array2string(ss[:6], precision=2), np.linalg.norm(w), time.time() - t0), flush=True)
        if nr < 1e-12:
            break
    p = pr0.unpack(jnp.array(z))
    vfull = np.zeros(NV); vfull[rest] = w; vfull[JAX] = 1.0
    out = {'p': {k: ([np.array(a) for a in v] if isinstance(v, list) else np.array(v)) for k, v in p.items()},
           'v': vfull, 'slope': nr, 'N': N, 'n': n}
    pickle.dump(out, open('swarm/P2/bif_N%d_n%d%s.pkl' % (N, n, tag), 'wb'))
    B = p['B']; rd = lambda a: np.round(np.array(a), 4)
    print("FINAL N %d n %d slope %.3e seedres %.1e | iota %s pp %s I %s G %s" % (N, n, nr, float(np.linalg.norm(np.array(R0(z)))), rd(p['iota']), rd(p['pp']), rd(p['I']), rd(p['G'])))
    print("  B1 %s B2 %s B3 %s" % (rd(B[0][:, 0]), rd(B[1][:, 0]), rd(B[2][:, 0]) if N >= 3 else ''))
    print("  axis x0 %s x1 %s" % (rd(p['x'][0][0, 0]), np.round(np.array(p['x'][1][:, 0]), 3).tolist()))
    vt = vunravel(jnp.array(vfull))
    print("  kernel vector: axis (cos|sin) %s ; |x1| %.2f |x2| %.2f |x3| %.2f" % (np.round(np.array(vt['x'][0][0]), 3).tolist(), float(jnp.linalg.norm(vt['x'][1])), float(jnp.linalg.norm(vt['x'][2])), float(jnp.linalg.norm(vt['x'][3])) if N >= 3 else 0))
    A = np.array(Afun(z)); sA = np.linalg.svd(A, compute_uv=False)
    print("  mode-n operator %s: singular values < 1e-9 s0: %d ; smallest 6: %s" % (A.shape, int(np.sum(sA < 1e-9 * sA[0])), np.array2string(sA[-6:] / sA[0], precision=1)))


if __name__ == '__main__':
    main()
