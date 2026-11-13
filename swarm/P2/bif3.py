"""Bifurcation seeds of P_N: Newton on the Lyapunov-Schmidt reduced matrix along the manifold of axisymmetric
solutions.  A(z) = mode-n linearisation (complex-linear, structural kernel = dangling function, structural
cokernel of complex dim 1).  Extra kernel <=> Phi(z) = [u; c]^T A(z) v = 0 (2 complex = 4 real conditions),
u, v = smallest non-structural singular pair, c = cokernel.   usage: bif3.py N n maxit [in.pkl|-] [pp0] [seed] [tag]
"""
import sys, pickle, time, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
import bif2 as b2
from bif2 import pr0, pr1, embed, vtree, NV, N, n, maxit, inp, pp0, seed, tag
from nae import pad

def btan(c):                                             # tangent in B_1 (cos theta harmonic), mode n
    out = jax.tree_util.tree_map(jnp.zeros_like, b2.zt)
    out['B'][0] = out['B'][0].at[0, 1:3].set(c)
    return out

def run():
    if inp:
        d = pickle.load(open(inp, 'rb'))
        p = pad({k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in d['p'].items()}, pr0)
    else:
        p, res = b2.make_seed()
    z = np.array(pr0.pack(p))
    R0 = jax.jit(lambda zz: pr0.residual(pr0.unpack(zz)))
    J0 = jax.jit(jax.jacfwd(lambda zz: pr0.residual(pr0.unpack(zz))))
    R1 = lambda q: pr1.residual(q)
    Afun = jax.jit(lambda zz: jax.jacfwd(lambda vf: jax.jvp(R1, (embed(pr0.unpack(zz)),), (vtree(vf),))[1])(jnp.zeros(NV)))
    Bfun = jax.jit(lambda zz: jax.jacfwd(lambda c: jax.jvp(R1, (embed(pr0.unpack(zz)),), (btan(c),))[1])(jnp.zeros(2)))
    def project(z):
        for _ in range(8):
            r = np.array(R0(z))
            if np.linalg.norm(r) < 1e-13: break
            z = z - np.linalg.lstsq(np.array(J0(z)), r, rcond=1e-11)[0]
        return z, float(np.linalg.norm(np.array(R0(z))))
    def spec(z):
        A = np.array(Afun(z)); U, s, Vt = np.linalg.svd(A, full_matrices=False)
        ns = int(np.sum(s < 1e-10 * s[0]))               # structural kernel
        return A, U, s, Vt, ns
    z, e = project(z); zref = z.copy()
    A, U, s, Vt, ns = spec(z)
    print("start: seedres %.1e structural kernel %d; lowest non-structural sv/s0: %s" % (e, ns, ' '.join('%.1e' % a for a in s[NV - ns - 8:NV - ns] / s[0])), flush=True)
    ns0 = ns; h = 1e-6; t0 = time.time()
    for it in range(maxit):
        k = NV - ns0
        sig = s[k - 1]
        V2 = Vt[k - 2:k].T; U2 = U[:, k - 2:k]
        Bc = np.array(Bfun(z)); Ur = U[:, :k]
        C = Bc - Ur @ (Ur.T @ Bc); C, _ = np.linalg.qr(C)
        U4 = np.concatenate([U2, C], 1)
        Phi = U4.T @ A @ V2
        _, s0, Vt0 = np.linalg.svd(np.array(J0(z)), full_matrices=True)
        T = Vt0[int(np.sum(s0 > 1e-9 * s0[0])):].T
        D = np.stack([(U4.T @ (np.array(Afun(z + h * T[:, j])) - np.array(Afun(z - h * T[:, j]))) @ V2 / (2 * h)).ravel() for j in range(T.shape[1])], 1)
        sD = np.linalg.svd(D, compute_uv=False)
        dt = np.linalg.lstsq(D, -Phi.ravel(), rcond=1e-8)[0]
        best = None
        for a in (1.0, 0.5, 0.25, 0.1, 0.03, 0.01):
            z2, e2 = project(z + a * T @ dt)
            if e2 > 1e-10 or not np.all(np.isfinite(z2)): continue
            A2, Ux, sx, Vx, nsx = spec(z2)
            sg2 = sx[NV - ns0 - 1]
            if best is None or sg2 < best[0]:
                best = (sg2, z2, A2, Ux, sx, Vx, a)
            if sg2 < 0.5 * sig: break
        if best is None or best[0] >= sig:
            print("no decrease at it %d (sigma %.3e)" % (it, sig)); break
        sgn, z, A, U, s, Vt, a = best
        print("it %d sigma/s0 %.3e step %.2f |dt| %.2e sv(D) %s dist %.2f %ds" % (it, sgn / s[0], a, np.linalg.norm(dt), ' '.join('%.1e' % a for a in sD[:5]), np.linalg.norm(z - zref), time.time() - t0), flush=True)
        if sgn < 1e-13 * s[0]: break
    k = NV - ns0
    p = pr0.unpack(jnp.array(z)); v = Vt[k - 1]; v2 = Vt[k - 2]
    pickle.dump({'p': {kk: ([np.array(a) for a in vv] if isinstance(vv, list) else np.array(vv)) for kk, vv in p.items()},
                 'v': v, 'v2': v2, 'sigma': s[k - 1] / s[0], 'N': N, 'n': n}, open('swarm/P2/bif3_N%d_n%d%s.pkl' % (N, n, tag), 'wb'))
    B = p['B']; rd = lambda a: np.round(np.array(a), 4)
    print("FINAL N %d n %d sigma/s0 %.2e (next sv %.2e) seedres %.1e | iota %s pp %s I %s G %s" % (N, n, s[k - 1] / s[0], s[k - 3] / s[0], float(np.linalg.norm(np.array(R0(z)))), rd(p['iota']), rd(p['pp']), rd(p['I']), rd(p['G'])))
    print("  B1 %s B2 %s B3 %s B4 %s" % (rd(B[0][:, 0]), rd(B[1][:, 0]), rd(B[2][:, 0]) if N >= 3 else '', rd(B[3][:, 0]) if N >= 4 else ''))
    print("  axis x0 %s x1 %s" % (rd(p['x'][0][0, 0]), np.round(np.array(p['x'][1][:, 0]), 3).tolist()))
    vt = b2.vunravel(jnp.array(v))
    print("  kernel vector (unit norm): axis (cos|sin) %s ; |x1| %.3f |x2| %.3f |x3| %.3f |x4| %.3f" % (np.round(np.array(vt['x'][0][0]), 4).tolist(), *[float(jnp.linalg.norm(vt['x'][j])) for j in range(1, 5)]))

run()
