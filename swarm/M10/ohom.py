"""Second-order obstruction o on the bifurcation locus B_n of P_N in the stellarator-symmetric class, its derivative
along T B_n, and a Newton homotopy to o = 0 in the augmented unknowns u = (za, vf, z2):
   G(u, t) = [ cons(za, vf) ;  q(za, vf) + Jz(za) z2 - (1 - t) r0 ],   r0 = o at the start (t = 0),
q = R''[V,V]/2 (two-harmonic problem), Jz = [J0 E | J0 geo2] (harmonic-0 constants and harmonic-2 geometry).
t = 1 solves q + Jz z2 = 0, i.e. o = 0, on B_n.  Euler predictor, min-norm Newton corrector, adaptive steps.
usage: ohom.py seed.pkl out.pkl [free_pp 0/1] [tmax] [maxsteps] [sym 0/1]"""
import sys, time, pickle, numpy as np, jax, jax.numpy as jnp
from m10tools import Bif, tree_np
fn, out = sys.argv[1], sys.argv[2]
free_pp = len(sys.argv) > 3 and sys.argv[3] == '1'
tmax = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
maxsteps = int(sys.argv[5]) if len(sys.argv) > 5 else 60
sym = not (len(sys.argv) > 6 and sys.argv[6] == '0')
raw = pickle.load(open(fn, 'rb')); N, n = raw['N'], raw['n']
b = Bif(raw['z0'], N, n, sym=sym, free_pp=free_pp)
za = b.za0.copy(); vf = np.array(raw['v_sym'] if 'v_sym' in raw else raw['v'])
M2 = b.M2; pos2 = M2.pos; E2p = b.E2[pos2]; cols1 = np.concatenate([pos2, b.geo1]); npos = len(pos2)
na, nv = b.na, b.nv; nz2 = na + len(b.geo2)
m = 8


def parts(za, vf, z2):
    """q, Jz, and the derivative blocks of q + Jz z2 w.r.t. (za, vf)."""
    zb = np.array(M2.embed(jnp.array(za))); V = b.V2(vf)
    rad = 1.0 / max(np.linalg.norm(V), 1.0); ts = rad * np.exp(2j * np.pi * np.arange(m) / m)
    C1 = 0.0; C2 = 0.0; q = 0.0
    for l in range(m):
        zl = zb + ts[l] * V
        Jl = M2.jac(zl, cols1)
        C1 = C1 + Jl * (ts[l] ** (-1) / m); C2 = C2 + Jl * (ts[l] ** (-2) / m)
        q = q + np.array(M2.f(jnp.array(zl, dtype=complex))) * (ts[l] ** (-2) / m)
    C1, C2, q = C1.real, C2.real, np.real(q)
    J0 = M2.jac(zb, np.concatenate([pos2, b.geo2])).real
    Jz = np.concatenate([J0[:, :npos] @ E2p, J0[:, npos:]], 1)
    Z2 = np.zeros(len(M2.zq0)); Z2[pos2] = E2p @ z2[:na]; Z2[b.geo2] += z2[na:]
    h = 1e-30
    HZ = M2.jac(zb + 1j * h * Z2, pos2).imag / h
    Dza = (C2[:, :npos] + HZ) @ E2p
    Dv = C1[:, npos:]
    return q, Jz, Dza, Dv


def ob(za, vf):
    q, Jz, Dza, Dv = parts(za, vf, np.zeros(nz2))
    U, s, _ = np.linalg.svd(Jz, full_matrices=False); U = U[:, s > 1e-11 * s[0]]
    z2 = -np.linalg.lstsq(Jz, q, rcond=1e-11)[0]
    o = q + Jz @ z2
    return o, z2, U, Jz


def G(u, t, r0):
    za, vf, z2 = u[:na], u[na:na + nv], u[na + nv:]
    q, Jz, _, _ = parts(za, vf, z2)
    return np.concatenate([b.cons(za, vf), q + Jz @ z2 - (1 - t) * r0])


