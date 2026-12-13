"""Counterchecks for the scope of the M178 claims, through swarm/sw run M178."""
from math import hypot, pi
import warnings

import mpmath as mp
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import i0e

from closure import closure, closure_jacobian, closure_mp, screw_residuals
from test_closure import fourier_curve


def probes():
    # Analytic periodic planar k. Exact angular excess follows by integrating k.
    for center, rate in [(0., 1e7), (1.234567, 1e10)]:
        k = lambda t: 1+np.exp(-rate*np.sin((t-center)/2)**2)
        rep = closure(k, 0, 2*pi)
        print('narrow peak center/rate', center, rate, 'steps', [r[0] for r in rep.levels],
              'angle', rep.theta, 'actual', 2*pi*i0e(rate/2), 'cross',
              rep.err['frame']['cross'], 'budget', rep.err['frame']['budget'], rep.verdict)
    rep = closure(1., 0., 2*pi, N0=32, Nmax=32)
    print('N0=Nmax=32', [r[0] for r in rep.levels], rep.verdict)
    rep = closure(lambda t: 1-np.cos(t), 0., 2*pi)
    print('zero curvature at seam, sampled kmin, warning?', rep.kmin, 'WARNING' in rep.summary())
    # Almost a translation. Axial drift and angle test ignores the large transverse offset.
    speed = lambda t: 1+.5*np.cos(t)
    rep = closure(lambda t: (1+1e-10)/speed(t), 0, 2*pi, speed=speed, input_rel_err=1e-11)
    print('near translation: pos, angle, verdict, repetitions',
          rep.pos, rep.theta, rep.verdict, rep.repetitions_to_close())
    # A small but resolved angle, zero axial drift and order 10^13.
    rep = closure(lambda s: (2*pi/10**13)*(1+.1*np.cos(2*pi*s)), 0, 1.)
    print('small angle: angle, frame budget, verdict, reported pitch and error',
          rep.theta, rep.err['frame']['budget'], rep.verdict, rep.screw['pitch'], rep.pitch_error())
    for eps in (-1e-6, 0, 1e-6):
        print('target half-turn, L-pi', eps,
              screw_residuals(1, 0, pi+eps, 1, 2),
              screw_residuals(.8, .6, pi+eps, 1, 2))
    print('target order 5, 2/5 versus 1/5', screw_residuals(1, 0, 4*pi/5, 1, 5))
    # A full turn with zero first harmonic in speed. Return within one least data period.
    g = lambda t: 1+.2*np.cos(2*t)+.1*np.sin(3*t)
    basis = [1, np.cos, np.sin, lambda t: np.sin(2*t), lambda t: np.cos(2*t)]
    for eps in (0., .0001):
        k = lambda t: (1+eps)/g(t)
        for L in (2*pi, 4*pi):
            J = closure_jacobian(k, 0., L, basis, basis, speed=g)
            print('one-period identity example, perturbation, length', eps, L,
                  closure(k, 0., L, speed=g).verdict, np.linalg.svd(J, compute_uv=False))
    for eps in (0., .0001):
        J = closure_jacobian(1+eps, 0., 2*pi,
                             [1., lambda t: np.cos(2*t), lambda t: np.sin(2*t)],
                             [1., lambda t: np.cos(2*t), lambda t: np.sin(2*t)])
        print('half-turn cell, perturbation', eps, np.linalg.svd(J, compute_uv=False))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        old_T = 3*mp.pi
        out = closure_mp(1., 0, old_T, dps=35, stages=1, N=1)
        print('mpf built at dps=15, number of warnings', len(caught), 'coarse mp frame verdict',
              out['verdict_frame'], 'computed angle', out['theta'], 'change', out['change_theta'])


def curves():
    # Check the quoted extrema more closely than the 4001-point test.
    curve = fourier_curve({1: 1., -2: .12+.05j, 2: .04-.03j, 4: .01-.015j},
                          {1: .1+.2j, 3: .2+.15j, 5: .03j})
    grid = np.linspace(0, 2*pi, 4001)
    vals = curve(grid)
    for j in [2, 3, 4]:
        i = vals[j].argmin()
        res = minimize_scalar(lambda t: curve(t)[j], bounds=(grid[i]-.002, grid[i]+.002),
                              method='bounded', options={'xatol': 1e-12})
        print('k,tau,speed index', j, 'sampled and refined minima', vals[j][i], res.fun)
    # Independent nonzero start and nonuniform speed. The comparison is a Cartesian endpoint subtraction.
    start, length = -.75, 2.35
    X, R = curve(start)[:2]
    Y, S = curve(start+length)[:2]
    r = closure(lambda t: curve(t)[2], lambda t: curve(t)[3], length, speed=lambda t: curve(t)[4], t0=start)
    print('shifted curve errors', np.linalg.norm(R.T@(Y-X)-r.dX)/r.L, np.linalg.norm(R.T@S-r.M))
    # A helix derived by resolving T into axial, radial and transverse components.
    max_x, max_m = 0., 0.
    for k, tau in [(1., 1.), (1., -1.), (2., .5), (.3, -2.), (1.5, .001)]:
        w = hypot(k, tau)
        a, b, n = np.array([tau, 0., k])/w, np.array([k, 0., -tau])/w, np.array([0., 1., 0.])
        for turns in [1., .37, 2.5]:
            z = turns*2*pi
            L = z/w
            r = closure(k, tau, L)
            X = tau*L/w*a+k/(w*w)*(np.sin(z)*b+(1-np.cos(z))*n)
            T = (tau*a+k*(np.cos(z)*b+np.sin(z)*n))/w
            N = np.cos(z)*n-np.sin(z)*b
            max_x = max(max_x, np.linalg.norm(X-r.dX)/L)
            max_m = max(max_m, np.linalg.norm(np.column_stack((T,N,np.cross(T,N)))-r.M))
    print('15 helix cases max norm(d)/L and Frobenius M errors', max_x, max_m)


if __name__ == '__main__':
    probes()
    curves()
