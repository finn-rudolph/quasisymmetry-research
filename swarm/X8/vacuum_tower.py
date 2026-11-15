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
from scipy.interpolate import CubicSpline
from jax.flatten_util import ravel_pytree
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
    N = len(p['x'])-1
    if N>=3 and N%2:
        p['iota'] = p['iota'].at[-1].set(0.)
    return p


def sigma_seed(prob, p):
    """Independent first-order Frenet sigma equation; SS sigma is odd."""
    if not prob.nf:
        p['iota'] = p['iota'].at[0].set(0.)
        return p
    g = prob.axis_geometry(p)
    kap, tau = g['kappa'], g['tau']
    eta, G = float(p['B'][0][0, 0]), float(p['G'][0])
    F, dF = np.array(prob.F), np.array(prob.dF)
    sins, dsins = F[:, 2::2], dF[:, 2::2]
    def eq(q):
        sig = sins @ q[1:]
        return dsins @ q[1:] + q[0]*(1+sig*sig+eta**4/kap**4) + 2*G*eta*eta*tau/kap**2
    q0 = np.zeros(prob.nf+1)
    q0[0] = float(p['iota'][0])
    fit = least_squares(eq, q0, xtol=1e-14, gtol=1e-14, ftol=1e-14,
                        max_nfev=200)
    sig = sins @ fit.x[1:]
    tangent = g['t']
    d2 = F @ g['c2']
    normal = d2 - np.sum(d2*tangent, axis=1)[:, None]*tangent
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    binormal = np.cross(tangent, normal)
    coscoef = normal*(eta/kap)[:, None] + binormal*(sig*kap/eta)[:, None]
    sincoef = binormal*(kap/eta)[:, None]
    p['x'][1] = jnp.array(np.stack([np.linalg.lstsq(F, coscoef, rcond=None)[0],
                                   np.linalg.lstsq(F, sincoef, rcond=None)[0]]))
    p['iota'] = p['iota'].at[0].set(fit.x[0])
    print('SIGMA', json.dumps(dict(iota=fit.x[0], rms=float(np.linalg.norm(fit.fun)/np.sqrt(len(fit.fun))))), flush=True)
    return p


def accurate_axis(prob, p, amp=.045, rc=None, zs=None):
    """Constant-speed QA axis using periodic cubic interpolation of arclength."""
    M = 8192
    phi = 2*np.pi*np.arange(M)/M
    n = prob.nfp
    rc = rc if rc is not None else [1., amp]
    zs = zs if zs is not None else [0., -amp]
    R = sum(c*np.cos(j*n*phi) for j, c in enumerate(rc))
    Rp = sum(-j*n*c*np.sin(j*n*phi) for j, c in enumerate(rc))
    Zp = sum(j*n*c*np.cos(j*n*phi) for j, c in enumerate(zs))
    speed = np.sqrt(R*R+Rp*Rp+Zp*Zp)
    modes = np.fft.fftfreq(M, 1/M)
    osc = np.zeros(M, complex)
    osc[1:] = np.fft.fft(speed)[1:]/(1j*modes[1:])
    val = np.fft.ifft(osc).real
    cs = CubicSpline(np.r_[phi, 2*np.pi], np.r_[val, val[0]], bc_type='periodic')
    G = speed.mean()
    tor = prob.ph.copy()
    for _ in range(8):
        tor -= (G*tor+cs(tor)-val[0]-G*prob.ph)/(G+cs(tor, 1))
    R = sum(c*np.cos(j*n*tor) for j, c in enumerate(rc))
    Z = sum(c*np.sin(j*n*tor) for j, c in enumerate(zs))
    xyz = np.stack([R*np.cos(tor-prob.ph), R*np.sin(tor-prob.ph), Z], axis=1)
    coef = np.linalg.lstsq(np.array(prob.F), xyz, rcond=None)[0]
    p['x'][0] = jnp.array(coef[None])
    p['G'] = p['G'].at[0].set(G)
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

    def mask(self):
        mask = super().mask()
        if self.N>=3 and self.N%2:
            mask['iota'][-1] = 0
        return mask

    def residual(self, p):
        parts = self.residual_parts(p)
        result = []
        for eq, order, deg, t, f, idx in self.projections:
            a = parts[eq][order - (eq in ('E2', 'E4'))]
            c = jnp.einsum('tm,tp,pk->mk', t, a, f)
            result.append(c.ravel()[idx] / (self.nth * self.nphi))
        return jnp.concatenate(result)


