"""Newton homotopy from a bifurcation seed of P_{N-1} to one of P_N: the equations new in P_N (E2, E3, E4 at order N;
E1, E5 at order N-1) are multiplied by lam, in both the axisymmetric and the mode-n block; lam = 0 is solved
exactly by the padded P_{N-1} seed. Bordered Newton (min-norm LM) at each lam, adaptive steps.
usage: homot.py seedP_{N-1}.pkl N n out.pkl [free_pp0]"""
import sys, time, pickle, numpy as np, jax, jax.numpy as jnp
import naetools
fn, N, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
if len(sys.argv) > 5 and sys.argv[5] == '1': naetools.FIXA.pop(('pp', None, 0), None)
from naetools import load_axi, Modes, lm
raw = pickle.load(open(fn, 'rb'))
pa, p0 = load_axi(raw['z0'], N)
za = np.array(pa.pack(p0)); na = len(za)
M1 = Modes(pa, N, n, 1)
ic1, is1 = M1.axis_index(1, 0, 1), M1.axis_index(1, 0, 2)
g1 = np.array([i for i in M1.geo(1) if i not in (ic1, is1)])
E1 = np.array(jax.jacfwd(M1.embed)(jnp.array(za)))
def newrows(prob):
    parts = prob.residual_parts(prob.zeros()); mask = []
    top = {'E1': N - 1, 'E2': N, 'E3': N, 'E4': N, 'E5': N - 1}
    for key in ('E1', 'E2', 'E3', 'E4', 'E5'):
        o0 = {'E1': 0, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 0}[key]
        for i, a in enumerate(parts[key]):
            mask.append(np.full(np.size(a), (o0 + i) == top[key]))
    return np.concatenate(mask)
mA, m1 = newrows(pa), newrows(M1.pr)
print("new rows: axi %d of %d, mode-n %d of %d" % (mA.sum(), len(mA), m1.sum(), len(m1)), flush=True)
fa = jax.jit(lambda z: pa.residual(pa.unpack(z))); Ja = jax.jit(jax.jacfwd(lambda z: pa.residual(pa.unpack(z))))
f1 = lambda zz: M1.pr.residual(M1.unr(zz))
jv = jax.jit(lambda z, Vt: jax.vmap(lambda t: jax.jvp(f1, (z,), (t,))[1])(Vt))
def jac1(z, chunk=48):
    z = jnp.array(z, dtype=complex); nz = z.shape[0]; cols = []
    for i in range(0, nz, chunk):
        Vt = np.zeros((chunk, nz), dtype=complex); k = min(chunk, nz - i); Vt[np.arange(k), i + np.arange(k)] = 1.0
        cols.append(np.array(jv(z, jnp.array(Vt)))[:k])
    return np.concatenate(cols, 0).T
def Vof(vf):
    V = np.zeros(len(M1.zq0)); V[g1] = vf; V[ic1] = 1.0; return V
C0 = None
def mk(lam):
    wA = np.ones(len(mA)); w1 = np.ones(len(m1))
    def F(w):
        zb = np.array(M1.embed(jnp.array(w[:na])))
        r1 = np.array(jax.jvp(f1, (jnp.array(zb),), (jnp.array(Vof(w[na:])),))[1])
        f = np.concatenate([wA * np.array(fa(w[:na])), w1 * r1])
        return f if C0 is None else f - (1.0 - lam) * C0
    def Jf(w):
        zb = np.array(M1.embed(jnp.array(w[:na]))); h = 1e-30
        Jc = jac1(zb + 1j * h * Vof(w[na:])); J, H = Jc.real, Jc.imag / h
        top = np.concatenate([np.array(Ja(w[:na])), np.zeros((len(mA), len(g1)))], 1) * wA[:, None]
        bot = np.concatenate([H @ E1, J[:, g1]], 1) * w1[:, None]
        return np.concatenate([top, bot], 0)
    return F, Jf
# v at lam = 0: pad the P_{N-1} kernel vector
Mo = Modes(load_axi(raw['z0'], N - 1)[0], N - 1, n, 1)
ico, iso = Mo.axis_index(1, 0, 1), Mo.axis_index(1, 0, 2)
go = np.array([i for i in Mo.geo(1) if i not in (ico, iso)])
Vo = np.zeros(len(Mo.zq0)); Vo[go] = raw['v']; Vo[ico] = 1.0
sys.path.insert(0, 'swarm/P2'); from nae import pad
Vn = np.array(jax.flatten_util.ravel_pytree(pad(Mo.unr(jnp.array(Vo)), M1.pr))[0])
w = np.concatenate([za, Vn[g1]])
F1, _ = mk(1.0); C0 = F1(w)
print("Newton homotopy F(w) - (1-lam) F(w0): |F(w0)| %.2e, on new rows %.2e, old rows %.1e" % (np.linalg.norm(C0),
      np.linalg.norm(C0[np.concatenate([mA, m1])]), np.linalg.norm(C0[~np.concatenate([mA, m1])])), flush=True)
lam, dl, t0 = 0.0, 0.05, time.time()
while lam < 1.0 and dl > 1e-4:
    lt = min(1.0, lam + dl); F, Jf = mk(lt)
    wt, nr = lm(F, Jf, w.copy(), maxit=12, tol=1e-12, verbose=False)
    if nr < 1e-11:
        lam, w = lt, wt; dl = min(dl * 1.5, 0.2)
        pz = pa.unpack(jnp.array(w[:na]))
        print("lam %.4f ok |F| %.1e | iota0 %.4f etabar %.4f pp0 %.4f I2 %.4f |v| %.1f |B_N| %.2f (%.0fs)" % (lam, nr, float(pz['iota'][0]),
              float(pz['B'][0][0, 0]), float(pz['pp'][0]), float(pz['I'][0]), np.linalg.norm(w[na:]), float(jnp.linalg.norm(pz['B'][N - 1])), time.time() - t0), flush=True)
        pickle.dump({'z0': {k: (np.array(x) if not isinstance(x, list) else [np.array(a) for a in x]) for k, x in pz.items()},
                     'v': w[na:], 'N': N, 'n': n, 'lam': lam}, open(out, 'wb'))
    else:
        dl /= 3; print("lam %.4f failed (|F| %.1e), step -> %.4f" % (lt, nr, dl), flush=True)
print("end: lam %.4f" % lam)
