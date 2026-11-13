"""Bifurcation seeds of the near-axis tower P_N: axisymmetric solutions z0 at which the linearisation at
toroidal mode n has a kernel vector v with non-zero axis component.  Bordered system, solved by SVD-LM:
    R(z0) = 0,   dR(z0)[v] = 0,   v_axis(radial, cos n phi) = 1.
usage: bif.py N n maxit [in.pkl] [pp0] [seed]      output pickle: bif_N<N>_n<n>.pkl
"""
import sys, pickle, time, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from nae import NAE, initial_guess, gn_solve, pad, make_jac, MUS

N = int(sys.argv[1]); n = int(sys.argv[2]); maxit = int(sys.argv[3])
inp = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != '-' else None
pp0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.3
seed = int(sys.argv[6]) if len(sys.argv) > 6 else 0
fix = {('G', None, 0): 0, ('pp', None, 0): 0}          # scale and p'(0) frozen
pr0 = NAE(N, 0, nfp=1, fix=fix)
pr1 = NAE(N, 1, nfp=n, fix=fix)


def embed(p):                                           # K=1 tree -> K=3 tree (mode-0 column)
    out = {}
    for k, v in p.items():
        if isinstance(v, list):
            out[k] = [jnp.concatenate([a, jnp.zeros(a.shape[:1] + (2,) + a.shape[2:])], axis=1) for a in v]
        else:
            out[k] = v
    return out


zt = pr1.zeros()
vshape = {'x': [np.zeros((a.shape[0], 2, 3)) for a in zt['x']], 'beta': [np.zeros((a.shape[0], 2)) for a in zt['beta']]}
v0flat, vunravel = ravel_pytree(vshape)
ind = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), vshape); ind['x'][0][0, 0, 0] = 1.0
jax_ = int(np.nonzero(np.array(ravel_pytree(ind)[0]) > 0.5)[0][0])      # index of the frozen axis component
vfree = np.array([i for i in range(len(v0flat)) if i != jax_])


def vtree(vf):                                          # free part of v -> tangent K=3 tree
    full = jnp.zeros(len(v0flat)).at[vfree].set(vf).at[jax_].set(1.0)
    t = vunravel(full)
    out = jax.tree_util.tree_map(jnp.zeros_like, zt)
    out['x'] = [jnp.concatenate([jnp.zeros((a.shape[0], 1, 3)), a], axis=1) for a in t['x']]
    out['beta'] = [jnp.concatenate([jnp.zeros((a.shape[0], 1)), a], axis=1) for a in t['beta']]
    return out