class TerminalTower(VacuumTower):
    """QS through order N-1 with free terminal B_N, x_N eliminated.

See terminal_reduction.md: retain P_(N-1), then add
C_N = E2_N - (1/N) d_theta E1_(N-1), evaluated at x_N=0.
Terminal reconstruction is smooth in phi, not restricted to nf harmonics.
"""
    def __init__(self, N, nf, **kwargs):
        super().__init__(N, nf, **kwargs)
        assert N >= 2
        oldpro, oldlabels = self.projections, self.row_labels
        self.projections, self.row_labels = [], []
        off = 0
        for pro in oldpro:
            eq, order, deg, t, f, idx = pro
            labels = oldlabels[off:off+len(idx)]
            off += len(idx)
            if order == N-(eq == 'E1'):
                if eq == 'E2':
                    self.projections.append(('C', order, deg, t, f, idx))
                    self.row_labels.extend([('C', *lab[1:]) for lab in labels])
                continue
            self.projections.append(pro)
            self.row_labels.extend(labels)
        freq = np.fft.fftfreq(self.nth, 1/self.nth)
        D = np.fft.ifft(1j*freq[:, None]*np.fft.fft(np.eye(self.nth), axis=0), axis=0).real
        self.Dtheta = jnp.array(D)

    def mask(self):
        mask = super().mask()
        mask['x'][-1][:] = 0
        mask['B'][-1][:] = 0
        return mask

    def residual(self, p):
        p = dict(p)
        p['x'] = p['x'][:-1] + [jnp.zeros_like(p['x'][-1])]
        p['B'] = p['B'][:-1] + [jnp.zeros_like(p['B'][-1])]
        parts = self.residual_parts(p)
        compat = parts['E2'][-1] - self.Dtheta @ parts['E1'][-1]/self.N
        result = []
        for eq, order, deg, t, f, idx in self.projections:
            a = compat if eq == 'C' else parts[eq][order-(eq in ('E2', 'E4'))]
            c = jnp.einsum('tm,tp,pk->mk', t, a, f)
            result.append(c.ravel()[idx]/(self.nth*self.nphi))
        return jnp.concatenate(result)


def metrics(prob, p):
    r = np.array(prob.residual(p))
    g = prob.axis_geometry(p)
    F = np.array(prob.F)
    section = np.einsum('pk,mkc->mpc', F, np.array(p['x'][1]))
    tangent = F @ g['c1']
    area = np.sum(tangent*np.cross(section[0], section[1]), axis=1)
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
                speed_var=g['speed_var'], nonax=prob.nonax(p),
                section_jac_min=float(np.min(area)),
                iota_all=[float(x) for x in p['iota']])


