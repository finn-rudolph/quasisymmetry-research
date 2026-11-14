"""Minimise the second-order obstruction Q along the bifurcation locus B_n of P_N:
   B_n = {(za, v): R_axi(za) = 0, J_n(za) v = 0, v radial cos(n phi) axis coeff 1, radial sin 0},
   Q(za, v) = min_z2 | R''[V,V]/2 + J Z2 |  (z2 in harmonics 0, 2; variable projection),
by tangent Gauss-Newton steps (Kaufman Jacobian, linearised constraints) followed by Newton projection onto B_n.
usage: lsred.py seed.pkl iters out.pkl [free_pp0 0/1] [txt label]"""
import sys, time, pickle, numpy as np, jax, jax.numpy as jnp
import naetools
fn, iters, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
if len(sys.argv) > 4 and sys.argv[4] == '1': naetools.FIXA.pop(('pp', None, 0), None)
from naetools import load_axi, Modes
raw = pickle.load(open(fn, 'rb')); N, n = raw['N'], raw['n']
pa, p0 = load_axi(raw['z0'], N)
za = np.array(pa.pack(p0)); na = len(za)
M1, M = Modes(pa, N, n, 1), Modes(pa, N, n, 2)
ic1, is1 = M1.axis_index(1, 0, 1), M1.axis_index(1, 0, 2)
g1 = np.array([i for i in M1.geo(1) if i not in (ic1, is1)])
ic, is_ = M.axis_index(1, 0, 1), M.axis_index(1, 0, 2)
geo1 = np.array([i for i in M.geo(1) if i not in (ic, is_)]); geo2 = M.geo(2)
E1 = np.array(jax.jacfwd(M1.embed)(jnp.array(za))); E = np.array(jax.jacfwd(M.embed)(jnp.array(za)))
nv = len(g1)
fa = jax.jit(lambda z: pa.residual(pa.unpack(z))); Ja = jax.jit(jax.jacfwd(lambda z: pa.residual(pa.unpack(z))))
def mkjac(Mx):
    f = lambda zz: Mx.pr.residual(Mx.unr(zz))
    jv = jax.jit(lambda z, Vt: jax.vmap(lambda t: jax.jvp(f, (z,), (t,))[1])(Vt))
    def jac(z, chunk=48):
        z = jnp.array(z, dtype=complex); nz = z.shape[0]; cols = []
        for i in range(0, nz, chunk):
            Vt = np.zeros((chunk, nz), dtype=complex); k = min(chunk, nz - i)
            Vt[np.arange(k), i + np.arange(k)] = 1.0
            cols.append(np.array(jv(z, jnp.array(Vt)))[:k])
        return np.concatenate(cols, 0).T
    return jax.jit(f), jac
res1, jac1 = mkjac(M1); res2, jac2 = mkjac(M)
def V1of(vf):
    V = np.zeros(len(M1.zq0)); V[g1] = vf; V[ic1] = 1.0; return V
def VMof(vf):
    V1 = V1of(vf); V = np.zeros(len(M.zq0))
    for part in (1, 2): V[M.geo(1, part)] = V1[M1.geo(1, part)]
    return V
def cons(za_, vf):
    zb = np.array(M1.embed(jnp.array(za_)))
    r1 = np.array(jax.jvp(lambda zz: M1.pr.residual(M1.unr(zz)), (jnp.array(zb),), (jnp.array(V1of(vf)),))[1])
    return np.concatenate([np.array(fa(za_)), r1])
def cons_jac(za_, vf, h=1e-30):
    zb = np.array(M1.embed(jnp.array(za_)))
    Jc = jac1(zb + 1j * h * V1of(vf))
    J, H = Jc.real, Jc.imag / h
    ra = np.array(Ja(za_))
    return np.concatenate([np.concatenate([ra, np.zeros((ra.shape[0], nv))], 1), np.concatenate([H @ E1, J[:, g1]], 1)], 0)
def project(za_, vf, tol=1e-12, maxit=12):
    for it in range(maxit):
        c = cons(za_, vf); nc = np.linalg.norm(c)
        if nc < tol: break
        Jc = cons_jac(za_, vf)
        d = -np.linalg.lstsq(Jc, c, rcond=1e-12)[0]
        za_, vf = za_ + d[:na], vf + d[na:]
    return za_, vf, np.linalg.norm(cons(za_, vf))
