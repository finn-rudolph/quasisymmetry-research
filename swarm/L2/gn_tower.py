"""L2: Gauss-Newton (truncated SVD + backtracking) for the tower, from a saved lower-stage solution.
usage: gn_tower.py start.npy Nstart N nf iters out.npy [p2]   env: L2_SYM=1 (planar subclass), L2_RCOND
Prints per iteration: residual, phi_{N+1} part, step norm, high-mode fraction of the top-order coefficients.
"""
import sys, os, time
import numpy as np
import jax, jax.numpy as jnp
from tower import Tower, regroup, report, sym_mask

fn, Ns, N, nf, iters, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
p2 = float(sys.argv[7]) if len(sys.argv) > 7 else -0.5
SYM = os.environ.get('L2_SYM', '0') == '1'
rcond = float(os.environ.get('L2_RCOND', '1e-12'))

xs = np.load(fn)
nfs = int(os.environ.get('L2_NFS', nf))
twp = Tower(Ns, nfs, p2=p2)
Cp, _ = twp.unpack(jnp.array(xs))
lam_prev = np.asarray(xs[twp.offs[-1]:])
MEQ = float(os.environ.get('L2_MEQ', '1'))
tw = Tower(N, nf, p2=p2, meq=int(round(MEQ * nf)))
C = regroup(tw, [np.asarray(c) for c in Cp])
lams = np.concatenate([lam_prev, np.zeros(tw.nlam - len(lam_prev))])
x = tw.pack(C, lams)
mask = sym_mask(tw) if SYM else np.ones(tw.nx, bool)
idx = np.where(mask)[0]
F = jax.jit(tw.residual)
Jf = jax.jit(jax.jacfwd(tw.residual))


def hi_frac(x):
    Cn, _ = tw.unpack(jnp.array(x))
    c = np.asarray(Cn[N])
    tot = np.sum(c**2) + 1e-300
    hi = np.sum(c[:, :, 2 * (nf - 1) - 1:]**2)
    return hi / tot, float(np.sqrt(tot))


r = np.asarray(F(jnp.array(x)))
print(f'start N={N} nf={nf} sym={SYM} nx={idx.size} nres={r.size}: |r| = {np.linalg.norm(r):.3e}', flush=True)
t0 = time.time()
for it in range(iters):
    J = np.asarray(Jf(jnp.array(x)))[:, idx]
    U, s, Vt = np.linalg.svd(J, full_matrices=False)
    keep = s > rcond * s[0]
    step = -(Vt[keep].T @ ((U[:, keep].T @ r) / s[keep]))
    n0 = np.linalg.norm(r); a = 1.0
    while a > 1e-6:
        xn = x.copy(); xn[idx] += a * step
        rn = np.asarray(F(jnp.array(xn)))
        if np.linalg.norm(rn) < n0:
            break
        a /= 2
    if a <= 1e-6:
        print('   line search failed', flush=True); break
    x, r = xn, rn
    nrm, g = report(tw, jnp.array(x))
    hf, sz = hi_frac(x)
    cok = np.linalg.norm(U[:, ~keep].T @ r) if (~keep).any() else 0.0
    print(f'   it {it}: |r| = {nrm:.3e}, phi{N+1} = {g.get(f"phi{N+1}", 0):.2e}, step {np.linalg.norm(step)*a:.2e} (a={a:.3g}), '
          f'rank {keep.sum()}/{idx.size}, smin {s[-1]:.1e}, |X_N| {sz:.2e}, hi {hf:.1e}, {time.time()-t0:.0f}s', flush=True)
    np.save(out, x)
    if nrm < 1e-13:
        break
# final residual spectrum of the extra condition by th-mode
if tw.extra_phi:
    S = tw.series(jnp.array(x)); n = N + 1
    from tower import zharm
    ph = np.asarray(tw.phi(S, n))
    ph = ph - ph.mean(axis=0, keepdims=True)
    spec = np.abs(np.fft.rfft(ph, axis=0)).max(axis=1)[:nf + 4] / ph.shape[0]
    print('phi residual |mode j| (th), j=0..nf+3:', np.array2string(spec, precision=1))
