"""Numerical stress test of the finite-thickness matching argument.

Use the undifferentiated square f^2 x + i^2 for the thin layer instead of
solving the mean-derivative equation of winding.md. Use separate radial
Taylor jets of the twisted reference at its actual end. This is a check
of the rotational base only. None of these discretizations enters the proof.
"""
import sys

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq
from scipy.special import expit

from rates_check import parametric, surface_jets


def switch(v, left, right):
    t = np.clip((v-left)/(right-left), 0, 1)
    return expit(1/np.maximum(1-t, 1e-6)-1/np.maximum(t, 1e-6))


def geom(X):
    """Last two indices are the two coordinates and an angular grid."""
    n = X.shape[-1]
    m = np.fft.fftfreq(n, 1/n)
    m[n//2] = 0
    spectrum = np.fft.fft(X)
    Y = np.fft.ifft(1j*m*spectrum)
    Z = np.fft.ifft(-m**2*spectrum)
    if np.isrealobj(X):
        Y, Z = Y.real, Z.real
    length = np.sqrt(Y[..., 0, :]**2+Y[..., 1, :]**2)
    normal = np.stack((Y[..., 1, :], -Y[..., 0, :]), axis=-2) / length[..., None, :]
    curvature = (Y[..., 0, :]*Z[..., 1, :]-Y[..., 1, :]*Z[..., 0, :])/length**3
    L = curvature-normal[..., 0, :]/X[..., 0, :]
    return length, normal, L, curvature, Y


def mean(v):
    return np.mean(v, axis=-1, keepdims=True)


def initial(n, outer, tip, q):
    X, _, length, _ = parametric(n, 0.048, tip, outer)
    M0 = np.mean(length/X[:, 0])
    # At zero thickness the conserved square is one and I=q/M.
    x = 1/(1+(q/M0)**2)
    return np.vstack((X.T, x*np.ones(n)))


def layer(n, steps, outer, sign, tip, q, eps, pressure):
    X0 = initial(n, outer, tip, q)[:2]
    v = np.linspace(0, 1, steps+1)[:, None]
    t = switch(v, 0.08, 0.5)
    beta = (1-t)*np.arcsin(np.exp(-1/np.maximum(v, 1e-6)))+t*np.pi/2
    f = np.sin(beta)
    i0 = np.where(t == 1, 0, np.cos(beta))
    eta = switch(v, 0.36, 0.47)
    chi = switch(v, 2/3, 0.92)
    s = eps*(v-1)
    p0, p1, p2 = pressure
    P = sign*(1-chi)*f**2 + chi*(p0+p1*s+p2*s**2/2)
    if not np.all(sign*P[1:] > 0):
        raise ValueError("layer pressure lost its chosen sign")

    def integrate(y):
        return cumulative_trapezoid(y, dx=1/steps, axis=0, initial=0.)

    X = np.broadcast_to(X0, (steps+1, 2, n))
    x = np.ones((steps+1, n))
    for count in range(1, 24):
        length, normal, L, _, _ = geom(X)
        rho = X[:, 0, :]
        G = np.sqrt(x)
        M = mean(length/(rho*G))
        di = eta*q/M
        square_shift = -2*eps*integrate(f**2*G*L+rho**2*P)
        # (f^2 x + i^2)_v = -2 eps [f^2 sqrt(x) L + rho^2 p_r].
        newx = 1+(square_shift-di*(2*i0+di))/np.where(f > 0, f**2, 1)
        newX = X0+eps*integrate(normal/G[:, None, :])
        error = max(np.max(abs(newx-x)), np.max(abs(newX-X)))
        x, X = newx, newX
        if error < 3e-12:
            state = np.vstack((X[-1], x[-1]))
            return state, count, error
    raise ValueError(f"layer iteration failed, last difference {error}")


def reference(S, q, P=None):
    """Physical s derivative, or the scalar D/b^2 when P is absent."""
    X, x = S[..., :2, :], S[..., 2, :]
    rho = X[..., 0, :]
    length, normal, L, curvature, _ = geom(X)
    u = 1/np.sqrt(x)
    M = mean(length*u/rho)
    I = q/M
    A = mean(length*rho*u**3)
    C = mean(length*u**2*L/rho)
    N = mean(length*u**3/rho)
    if P is None:
        # g^{alpha alpha}=(1+I^2 u^2)/rho^2.
        return 2*(mean(length*rho*curvature*u**2)-I**2*A*C/(M+I**2*N))
    Ms = (2*C+P*A)/(1+I**2*N/M)
    xs = 2*(-L/u-rho**2*P+I**2*Ms/M)
    return np.concatenate((normal*u[..., None, :], xs[..., None, :]), axis=-2)


def jets(state, q, pressure, radius=0.00035, samples=32):
    # A nonlinear product on a radial power series can be evaluated by
    # coefficient extraction on roots of unity. Generate state through
    # degree three by its first-order evolution before evaluating D/b^2.
    r = radius
    phase = np.exp(2j*np.pi*np.arange(samples)/samples)
    S = np.broadcast_to(state, (samples, *state.shape)).astype(complex).copy()
    p0, p1, p2 = pressure
    P = (p0+p1*r*phase+p2*(r*phase)**2/2)[:, None]
    for j in range(1, 4):
        rhs = reference(S, q, P)
        coeff = r/j*np.mean(rhs*phase[:, None, None]**(1-j), axis=0).real
        S += coeff*phase[:, None, None]**j
    series = np.fft.fft(reference(S, q)[:, 0])/samples
    return series[:4].real*np.array([1, 1/r, 2/r**2, 6/r**3])


def adjust(state, q, sign):
    # In three successive orders the highest available pressure jet
    # has the same multiplier by differentiating the first-order flow.
    P = np.zeros(3)
    J = jets(state, q, P)
    multiplier = jets(state, q, (1., 0., 0.))[1]-J[1]
    P[0] = -J[1]/multiplier
    P[1] = -jets(state, q, P)[2]/multiplier
    P[2] = (-sign-jets(state, q, P)[3])/multiplier
    return P, multiplier


def test(outer, sign, n, steps):
    eps, q = 2e-5, 1/48

    def starting_D(tip):
        return reference(initial(n, outer, tip, q), q).item()

    bracket = (3.3, 4.35) if sign > 0 else (5., 7.)
    tip = brentq(starting_D, *bracket)
    derivative = (starting_D(tip+1e-4)-starting_D(tip-1e-4))/2e-4
    pressure, _ = adjust(initial(n, outer, tip, q), q, sign)
    print(f"right={outer} v_steps={steps} angle_points={n} thickness={eps} q=1/48")
    for iteration in range(15):
        state, count, err = layer(n, steps, outer, sign, tip, q, eps, pressure)
        J = jets(state, q, pressure)
        errors = abs(J-[0, 0, 0, -sign])
        if max(errors/[1e-10, 1e-7, 1e-5, 0.002]) < 1:
            break
        tip -= J[0]/derivative
        pressure, _ = adjust(state, q, sign)
    else:
        print("adjustment failed", tip, pressure, J)
        return False

    # Repeat radial coefficient extraction on a different circle and
    # compute D,D' and the leading rate sign from the surface maps.
    other = jets(state, q, pressure, radius=0.00024, samples=48)
    # Diagnostic only. Retain the original, coarser quadrature to show
    # why its coefficient estimates were not used for the final solve.
    coarse = jets(state, q, pressure, samples=16)
    X, x = state[:2], state[2]
    length, _, _, kap, Y = geom(X)
    D, Dp, balance, _, current, waveform, pair = surface_jets(
        X.T, Y.T, length, kap, 1/np.sqrt(x), pressure[0], q)
    nu, w0 = pair(0)
    _, wm = pair(48)
    A2 = (wm-w0)/48**2
    print(f"  updates={iteration} layer_steps={count} last_layer_change={err:.2g}")
    print(f"  tip={tip:.11g} P0={pressure[0]:.11g} P1={pressure[1]:.10g} P2={pressure[2]:.10g}")
    print("  D/b^2 jets", *(f"{v:+.6g}" for v in J))
    print("  second radius", *(f"{v:+.6g}" for v in other))
    print("  change at 16 samples", *(f"{v:+.3g}" for v in coarse-J))
    print(f"  surface |D|={abs(D):.2g} |D'|={abs(Dp):.2g} |nu|={abs(nu):.2g} "
          f"A0={w0.real:+.8g} A2={A2.real:+.8g} dW={waveform.real:+.8g}")
    return (np.min(x) > 0 and sign*pressure[0] > 0 and -sign*A2.real > 0
            and waveform.real < 0
            and max(abs(other-[0, 0, 0, -sign])/[1e-9, 1e-6, 1e-4, 0.01]) < 1
            and max(abs(D), abs(Dp), abs(balance), abs(current), abs(nu)) < 1e-6)


if __name__ == "__main__":
    ok = True
    for outer, sign in ((4.5, 1), (9., -1)):
        for n, steps in ((1536, 48), (3072, 96)):
            ok = test(outer, sign, n, steps) and ok
    if not ok:
        print("outside comparison tolerance")
        sys.exit(3)
    print("all comparisons passed")
