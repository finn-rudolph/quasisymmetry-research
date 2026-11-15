"""Vacuum P2 tower, stellarator symmetry, exact Fourier residual compression.

Run only with swarm/sw run X8. All checkpoints/output belong to swarm/X8.
P_N tests quasisymmetry through order N-1, not N.
"""
import argparse
import json
import os
import pickle
import sys
import time

sys.path.insert(0, 'swarm/P2')
sys.path.insert(0, 'swarm/M10')
import numpy as np
import jax
import jax.numpy as jnp
from scipy.optimize import least_squares
from nae import NAE, initial_guess, pad, make_jac
from m10tools import SymNAE, symmetrize, tree_np, thpar


def vacuum_fix(N):
    return {'I': 0, 'pp': 0, 'G': 0,
            **{('beta', n): 0 for n in range(N)}}


def vacuumize(p):
    p = dict(p)
    p['I'] = p['I'] * 0
    p['pp'] = p['pp'] * 0
    p['beta'] = [a * 0 for a in p['beta']]
    p['G'] = p['G'].at[1:].set(0.)
    return p


class VacuumTower(SymNAE):
    def __init__(self, N, nf, nfp=3, fix=None, fix_axis=False, qs=True,
                 oversample=1):
        ff = vacuum_fix(N)
        ff.update(fix or {})
        super().__init__(N, nf, nfp=nfp, qs=qs, fix=ff,
                         fix_axis=fix_axis,
                         nphi=oversample * (6 * nf + 3))
        self.projections = []
        self.row_labels = []
        # On SS data E1 is odd under (theta,phi)->(-theta,-phi);
        # E2,E3,E4 are even. Unit-L2 trigonometric bases preserve the norm.
        for eq, orders in [('E1', range(N)), ('E2', range(1, N+1)),
                           ('E3', range(N+1)), ('E4', range(1, N+1))]:
            for order in orders:
                deg = order + (eq in ('E1', 'E4'))
                maxphi = (3 if eq == 'E4' else 2) * nf
                if not qs:
                    maxphi = max(maxphi, order * nf)
                parity = -1 if eq == 'E1' else 1
                t = np.array(self.T[deg])
                if deg % 2 == 0:
                    t[:, 1:] *= np.sqrt(2)
                else:
                    t *= np.sqrt(2)
                fc = [np.ones(self.nphi)]
                pp = [1]
                for k in range(1, maxphi + 1):
                    fc.extend([np.sqrt(2)*np.cos(k*nfp*self.ph),
                               np.sqrt(2)*np.sin(k*nfp*self.ph)])
                    pp.extend([1, -1])
                pf = np.array(fc).T
                idx = np.flatnonzero((thpar(deg)[:, None]
                                     * np.array(pp)[None, :]).ravel() == parity)
                self.projections.append((eq, order, deg, jnp.array(t),
                                         jnp.array(pf), jnp.array(idx)))
                for flat in idx:
                    ti, fi = divmod(int(flat), len(pp))
                    self.row_labels.append((eq, order, ti, (fi+1)//2, fi % 2))

    def residual(self, p):
        parts = self.residual_parts(p)
        result = []
        for eq, order, deg, t, f, idx in self.projections:
            a = parts[eq][order - (eq in ('E2', 'E4'))]
            c = jnp.einsum('tm,tp,pk->mk', t, a, f)
            result.append(c.ravel()[idx] / (self.nth * self.nphi))
        return jnp.concatenate(result)


def metrics(prob, p):
    r = np.array(prob.residual(p))
    g = prob.axis_geometry(p)
    byeq, byorder, bymode = {}, {}, {}
    for v, (eq, order, ti, mode, part) in zip(r, prob.row_labels):
        byeq[eq] = byeq.get(eq, 0.) + v*v
        byorder[str(order)] = byorder.get(str(order), 0.) + v*v
        bymode[str(mode)] = bymode.get(str(mode), 0.) + v*v
    root = lambda d: {k: float(np.sqrt(v)) for k, v in d.items()}
    return dict(F=float(np.linalg.norm(r)), E=root(byeq), order=root(byorder),
                toroidal=root(bymode), iota=float(p['iota'][0]),
                eta=float(p['B'][0][0, 0]), G0=float(p['G'][0]),
                axis_cos=float(p['x'][0][0, 1, 0]) if prob.nf else 0.,
                axis_zsin=float(p['x'][0][0, 2, 2]) if prob.nf else 0.,
                xnorm=[float(np.linalg.norm(a)) for a in p['x']],
                maxcoef=max(float(np.max(np.abs(a))) for a in p['x']),
                kappa_min=float(np.min(g['kappa'])),
                kappa_var=g['kappa_var'], tau_max=g['tau_max'],
                speed_var=g['speed_var'], nonax=prob.nonax(p))


def load(fn):
    with open(fn, 'rb') as f:
        raw = pickle.load(f)
    p = raw.get('p', raw)
    return jax.tree_util.tree_map(jnp.array, p)


def save(fn, p, metadata):
    assert fn.startswith('swarm/X8/')
    with open(fn + '.tmp', 'wb') as f:
        pickle.dump(dict(p=tree_np(p), meta=metadata), f)
    os.replace(fn + '.tmp', fn)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('N', type=int)
    ap.add_argument('nf', type=int)
    ap.add_argument('out')
    ap.add_argument('--input')
    ap.add_argument('--nfp', type=int, default=3)
    ap.add_argument('--circle', action='store_true')
    ap.add_argument('--fixed-axis', action='store_true')
    ap.add_argument('--first-order', action='store_true', help='allow higher B toroidal modes')
    ap.add_argument('--amp', type=float)
    ap.add_argument('--eta', type=float)
    ap.add_argument('--iters', type=int, default=200)
    ap.add_argument('--seg', type=int, default=25)
    ap.add_argument('--chunk', type=int, default=24)
    ap.add_argument('--scale', type=float, default=1.)
    ap.add_argument('--gtol', type=float, default=1e-14)
    args = ap.parse_args()
    fix = {}
    if args.amp is not None:
        fix[('x', 0, (0, 1, 0))] = 0
    if args.eta is not None or args.first_order:
        fix[('B', 0)] = 0
    prob = VacuumTower(args.N, args.nf, nfp=args.nfp, fix=fix,
                       fix_axis=args.fixed_axis, qs=not args.first_order)
    if args.input:
        p = pad(load(args.input), prob)
        if args.scale != 1:
            p['x'] = [a.at[:, 1:].multiply(args.scale) for a in p['x']]
    else:
        p = initial_guess(prob, [1, 0 if args.circle else .045],
                          [0, 0 if args.circle else -.045],
                          etabar=args.eta if args.eta is not None else -.9,
                          iota=0.3)
    p = symmetrize(vacuumize(p), prob)
    if args.eta is not None:
        p['B'][0] = p['B'][0].at[0, 0].set(args.eta)
    if args.amp is not None:
        p['x'][0] = p['x'][0].at[0, 1, 0].set(args.amp)
    if not args.first_order:
        p['B'] = [a.at[:, 1:].set(0.) for a in p['B']]
    z = prob.pack(p)
    fun = jax.jit(lambda zz: prob.residual(prob.unpack(zz)))
    jac = make_jac(fun, len(z), chunk=args.chunk)
    t0 = time.monotonic()
    info = dict(args=vars(args), nvar=len(z), nres=len(fun(z)),
                **metrics(prob, p))
    print('START', json.dumps(info), flush=True)
    total = 0
    save(args.out, p, info)
    while total < args.iters:
        count = min(args.seg, args.iters-total)
        sol = least_squares(lambda zz: np.array(fun(zz)), z, jac=jac,
                            method='trf', x_scale='jac', max_nfev=count,
                            xtol=1e-15, ftol=1e-15, gtol=args.gtol)
        z = sol.x
        total += sol.nfev
        p = prob.unpack(jnp.array(z))
        info = dict(args=vars(args), nfev=total, njev=sol.njev,
                    elapsed=time.monotonic()-t0, optimality=sol.optimality,
                    status=sol.status, **metrics(prob, p))
        save(args.out, p, info)
        print('CHECKPOINT', json.dumps(info), flush=True)
        if sol.status or info['F'] < 1e-13:
            break
    print('DONE', args.out, flush=True)


if __name__ == '__main__':
    main()