def main():
    global pr0
    # ---- seed -----------------------------------------------------------------------------------
    if inp:
        d = pickle.load(open(inp, 'rb'))
        p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in d['p'].items()}
        p = pad(p, pr0)
        vf = np.array(d['vf']) if len(d['vf']) == len(vfree) else None
    else:
        rng = np.random.default_rng(seed)
        fx = {('B', 0): 0, ('pp', None, 0): 0, ('I', None, 0): 0, ('B', 1, (1, 0)): 0, ('B', 1, (2, 0)): 0, ('G', None, 0): 0}
        p = None
        for M in range(2, N + 1):
            pm = NAE(M, 0, nfp=1, fix=fx)
            if p is None:
                p0 = initial_guess(pm, [1.0], [0.0], etabar=-0.7 + 0.2 * rng.standard_normal() * (seed > 0))
                a = np.array(p0['pp']); a[0] = pp0; p0['pp'] = jnp.array(a)
                a = np.array(p0['I']); a[0] = 0.2 + 0.2 * rng.standard_normal() * (seed > 0); p0['I'] = jnp.array(a)
                b = np.array(p0['B'][1]); b[1, 0] = 0.15 + 0.3 * rng.standard_normal() * (seed > 0)
                b[2, 0] = 0.05 + 0.3 * rng.standard_normal() * (seed > 0); p0['B'][1] = jnp.array(b)
            else:
                p0 = pad(p, pm)
            p, res, hist = gn_solve(pm, p0, maxit=200, tol=1e-14)
        print("axisymmetric seed: res %.1e" % res, flush=True)
        vf = None
    z0 = pr0.pack(p)
    n0 = len(z0)
    R1 = lambda q: pr1.residual(q)

    def res(z):
        q = embed(pr0.unpack(z[:n0]))
        r0, r1 = jax.jvp(R1, (q,), (vtree(z[n0:]),))
        return jnp.concatenate([r0, r1])
    f = jax.jit(res)
    if vf is None:                                      # best v at the seed (linear least squares)
        q = embed(pr0.unpack(jnp.array(z0)))
        lin = jax.jit(lambda w: jax.jvp(R1, (q,), (vtree(w),))[1])
        b0 = np.array(lin(jnp.zeros(len(vfree))))
        A = np.stack([np.array(lin(jnp.array(e))) - b0 for e in np.eye(len(vfree))], 1)
        vf = np.linalg.lstsq(A, -b0, rcond=1e-11)[0]
        print("slope at the seed %.3e  |v| %.2e  unknowns %d + %d, rows %d" % (np.linalg.norm(A @ vf + b0), np.linalg.norm(vf), n0, len(vf), 2 * len(b0)), flush=True)
    z = np.concatenate([z0, vf])
    Jf = make_jac(res, len(z))
    r = np.array(f(z)); nr = np.linalg.norm(r)
    t0 = time.time()
    for it in range(maxit):
        J = Jf(z)
        U, s, Vt = np.linalg.svd(J, full_matrices=False)
        keep = s > 1e-12 * s[0]
        g = U.T @ r
        best = None
        for mu in MUS:
            dz = -Vt.T @ np.where(keep, s * g / (s ** 2 + mu * s[0] ** 2), 0.0)
            r2 = np.array(f(z + dz)); n2 = np.linalg.norm(r2)
            if np.isfinite(n2) and (best is None or n2 < best[0]):
                best = (n2, dz, r2, mu)
        if best is None or best[0] >= nr:
            break
        nr, z, r = best[0], z + best[1], best[2]
        if it % 5 == 0 or nr < 1e-12:
            m = len(r) // 2
            print("it %d |res| %.3e (seed %.1e, kernel %.1e) mu %.0e |v| %.2e %ds" % (it, nr, np.linalg.norm(r[:m]), np.linalg.norm(r[m:]), best[3], np.linalg.norm(z[n0:]), time.time() - t0), flush=True)
        if nr < 1e-13:
            break
    p = pr0.unpack(jnp.array(z[:n0]))
    # nullity of the bordered system = dimension of the family of bifurcation seeds (+ gauge)
    J = Jf(z); s = np.linalg.svd(J, compute_uv=False)
    out = {'p': {k: ([np.array(a) for a in v] if isinstance(v, list) else np.array(v)) for k, v in p.items()},
           'vf': np.array(z[n0:]), 'res': nr, 'N': N, 'n': n}
    pickle.dump(out, open('swarm/P2/bif_N%d_n%d%s.pkl' % (N, n, '' if seed == 0 else '_s%d' % seed), 'wb'))
    B = p['B']
    print("FINAL N %d n %d res %.3e | iota %s pp %s I %s G %s" % (N, n, nr, np.round(np.array(p['iota']), 4), np.round(np.array(p['pp']), 4), np.round(np.array(p['I']), 4), np.round(np.array(p['G']), 4)))
    print("  B1 %s B2 %s B3 %s" % (np.round(np.array(B[0][:, 0]), 4), np.round(np.array(B[1][:, 0]), 4), np.round(np.array(B[2][:, 0]), 4) if N >= 3 else ''))
    print("  axis x0 %s x1 %s" % (np.round(np.array(p['x'][0][0, 0]), 4), np.round(np.array(p['x'][1][:, 0]), 3).tolist()))
    print("  bordered Jacobian %s: sv below 1e-9: %d, 1e-6: %d ; last kept sv/s0 %.1e" % (J.shape, int(np.sum(s < 1e-9 * s[0])), int(np.sum(s < 1e-6 * s[0])), s[np.sum(s >= 1e-9 * s[0]) - 1] / s[0]))
    vt = vunravel(jnp.zeros(len(v0flat)).at[vfree].set(z[n0:]).at[jax_].set(1.0))
    print("  kernel vector: axis (cos|sin) %s ; |x1| %.2f |x2| %.2f |x3| %.2f" % (np.round(np.array(vt['x'][0][0]), 3).tolist(), float(jnp.linalg.norm(vt['x'][1])), float(jnp.linalg.norm(vt['x'][2])), float(jnp.linalg.norm(vt['x'][3])) if N >= 3 else 0))


main()
