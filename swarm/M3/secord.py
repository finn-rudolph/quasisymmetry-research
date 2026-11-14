"""Second-order perturbation system about an axisymmetric base, mode n (harmonic 1) and 2n (harmonic 2):
   G(za, vf, z2a, z2g) = [ R_axi(za) ; J(zb) V ; R''(zb)[V,V]/2 + J(zb) Z2 ]
zb = embed(za), V = v at harmonic 1 (radial cos(n phi) axis coeff = 1, radial sin = 0), Z2 = E z2a + z2g (harmonic 2).
G = 0  <=>  the base is a bifurcation seed AND the second-order (quadratic) obstruction vanishes there.
Derivatives of R along V by exact interpolation on a complex circle (R is a cubic polynomial along V).
usage: secord.py start.pkl maxit out.pkl [free_pp0 0/1] [w2 weight of the second-order block]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from naetools import load_axi, Modes, lm, FIXA
import naetools
fn, maxit, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
freepp = len(sys.argv) > 4 and sys.argv[4] == '1'
w2 = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
raw = pickle.load(open(fn, 'rb')); N, n = raw['N'], raw['n']
if freepp: naetools.FIXA.pop(('pp', None, 0), None)
pa, p0 = load_axi(raw['z0'], N)
za = np.array(pa.pack(p0)); na = len(za)
M = Modes(pa, N, n, 2)
ic, is_ = M.axis_index(1, 0, 1), M.axis_index(1, 0, 2)
geo1 = np.array([i for i in M.geo(1) if i not in (ic, is_)]); geo2 = M.geo(2)
E = np.array(jax.jacfwd(M.embed)(jnp.array(za)))
nv = len(geo1); n2a = na; n2g = len(geo2)
# v from the seed file: it was stored in M1 (nf=1) geo coordinates without the two axis entries
M1 = Modes(pa, N, n, 1)
ic1, is1 = M1.axis_index(1, 0, 1), M1.axis_index(1, 0, 2)
geo1_1 = np.array([i for i in M1.geo(1) if i not in (ic1, is1)])
def lift1(vec):            # M1 flat (harmonic 1) -> M flat (harmonic 1)
    o = np.zeros(len(M.zq0))
    for part in (1, 2):
        o[M.geo(1, part)] = vec[M1.geo(1, part)]
    return o
if 'z2a' in raw:
    vf0, z2a0, z2g0 = raw['vf'], raw['z2a'], raw['z2g']
else:
    v1 = np.zeros(len(M1.zq0)); v1[geo1_1] = raw['v']; v1[ic1] = 1.0
    vf0 = lift1(v1)[geo1]; z2a0 = np.zeros(n2a); z2g0 = np.zeros(n2g)
fa = jax.jit(lambda z: pa.residual(pa.unpack(z)))
Ja = jax.jit(jax.jacfwd(lambda z: pa.residual(pa.unpack(z))))
resc = jax.jit(lambda z: M.pr.residual(M.unr(z)))
_jv = jax.jit(lambda z, Vt: jax.vmap(lambda t: jax.jvp(lambda zz: M.pr.residual(M.unr(zz)), (z,), (t,))[1])(Vt))
def jacc(z, chunk=48):
    z = jnp.array(z, dtype=complex); nz = z.shape[0]; cols = []
    for i in range(0, nz, chunk):
        Vt = np.zeros((chunk, nz), dtype=complex)
        k = min(chunk, nz - i); Vt[np.arange(k), i + np.arange(k)] = 1.0
        cols.append(np.array(_jv(z, jnp.array(Vt)))[:k])
    return np.concatenate(cols, 0).T
m = 8
def split(w):
    return w[:na], w[na:na + nv], w[na + nv:na + nv + n2a], w[na + nv + n2a:]
def Vof(vf):
    V = np.zeros(len(M.zq0)); V[geo1] = vf; V[ic] = 1.0; return V
def circle(zb, V, jac=False):
    r = 1.0 / max(np.linalg.norm(V), 1.0)
    ts = r * np.exp(2j * np.pi * np.arange(m) / m)
    Rs = [np.array(resc(jnp.array(zb + t * V))) for t in ts]
    c = [sum(Rs[l] * ts[l] ** (-k) for l in range(m)) / m for k in range(4)]
    out = [np.real(ci) for ci in c]
    if jac:
        C = [0.0, 0.0, 0.0]
        for l in range(m):
            Jl = jacc(zb + ts[l] * V)
            for k in range(3):
                C[k] = C[k] + np.real(Jl * (ts[l] ** (-k) / m))
            del Jl
        return out, C
    return out
def F(w):
    za_, vf, z2a, z2g = split(w)
    zb = np.array(M.embed(jnp.array(za_))); V = Vof(vf)
    c = circle(zb, V)
    Z2 = E @ z2a; Z2[geo2] += z2g
    jz2 = np.array(jax.jvp(lambda z: M.pr.residual(M.unr(z)), (jnp.array(zb),), (jnp.array(Z2),))[1])
    return np.concatenate([np.array(fa(za_)), c[1], w2 * (c[2] + jz2)])
def Jf(w):
    za_, vf, z2a, z2g = split(w)
    zb = np.array(M.embed(jnp.array(za_))); V = Vof(vf)
    c, (C0, C1, C2) = circle(zb, V, jac=True)
    Z2 = E @ z2a; Z2[geo2] += z2g
    h = 1e-30
    HZ = np.array(jacc(jnp.array(zb + 1j * h * Z2, dtype=complex))).imag / h
    ra = np.array(Ja(za_)); nra = ra.shape[0]; nr = C0.shape[0]
    top = np.concatenate([ra, np.zeros((nra, nv + n2a + n2g))], 1)
    mid = np.concatenate([C1 @ E, C0[:, geo1], np.zeros((nr, n2a + n2g))], 1)
    bot = w2 * np.concatenate([(C2 + HZ) @ E, C1[:, geo1], C0 @ E, C0[:, geo2]], 1)
    return np.concatenate([top, mid, bot], 0)
w = np.concatenate([za, vf0, z2a0, z2g0])
if 'z2a' not in raw:      # initialise z2 by linear least squares at fixed (za, v)
    import time; t0 = time.time()
    Jw = Jf(w); f0 = F(w); cols = slice(na + nv, len(w))
    nra_ = len(fa(za)); nr_ = (len(f0) - nra_) // 2
    rows = slice(nra_ + nr_, len(f0))
    dz = np.linalg.lstsq(Jw[rows, cols], -f0[rows], rcond=1e-12)[0]
    w[na + nv:] += dz
    print("z2 initialised (%.0fs)" % (time.time() - t0), flush=True)
f0 = F(w); nra = len(fa(za)); nr = (len(f0) - nra) // 2
print("start |G| %.3e: axi %.1e, order-1 %.1e, order-2 %.3e" % (np.linalg.norm(f0), np.linalg.norm(f0[:nra]), np.linalg.norm(f0[nra:nra + nr]), np.linalg.norm(f0[nra + nr:])), flush=True)
def save(w):
    za_, vf, z2a, z2g = split(w); pz = pa.unpack(jnp.array(za_))
    v1 = np.zeros(len(M1.zq0))
    V = Vof(vf)
    for part in (1, 2): v1[M1.geo(1, part)] = V[M.geo(1, part)]
    pickle.dump({'z0': {k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in pz.items()},
                 'v': v1[geo1_1], 'vf': vf, 'z2a': z2a, 'z2g': z2g, 'N': N, 'n': n}, open(out, 'wb'))
for rnd in range(max(1, maxit // 10)):
    w, nrm = lm(F, Jf, w, maxit=10, verbose=False)
    f = F(w); pz = pa.unpack(jnp.array(w[:na]))
    print("round %d |G| %.3e: axi %.1e, order-1 %.1e, order-2 %.3e | iota0 %.4f etabar %.4f pp0 %.4f |v| %.1f" % (rnd, nrm,
          np.linalg.norm(f[:nra]), np.linalg.norm(f[nra:nra + nr]), np.linalg.norm(f[nra + nr:]) / w2, float(pz['iota'][0]),
          float(pz['B'][0][0, 0]), float(pz['pp'][0]), np.linalg.norm(w[na:na + nv])), flush=True)
    save(w)
    if nrm < 1e-13: break
