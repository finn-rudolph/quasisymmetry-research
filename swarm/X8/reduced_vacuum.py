"""Exact variable projection of the affine top x_N/B_N fiber.

The projected derivative includes the residual-dependent Hessian term.
With exactly rank-deficient A this is exact; for a numerical SVD cutoff it is
audited against finite differences and is only an approximation if discarded
singular values are nonzero. Final norms are unweighted full P_N norms.
"""
import argparse
import json
import time
import numpy as np
import jax
import jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from scipy.optimize import least_squares
from scipy.optimize._numdiff import approx_derivative
from vacuum_tower import VacuumTower, load, pad, vacuumize, symmetrize, metrics, save
from nae import make_jac

ap = argparse.ArgumentParser()
ap.add_argument('N', type=int)
ap.add_argument('nf', type=int)
ap.add_argument('input')
ap.add_argument('out')
ap.add_argument('--amp', type=float, required=True)
ap.add_argument('--zamp', type=float)
ap.add_argument('--eta', type=float)
ap.add_argument('--nfp', type=int, default=3)
ap.add_argument('--iters', type=int, default=200)
ap.add_argument('--seg', type=int, default=20)
ap.add_argument('--rcond', type=float, default=1e-6)
ap.add_argument('--new-weight', type=float, default=1.)
ap.add_argument('--audit', action='store_true')
ap.add_argument('--jac', choices=['fd', 'hvp'], default='fd')
ap.add_argument('--ridge', type=float, default=1e-3,
                help='Smooth top-fiber Tikhonov weight; reported full F excludes it')
args = ap.parse_args()
fix = {('x', 0, (0, 1, 0)): 0}
if args.zamp is not None:
    fix[('x', 0, (0, 2, 2))] = 0
if args.eta is not None:
    fix[('B', 0)] = 0
pr = VacuumTower(args.N, args.nf, nfp=args.nfp, fix=fix)
p = symmetrize(vacuumize(pad(load(args.input), pr)), pr)
p['x'][0] = p['x'][0].at[0, 1, 0].set(args.amp)
if args.zamp is not None:
    p['x'][0] = p['x'][0].at[0, 2, 2].set(args.zamp)
if args.eta is not None:
    p['B'][0] = p['B'][0].at[0, 0].set(args.eta)
p['B'] = [a.at[:, 1:].set(0.) for a in p['B']]
z = pr.pack(p)
mark = jax.tree_util.tree_map(np.zeros_like, pr.zeros())
mark['x'][-1][:] = 1
mark['B'][-1][:] = 1
hi = np.flatnonzero(np.array(ravel_pytree(mark)[0])[pr._idx])
lo = np.setdiff1d(np.arange(len(z)), hi)
h0 = jnp.zeros(len(hi))
base = jnp.zeros(len(z))
weights = jnp.array([args.new_weight if order == args.N-(eq == 'E1') else 1.
                     for eq, order, *_ in pr.row_labels])


def full(y, h):
    zz = base.at[lo].set(y).at[hi].set(h)
    return weights*pr.residual(pr.unpack(zz))


Amat = jax.jacfwd(full, argnums=1)


def fiber(y):
    rr = full(y, h0)
    A = Amat(y, h0)
    inverse = jnp.linalg.pinv(A, rtol=args.rcond)
    h = -inverse @ rr
    return h, rr + A @ h


amat = jax.jit(lambda y: Amat(y, h0))
fullf = jax.jit(lambda zz: weights*pr.residual(pr.unpack(zz)))
fullJ = make_jac(fullf, len(z), chunk=16)
scalargrad = jax.grad(lambda zz, rr: jnp.dot(fullf(zz), rr), argnums=0)
hvp = jax.jit(lambda zz, rr, vv: jax.jvp(lambda zzz: scalargrad(zzz, rr),
                                       (zz,), (vv,))[1])
cache = {}


def evaluate(y):
    if 'y' in cache and np.array_equal(cache['y'], y):
        return cache
    zz = np.zeros(len(z))
    zz[lo] = y
    b = np.array(fullf(zz))
    A = np.array(amat(y))
    U, ss, Vt = np.linalg.svd(A, full_matrices=False)
    keep = ss > args.rcond*ss[0]
    if args.ridge:
        inverse = (Vt.T*(ss/(ss*ss+args.ridge**2))) @ U.T
    else:
        inverse = (Vt[keep].T/ss[keep]) @ U[:, keep].T
    h = -inverse @ b
    zz[hi] = h
    raw = np.array(fullf(zz))
    rr = np.r_[raw, args.ridge*h] if args.ridge else raw
    cache.clear()
    cache.update(y=np.array(y).copy(), z=zz, A=A, U=U[:, keep],
                 inverse=inverse, h=h, r=rr)
    return cache


def fj(y):
    return evaluate(y)['r']


def hf(y):
    return evaluate(y)['h']


def Jf(y):
    if args.jac == 'fd':
        # Explicit relative steps become vanishingly small for nearly-zero
        # Fourier coefficients. Use a uniform physical coefficient step.
        return approx_derivative(fj, y, method='3-point', abs_step=1e-6)
    if args.ridge:
        raise ValueError('Use finite-difference Jacobian with the ridge objective')
    e = evaluate(y)
    J = fullJ(e['z'])[:, lo]
    J -= e['U'] @ (e['U'].T @ J)
    correction = np.empty((len(hi), len(lo)))
    for k, pos in enumerate(lo):
        vv = np.zeros(len(z))
        vv[pos] = 1.
        correction[:, k] = np.array(hvp(e['z'], e['r'], vv))[hi]
    return J - e['inverse'].T @ correction
y = z[lo]
t0 = time.monotonic()
f0 = np.array(fj(y))
if args.audit:
    J0 = Jf(y)
    rng = np.random.default_rng(735)
    d = rng.standard_normal(len(y))
    d /= np.linalg.norm(d)
    for eps in (1e-4, 1e-5, 1e-6):
        fd = (np.array(fj(y+eps*d))-np.array(fj(y-eps*d)))/(2*eps)
        print('AUDIT', eps, np.linalg.norm(fd-J0@d)/np.linalg.norm(J0@d), flush=True)
total = 0
while True:
    h = np.array(hf(y))
    zz = np.zeros(len(z))
    zz[lo], zz[hi] = y, h
    q = pr.unpack(jnp.array(zz))
    A = evaluate(y)['A']
    sv = np.linalg.svd(A, compute_uv=False)
    rank = int(np.sum(sv > args.rcond*sv[0]))
    rr = np.array(fj(y))
    info = dict(args=vars(args), nvar=len(y), nhi=len(h), rank=rank,
                kept_sv=float(sv[rank-1]),
                dropped_sv=float(sv[rank]) if rank<len(sv) else 0.,
                nfev=total, elapsed=time.monotonic()-t0,
                weighted=float(np.linalg.norm(rr)), **metrics(pr, q))
    save(args.out, q, info)
    print('CHECKPOINT', json.dumps(info), flush=True)
    if total >= args.iters or info['F'] < 1e-13:
        break
    sol = least_squares(lambda yy: np.array(fj(yy)), y, jac=Jf,
                        method='trf', x_scale='jac', max_nfev=min(args.seg, args.iters-total),
                        xtol=1e-15, ftol=1e-15, gtol=1e-14)
    y = sol.x
    total += sol.nfev
    if sol.status:
        args.iters = total
print('DONE', args.out, flush=True)
