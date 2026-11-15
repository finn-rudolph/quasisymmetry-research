"""Jets of the flow form (Lemma 2 of theorem.md):
     Y_chi = (Y_t x Y_psi - Y_t)/F(psi,t),     K := |Y_t x Y_psi|^2 - F(psi,t) = 0  for all chi.
   Unknowns at weight w (= M16 stage w+1): Taylor coefficients of Y_0(psi,t) (degree <= w+1, Y_0(0,0) = 0) and of
   F(psi,t) (degree <= w).  Equations: Taylor coefficients of K in (psi,t,chi) of total degree <= w.
   Polynomials in (psi,t) truncated at total degree D = w+1: 1D arrays over the monomials psi^i t^j, i+j <= D."""
import numpy as np
import jax, jax.numpy as jnp
jax.config.update('jax_enable_x64', True)

def make(w, jit=True):
    D = w + 1
    mons = [(i, j) for d in range(D + 1) for i in range(d, -1, -1) for j in [d - i]]
    pos = {m: a for a, m in enumerate(mons)}
    M = len(mons)
    # multiplication table
    i1, i2, io = [], [], []
    for a, (i, j) in enumerate(mons):
        for b, (k, l) in enumerate(mons):
            if i + j + k + l <= D:
                i1.append(a); i2.append(b); io.append(pos[(i + k, j + l)])
    i1, i2, io = np.array(i1), np.array(i2), np.array(io)
    def mul(a, b):
        return jnp.zeros(M).at[io].add(a[i1]*b[i2])
    # derivatives
    dps_src = np.array([pos[(i + 1, j)] if i + j + 1 <= D else 0 for (i, j) in mons])
    dps_fac = np.array([(i + 1.0) if i + j + 1 <= D else 0.0 for (i, j) in mons])
    dt_src = np.array([pos[(i, j + 1)] if i + j + 1 <= D else 0 for (i, j) in mons])
    dt_fac = np.array([(j + 1.0) if i + j + 1 <= D else 0.0 for (i, j) in mons])
    dpsi = lambda a: a[dps_src]*dps_fac
    dt = lambda a: a[dt_src]*dt_fac
    def cross(a, b):
        return [mul(a[1], b[2]) - mul(a[2], b[1]), mul(a[2], b[0]) - mul(a[0], b[2]), mul(a[0], b[1]) - mul(a[1], b[0])]
    yidx = np.array([a for a, (i, j) in enumerate(mons) if 1 <= i + j])          # Y_0(0) = 0
    fidx = np.array([a for a, (i, j) in enumerate(mons) if i + j <= w])
    kk = [(k, a) for k in range(w + 1) for a, (i, j) in enumerate(mons) if i + j <= w - k]
    kK = np.array([k for k, a in kk]); kA = np.array([a for k, a in kk])
    ny = len(yidx)
    e0 = np.zeros(M); e0[0] = 1.0
    def unpack(x):
        Y0 = [jnp.zeros(M).at[yidx].set(x[c*ny:(c + 1)*ny]) for c in range(3)]
        F = jnp.zeros(M).at[fidx].set(x[3*ny:])
        return Y0, F
    def pack(Y0, F):
        return np.concatenate([np.asarray(Y0[c])[yidx] for c in range(3)] + [np.asarray(F)[fidx]])
    def series(x):
        Y0, F = unpack(x)
        F0 = F[0]
        tF = F/F0 - e0
        inv = jnp.asarray(e0)
        for _ in range(D):
            inv = e0 - mul(tF, inv)
        invF = inv/F0
        Ys = [Y0]; nus = []
        for k in range(w + 1):
            nu = [jnp.zeros(M)]*3
            for i in range(k + 1):
                c = cross([dt(q) for q in Ys[i]], [dpsi(q) for q in Ys[k - i]])
                nu = [nu[m] + c[m] for m in range(3)]
            nus.append(nu)
            Ys.append([mul(nu[m] - dt(Ys[k][m]), invF)/(k + 1) for m in range(3)])
        return Y0, F, Ys, nus
    def resid(x):
        Y0, F, Ys, nus = series(x)
        Ks = []
        for k in range(w + 1):
            Kk = jnp.zeros(M)
            for i in range(k + 1):
                for m in range(3):
                    Kk = Kk + mul(nus[i][m], nus[k - i][m])
            if k == 0:
                Kk = Kk - F
            Ks.append(Kk)
        Ks = jnp.stack(Ks)
        return Ks[kK, kA]
    nx_ = 3*ny + len(fidx)
    resid_j = jax.jit(resid) if jit else resid
    jvp_chunk = jax.jit(jax.vmap(lambda x, v: jax.jvp(resid, (x,), (v,))[1], in_axes=(None, 0)))
    def jac_j(x, chunk=24):
        x = jnp.asarray(x); cols = []
        eye = np.eye(nx_)
        for a in range(0, nx_, chunk):
            V = eye[a:a + chunk]
            if V.shape[0] < chunk:                       # pad to keep one compiled shape
                V = np.vstack([V, np.zeros((chunk - V.shape[0], nx_))])
            cols.append(np.asarray(jvp_chunk(x, jnp.asarray(V)))[:min(chunk, nx_ - a)])
        return np.vstack(cols).T
    return dict(w=w, D=D, M=M, mons=mons, pos=pos, unpack=unpack, pack=pack, series=series, resid=resid_j, jac=jac_j,
                nx=3*ny + len(fidx), neq=len(kk), mul=mul, dpsi=dpsi, dt=dt, yidx=yidx, fidx=fidx, kk=kk, ny=ny)