def load(fn):
    with open(fn, 'rb') as f:
        raw = pickle.load(f)
    p = raw.get('p', raw)
    p = jax.tree_util.tree_map(jnp.array, p)
    N = len(p['x'])-1
    if N>=3 and N%2:
        # This coefficient is not determined by an odd vacuum tower.
        # Never seed the next order with its spurious least-squares value.
        p['iota'] = p['iota'].at[-1].set(0.)
    return p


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
    ap.add_argument('--zamp', type=float)
    ap.add_argument('--eta', type=float)
    ap.add_argument('--iters', type=int, default=200)
    ap.add_argument('--seg', type=int, default=25)
    ap.add_argument('--chunk', type=int, default=24)
    ap.add_argument('--scale', type=float, default=1.)
    ap.add_argument('--gtol', type=float, default=1e-14)
    ap.add_argument('--solver', choices=['trf', 'gn'], default='trf')
    ap.add_argument('--rcond', type=float, default=1e-11)
    ap.add_argument('--sigma-seed', action='store_true')
    ap.add_argument('--fiber-start', action='store_true')
    ap.add_argument('--new-weight', type=float, default=1.)
    ap.add_argument('--accurate-axis', action='store_true')
    ap.add_argument('--seed-amp', type=float, default=.045)
    ap.add_argument('--max-step', type=float, default=2.)
    ap.add_argument('--case', choices=['simple', 'qa2019'], default='simple')
    ap.add_argument('--b2c', type=float)
    ap.add_argument('--terminal', action='store_true')
    ap.add_argument('--checkpoint-every',type=int,default=0)
    args = ap.parse_args()
    if args.case == 'qa2019':
        args.nfp = 2
        rc, zs = [1., .173, .0168, .00101], [0., .159, .0165, .000985]
    else:
        rc = [1., 0 if args.circle else args.seed_amp]
        zs = [0., 0 if args.circle else -args.seed_amp]
    fix = {}
    if args.amp is not None:
        fix[('x', 0, (0, 1, 0))] = 0
    if args.zamp is not None:
        fix[('x', 0, (0, 2, 2))] = 0
    if args.eta is not None or args.first_order:
        fix[('B', 0)] = 0
    if args.b2c is not None:
        fix[('B', 1, (1, 0))] = 0
    prob = (TerminalTower if args.terminal else VacuumTower)(args.N, args.nf, nfp=args.nfp, fix=fix,
                       fix_axis=args.fixed_axis, qs=not args.first_order)
    if args.input:
        p = pad(load(args.input), prob)
        if args.scale != 1:
            p['x'] = [a.at[:, 1:].multiply(args.scale) for a in p['x']]
    else:
        p = initial_guess(prob, rc, zs,
                          etabar=args.eta if args.eta is not None else -.9,
                          iota=0.3)
    p = symmetrize(vacuumize(p), prob)
    if args.accurate_axis:
        p = accurate_axis(prob, p, rc=rc, zs=zs)
    if args.eta is not None:
        p['B'][0] = p['B'][0].at[0, 0].set(args.eta)
    if args.b2c is not None:
        p['B'][1] = p['B'][1].at[1, 0].set(args.b2c)
    if args.amp is not None:
        p['x'][0] = p['x'][0].at[0, 1, 0].set(args.amp)
    if args.zamp is not None:
        p['x'][0] = p['x'][0].at[0, 2, 2].set(args.zamp)
    if args.sigma_seed:
        p = symmetrize(sigma_seed(prob, p), prob)
    if not args.first_order:
        p['B'] = [a.at[:, 1:].set(0.) for a in p['B']]
    if args.terminal:
        p['x'][-1] = p['x'][-1]*0
        p['B'][-1] = p['B'][-1]*0
    z = prob.pack(p)
    weights = jnp.array([args.new_weight if order == args.N-(eq == 'E1') else 1.
                         for eq, order, *_ in prob.row_labels])
    fun = jax.jit(lambda zz: weights*prob.residual(prob.unpack(zz)))
    jac = make_jac(fun, len(z), chunk=args.chunk)
    t0 = time.monotonic()
    if args.fiber_start:
        mark = jax.tree_util.tree_map(np.zeros_like, prob.zeros())
        mark['x'][-1][:] = 1
        mark['B'][-1][:] = 1
        hi = np.flatnonzero(np.array(ravel_pytree(mark)[0])[prob._idx])
        rr = np.array(fun(z))
        A = jac(z)[:, hi]
        # Finite-Fourier tails can lift an exact top-order gauge to tiny,
        # nonzero singular values. Do not seed enormous gauge coefficients.
        dz = np.linalg.lstsq(A, -rr, rcond=max(args.rcond, 1e-6))[0]
        z[hi] += dz
        p = prob.unpack(jnp.array(z))
        print('FIBER', json.dumps(dict(before=float(np.linalg.norm(rr)),
                                       after=float(np.linalg.norm(fun(z))),
                                       step=float(np.linalg.norm(dz)))), flush=True)
    info = dict(args=vars(args), nvar=len(z), nres=len(fun(z)),
                **metrics(prob, p))
    print('START', json.dumps(info), flush=True)
    total = 0
    save(args.out, p, info)
    while total < args.iters:
        count = min(args.seg, args.iters-total)
        if args.solver == 'trf':
            cbcount=[0]
            def callback(intermediate_result):
                cbcount[0]+=1
                if not args.checkpoint_every or cbcount[0]%args.checkpoint_every:
                    return
                qq=prob.unpack(jnp.array(intermediate_result.x))
                mi=dict(args=vars(args),nfev=total+intermediate_result.nfev,
                        elapsed=time.monotonic()-t0,status=0,partial=True,
                        **metrics(prob,qq))
                save(args.out,qq,mi)
                print('CHECKPOINT',json.dumps(mi),flush=True)
            sol = least_squares(lambda zz: np.array(fun(zz)), z, jac=jac,
                                method='trf', x_scale='jac', max_nfev=count,
                                xtol=1e-15, ftol=1e-15, gtol=args.gtol,
                                callback=callback if args.checkpoint_every else None)
            z = sol.x
            total += sol.nfev
            njev, optimality, status = sol.njev, sol.optimality, sol.status
        else:
            status = 0
            for it in range(count):
                rr = np.array(fun(z))
                jj = jac(z)
                U, ss, Vt = np.linalg.svd(jj, full_matrices=False)
                keep = ss > args.rcond*ss[0]
                gg = U.T @ rr
                best = (np.linalg.norm(rr), z, None)
                for mu in (0., 1e-28, 1e-24, 1e-22, 1e-20, 1e-18,
                           1e-16, 1e-14, 1e-12, 1e-10, 1e-8,
                           1e-6, 1e-4, 1e-2, 1.):
                    coef = np.zeros_like(ss)
                    coef[keep] = ss[keep]*gg[keep]/(ss[keep]**2 + mu*ss[0]**2)
                    dz = -Vt.T @ coef
                    if np.linalg.norm(dz) > args.max_step:
                        dz *= args.max_step/np.linalg.norm(dz)
                    trial = z + dz
                    value = np.linalg.norm(fun(trial))
                    if np.isfinite(value) and value < best[0]:
                        best = (value, trial, mu)
                total += 1
                if best[2] is None:
                    status = 2
                    break
                z = best[1]
                if best[0] < 1e-13:
                    status = 1
                    break
            njev = it+1
            optimality = float(np.max(np.abs(jj.T @ rr)))
        p = prob.unpack(jnp.array(z))
        info = dict(args=vars(args), nfev=total, njev=njev,
                    elapsed=time.monotonic()-t0, optimality=optimality,
                    status=status, **metrics(prob, p))
        if args.solver == 'gn':
            info.update(rank=int(keep.sum()), smallest_kept=float(ss[keep][-1]),
                        damping=best[2])
        save(args.out, p, info)
        print('CHECKPOINT', json.dumps(info), flush=True)
        if status or info['F'] < 1e-13:
            break
    print('DONE', args.out, flush=True)


if __name__ == '__main__':
    main()
