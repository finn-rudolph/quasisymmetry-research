"""Levenberg-Marquardt minimisation of |o| along the bifurcation locus B_n (SS class by default): step y along T B_n
minimising |o + D o y|^2 + mu |y|^2 (metric: plain coefficients), then Newton projection back onto B_n.
Prints |o|, the part of o outside range(D o|_T), rank of D o|_T and the low-order constants.
usage: ogn.py seed.pkl out.pkl [free_pp 0/1] [iters] [sym 0/1]"""
import sys, time, pickle, numpy as np, jax, jax.numpy as jnp
_a = sys.argv[1:]
iters = int(_a[3]) if len(_a) > 3 else 20
sys.argv = [sys.argv[0], _a[0], _a[1], _a[2] if len(_a) > 2 else '0', '0', '0', _a[4] if len(_a) > 4 else '1']
exec(open('swarm/M10/ohom.py').read().split("t0 = time.time()")[0])


def local(za, vf):
    o, z2, U, Jz = ob(za, vf)
    Jc = b.cons_jac(za, vf); s, Vt = np.linalg.svd(Jc, full_matrices=False)[1:]
    rk = int(np.sum(s > 1e-10 * s[0])); K = Vt[rk:].T
    _, _, Dza, Dv = parts(za, vf, z2)
    A = np.concatenate([Dza, Dv], 1) @ K; A = A - U @ (U.T @ A)
    ua, sa, va = np.linalg.svd(A, full_matrices=False)
    ra = int(np.sum(sa > 1e-9 * max(sa[0], 1e-300)))
    h = np.linalg.norm(o - ua[:, :ra] @ (ua[:, :ra].T @ o))
    return o, A, K, sa, ra, h


t0 = time.time()
za, vf, nc = b.project(za, vf)
o, A, K, sa, ra, h = local(za, vf); Q = np.linalg.norm(o)
print("start Q %.5e outside %.3e rank %d s.v. %s | %s" % (Q, h, ra, " ".join("%.1e" % x for x in sa[:ra + 1]), info(np.concatenate([za, vf]))), flush=True)
mu = 1e-4
for it in range(iters):
    best = None
    for mu_ in [mu * 10.0 ** k for k in (-2, -1, 0, 1, 2, 3)]:
        y = -np.linalg.solve(A.T @ A + mu_ * (sa[0] ** 2) * np.eye(A.shape[1]), A.T @ o)
        d = K @ y
        zn, vn, ncn = b.project(za + d[:na], vf + d[na:])
        if ncn > 1e-9: continue
        on, An, Kn, san, ran, hn = local(zn, vn); Qn = np.linalg.norm(on)
        if best is None or Qn < best[0]: best = (Qn, zn, vn, on, An, Kn, san, ran, hn, mu_, np.linalg.norm(d))
        if Qn < 0.9 * Q: break
    if best is None or best[0] >= Q:
        mu *= 100; print("it %d no decrease (mu -> %.0e)" % (it, mu), flush=True)
        if mu > 1e4: break
        continue
    Q, za, vf, o, A, K, sa, ra, h, mu, dn = best
    mu = max(mu / 10, 1e-10)
    print("it %d Q %.5e outside %.3e rank %d s.v. %s |step| %.1e | %s (%.0fs)" % (it, Q, h, ra, " ".join("%.1e" % x for x in sa[:ra + 1]),
          dn, info(np.concatenate([za, vf])), time.time() - t0), flush=True)
    pickle.dump({'z0': tree_np(b.pa.unpack(jnp.array(za))), 'v_sym' if sym else 'v': vf, 'N': N, 'n': n, 'Q': Q, 'h': h},
                open(_a[1], 'wb'))