m = 8
def circle(zb, V, jac=False):
    r = 1.0 / max(np.linalg.norm(V), 1.0); ts = r * np.exp(2j * np.pi * np.arange(m) / m)
    if not jac:
        Rs = [np.array(res2(jnp.array(zb + t * V, dtype=complex))) for t in ts]
        return [np.real(sum(Rs[l] * ts[l] ** (-k) for l in range(m)) / m) for k in range(3)]
    C = [0.0, 0.0, 0.0]
    for l in range(m):
        Jl = jac2(zb + ts[l] * V)
        for k in range(3): C[k] = C[k] + np.real(Jl * (ts[l] ** (-k) / m))
    return C
def Qval(za_, vf):
    zb = np.array(M.embed(jnp.array(za_))); V = VMof(vf)
    q = circle(zb, V)[2]
    J0 = jac2(zb).real
    Jz = np.concatenate([J0 @ E, J0[:, geo2]], 1)
    z2 = -np.linalg.lstsq(Jz, q, rcond=1e-11)[0]
    return np.linalg.norm(q + Jz @ z2), q + Jz @ z2, z2, Jz
def Qjac(za_, vf, z2, Jz):
    zb = np.array(M.embed(jnp.array(za_))); V = VMof(vf)
    C0, C1, C2 = circle(zb, V, jac=True)
    Z2 = E @ z2[:na]; Z2[geo2] += z2[na:]
    h = 1e-30; HZ = jac2(zb + 1j * h * Z2).imag / h
    A = np.concatenate([(C2 + HZ) @ E, C1[:, geo1]], 1)
    U, s, _ = np.linalg.svd(Jz, full_matrices=False); U = U[:, s > 1e-11 * s[0]]
    return A - U @ (U.T @ A)
def save(za_, vf, Q):
    pz = pa.unpack(jnp.array(za_))
    pickle.dump({'z0': {k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in pz.items()},
                 'v': vf, 'N': N, 'n': n, 'Q': Q}, open(out, 'wb'))
vf = np.array(raw['v'])
za, vf, nc = project(za, vf)
Q, r, z2, Jz = Qval(za, vf)
t0 = time.time()
print("start: |C| %.1e Q %.5e" % (nc, Q), flush=True)
mu = 1e-6
for it in range(iters):
    A = Qjac(za, vf, z2, Jz)
    Jc = cons_jac(za, vf)
    Uc, sc, Vct = np.linalg.svd(Jc, full_matrices=True)
    rk = int(np.sum(sc > 1e-10 * sc[0])); K = Vct[rk:].T          # tangent space of B_n (incl. v-gauge)
    AK = A @ K
    best = None
    for mu_ in [mu * 10.0 ** k for k in (-2, -1, 0, 1, 2, 3)]:
        y = -np.linalg.solve(AK.T @ AK + mu_ * (AK ** 2).sum() / AK.shape[1] * np.eye(AK.shape[1]), AK.T @ r)
        d = K @ y
        zn, vn, ncn = project(za + d[:na], vf + d[na:])
        if ncn > 1e-9: continue
        Qn, rn, z2n, Jzn = Qval(zn, vn)
        if best is None or Qn < best[0]: best = (Qn, zn, vn, rn, z2n, Jzn, mu_, ncn, np.linalg.norm(d))
        if Qn < Q * 0.9: break
    if best is None or best[0] >= Q:
        mu *= 100; print("it %d: no decrease (mu -> %.0e)" % (it, mu), flush=True)
        if mu > 1e6: break
        continue
    Q, za, vf, r, z2, Jz, mu, ncn, dn = best
    mu = max(mu / 10, 1e-12)
    pz = pa.unpack(jnp.array(za))
    print("it %d Q %.5e |C| %.0e |step| %.2e dimT %d | iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f |v| %.1f (%.0fs)" % (it, Q, ncn, dn, K.shape[1],
          float(pz['iota'][0]), float(pz['B'][0][0, 0]), float(pz['pp'][0]), float(pz['I'][0]), np.linalg.norm(vf), time.time() - t0), flush=True)
    save(za, vf, Q)