def DG(u):
    za, vf, z2 = u[:na], u[na:na + nv], u[na + nv:]
    q, Jz, Dza, Dv = parts(za, vf, z2)
    Jc = b.cons_jac(za, vf)
    top = np.concatenate([Jc, np.zeros((Jc.shape[0], nz2))], 1)
    bot = np.concatenate([Dza, Dv, Jz], 1)
    return np.concatenate([top, bot], 0)


def info(u):
    pz = b.pa.unpack(jnp.array(u[:na]))
    big = max(float(np.abs(np.array(a)).max()) for a in pz['x'] + pz['B'] + pz['beta'])
    return "iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f |v| %.1f max|coef| %.2f" % (float(pz['iota'][0]), float(pz['B'][0][0, 0]),
            float(pz['pp'][0]), float(pz['I'][0]), np.linalg.norm(u[na:na + nv]), big)


t0 = time.time()
za, vf, nc = b.project(za, vf)
o0, z20, U, Jz = ob(za, vf)
u = np.concatenate([za, vf, z20]); r0 = o0.copy()
print("N %d n %d sym %s free_pp %s: |C| %.1e  Q = |o| %.5e  (range part %.1e) | %s" % (N, n, sym, free_pp, nc, np.linalg.norm(o0),
      np.linalg.norm(o0 - (o0 - U @ (U.T @ o0))), info(u)), flush=True)
# local structure: D o along T B_n
Jc = b.cons_jac(za, vf); s, Vt = np.linalg.svd(Jc, full_matrices=False)[1:]
rk = int(np.sum(s > 1e-10 * s[0])); K = Vt[rk:].T
_, _, Dza, Dv = parts(za, vf, z20)
A = np.concatenate([Dza, Dv], 1) @ K; A = A - U @ (U.T @ A)
sa = np.linalg.svd(A, compute_uv=False)
y = np.linalg.lstsq(A, -o0, rcond=1e-10)[0]
print("dim T B_n %d; s.v. of D o|_T: %s ; rank span{o, D o} %d ; min-norm linear step to o=0: |y| %.2e, residual %.1e" % (
      K.shape[1], " ".join("%.2e" % x for x in sa[:10]), np.linalg.matrix_rank(np.concatenate([o0[:, None], A], 1), 1e-8 * max(sa[0], 1e-300)),
      np.linalg.norm(y), np.linalg.norm(o0 + A @ y)), flush=True)
t, dt, step = 0.0, 0.02, 0
while t < tmax - 1e-12 and step < maxsteps and dt > 1e-5:
    step += 1
    D = DG(u)
    tang = -np.linalg.lstsq(D, np.concatenate([np.zeros(D.shape[0] - len(r0)), r0]), rcond=1e-11)[0]
    tn = min(tmax, t + dt); ok = False
    un = u + (tn - t) * tang
    for it in range(10):
        g = G(un, tn, r0); ng = np.linalg.norm(g)
        if ng < 1e-11: ok = True; break
        if it > 0 and ng > 0.5 * ngo: break
        ngo = ng
        un = un - np.linalg.lstsq(DG(un) if it > 0 else D, g, rcond=1e-11)[0]
    if ok:
        u, t = un, tn; dt = min(dt * 1.6, 0.2)
        o, _, _, _ = ob(u[:na], u[na:na + nv])
        print("t %.4f ok (%d its) |o| %.4e | %s (%.0fs)" % (t, it, np.linalg.norm(o), info(u), time.time() - t0), flush=True)
        pickle.dump({'z0': tree_np(b.pa.unpack(jnp.array(u[:na]))), 'v_sym' if sym else 'v': u[na:na + nv], 'N': N, 'n': n,
                     't': t, 'sym': sym}, open(out, 'wb'))
    else:
        dt /= 3; print("t %.4f failed (|G| %.1e after %d its), dt -> %.4f" % (tn, ng, it, dt), flush=True)
print("end t %.4f" % t)