def seed_translation(w):
    """exact translation seed chi = z + (x^2-y^2)/2 at psi0 = 1, exp(t0) = 2 (G != 0 there):
       Y_0 = (2 sqrt(1+psi) e^t, sqrt(1+psi) e^-t / 2, -(1+psi)(15/8 cosh 2t + 17/8 sinh 2t)),
       F = 1 + 2(1+psi)(17/8 cosh 2t + 15/8 sinh 2t).  Returns arrays over make(w)['mons']."""
    import sympy as sp
    ps, t = sp.symbols('ps t')
    D = w + 1
    mons = [(i, j) for d in range(D + 1) for i in range(d, -1, -1) for j in [d - i]]
    def tay(e, deg):
        e = sp.series(sp.series(e, ps, 0, deg + 1).removeO(), t, 0, deg + 1).removeO()
        P = sp.Poly(sp.expand(e), ps, t)
        dct = {m: float(c) for m, c in P.terms()}
        return np.array([dct.get(m, 0.0) if sum(m) <= deg else 0.0 for m in mons])
    Y0 = [tay(2*sp.sqrt(1 + ps)*sp.exp(t), D), tay(sp.sqrt(1 + ps)*sp.exp(-t)/2, D),
          tay(-(1 + ps)*(sp.Rational(15, 8)*sp.cosh(2*t) + sp.Rational(17, 8)*sp.sinh(2*t)), D)]
    for a in Y0:
        a[0] = 0.0
    F = tay(1 + 2*(1 + ps)*(sp.Rational(17, 8)*sp.cosh(2*t) + sp.Rational(15, 8)*sp.sinh(2*t)), w)
    return Y0, F

if __name__ == '__main__':
    import time
    for w in range(2, 10):
        t0 = time.time()
        S = make(w)
        Y0, F = seed_translation(w)
        x = S['pack'](Y0, F)
        r = np.asarray(S['resid'](jnp.asarray(x)))
        J = np.asarray(S['jac'](jnp.asarray(x)))
        sv = np.linalg.svd(J, compute_uv=False)
        rank = int((sv > 1e-9*sv[0]).sum())
        L = w + 1
        print('stage %d (w=%d): unknowns %d, equations %d, |resid| %.2e, rank %d, kernel %d (symmetric seed: expect 4L+14 = %d), gap %.1e | %.1e, %.1fs'
              % (L, w, S['nx'], S['neq'], np.abs(r).max(), rank, S['nx'] - rank, 4*L + 14, sv[rank - 1]/sv[0],
                 (sv[rank]/sv[0] if rank < len(sv) else 0.0), time.time() - t0), flush=True)
