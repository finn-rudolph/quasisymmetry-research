"""Minimise the linear slope s_n(z0) = min_v |J_n(z0) v| (axis radial cos coeff 1, radial sin 0) over the
axisymmetric solution manifold A_N (G0 frozen; p'(0) frozen unless free_pp0 = 1), by variable projection:
tangent Gauss-Newton steps (Kaufman Jacobian P_perp R''[V, .] E) on T A_N, Newton projection back onto A_N.
s_n = 0 <=> bifurcation seed.  usage: slopemin.py start.pkl N n iters out.pkl [free_pp0]"""
import sys, time, pickle, numpy as np, jax, jax.numpy as jnp
import naetools
fn, N, n, iters, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
if len(sys.argv) > 6 and sys.argv[6] == '1': naetools.FIXA.pop(('pp', None, 0), None)
from naetools import load_axi, Modes
raw = pickle.load(open(fn, 'rb'))
if 'z0' in raw: raw = raw['z0']
pa, p0 = load_axi(raw, N)
za = np.array(pa.pack(p0)); na = len(za)
M1 = Modes(pa, N, n, 1)
ic1, is1 = M1.axis_index(1, 0, 1), M1.axis_index(1, 0, 2)
g1 = np.array([i for i in M1.geo(1) if i not in (ic1, is1)])
E1 = np.array(jax.jacfwd(M1.embed)(jnp.array(za)))
fa = jax.jit(lambda z: pa.residual(pa.unpack(z))); Ja = jax.jit(jax.jacfwd(lambda z: pa.residual(pa.unpack(z))))
f1 = lambda zz: M1.pr.residual(M1.unr(zz))
jv = jax.jit(lambda z, Vt: jax.vmap(lambda t: jax.jvp(f1, (z,), (t,))[1])(Vt))
def jac1(z, chunk=48):
    z = jnp.array(z, dtype=complex); nz = z.shape[0]; cols = []
    for i in range(0, nz, chunk):
        Vt = np.zeros((chunk, nz), dtype=complex); k = min(chunk, nz - i); Vt[np.arange(k), i + np.arange(k)] = 1.0
        cols.append(np.array(jv(z, jnp.array(Vt)))[:k])
    return np.concatenate(cols, 0).T
def project(z, tol=1e-13, maxit=20):
    for _ in range(maxit):
        r = np.array(fa(z))
        if np.linalg.norm(r) < tol: break
        z = z - np.linalg.lstsq(np.array(Ja(z)), r, rcond=1e-12)[0]
    return z, np.linalg.norm(np.array(fa(z)))
def slope(z):
    J = jac1(np.array(M1.embed(jnp.array(z)))).real
    A, b = J[:, g1], J[:, ic1]
    v = np.linalg.lstsq(A, -b, rcond=1e-12)[0]
    return np.linalg.norm(A @ v + b), A @ v + b, v, A
def save(z, v, s):
    pz = pa.unpack(jnp.array(z))
    pickle.dump({'z0': {k: (np.array(x) if not isinstance(x, list) else [np.array(a) for a in x]) for k, x in pz.items()},
                 'v': v, 'N': N, 'n': n, 'slope': s}, open(out, 'wb'))
za, nc = project(za)
s, r, v, A = slope(za)
print("start: |R_axi| %.1e slope %.5e |v| %.1f" % (nc, s, np.linalg.norm(v)), flush=True)
t0 = time.time(); mu = 1e-6
for it in range(iters):
    V = np.zeros(len(M1.zq0)); V[g1] = v; V[ic1] = 1.0
    zb = np.array(M1.embed(jnp.array(za))); h = 1e-30
    H = jac1(zb + 1j * h * V).imag / h
    U, sv, _ = np.linalg.svd(A, full_matrices=False); U = U[:, sv > 1e-12 * sv[0]]
    D = H @ E1; D = D - U @ (U.T @ D)
    Uc, sc, Vct = np.linalg.svd(np.array(Ja(za)), full_matrices=True)
    K = Vct[int(np.sum(sc > 1e-10 * sc[0])):].T
    DK = D @ K; best = None
    for mu_ in [mu * 10.0 ** k for k in (-2, -1, 0, 1, 2, 3)]:
        y = -np.linalg.solve(DK.T @ DK + mu_ * (DK ** 2).sum() / DK.shape[1] * np.eye(DK.shape[1]), DK.T @ r)
        zn, ncn = project(za + K @ y)
        if ncn > 1e-10: continue
        sn, rn, vn, An = slope(zn)
        if best is None or sn < best[0]: best = (sn, zn, rn, vn, An, mu_, np.linalg.norm(K @ y))
        if sn < 0.7 * s: break
    if best is None or best[0] >= s:
        mu *= 100; print("it %d: no decrease (mu %.0e)" % (it, mu), flush=True)
        if mu > 1e6: break
        continue
    s, za, r, v, A, mu, dn = best; mu = max(mu / 10, 1e-12)
    pz = pa.unpack(jnp.array(za))
    print("it %d slope %.5e |step| %.2e dimT %d | iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f |v| %.1f (%.0fs)" % (it, s, dn, K.shape[1],
          float(pz['iota'][0]), float(pz['B'][0][0, 0]), float(pz['pp'][0]), float(pz['I'][0]), np.linalg.norm(v), time.time() - t0), flush=True)
    save(za, v, s)
    if s < 1e-12: break
