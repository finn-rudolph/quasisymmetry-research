"""Numerical Kepler surface differential test in normalized time, z orientation reversed.
MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/seed_probe.py
"""
import sys

import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as j
import numpy as np


def mean(x):
    return j.mean(x, axis=0)


def dt(x):
    shape = x.shape
    freq = j.fft.fftfreq(shape[0], d=1/shape[0]).reshape((-1,)+(1,)*(len(shape)-1))
    return j.real(j.fft.ifft(j.fft.fft(x, axis=0)*(1j*freq), axis=0))


def integ(x):
    shape = x.shape
    freq = j.fft.fftfreq(shape[0], d=1/shape[0]).reshape((-1,)+(1,)*(len(shape)-1))
    return j.real(j.fft.ifft(j.fft.fft(x, axis=0)*(-1j*freq/j.maximum(1, freq*freq)), axis=0))


def rot(x):
    return j.stack((-x[:, 1], x[:, 0], 0*x[:, 0]), axis=1)


def dot(x, y):
    return j.sum(x*y, axis=1)


def maps(x, shift=0.):
    T = dt(x)
    E = rot(x)+shift
    a, b, c = dot(T, T), dot(T, E), dot(E, E)
    h2 = a*c-b*b
    N = j.cross(T, E)/h2[:, None]
    l, m, n = c/h2, -b/h2, a/h2
    H = -2*dot(dt(T), N)
    L = -2*dot(dt(E), N)
    kt, ka = l*H+m*L, m*H+n*L
    rem = mean(ka)/mean(n)
    D = mean(kt)-rem*mean(m)
    lam = -mean(m)/mean(n)
    vt, va = l+lam*m, m+lam*n
    Q = mean(vt)
    t, u = integ(D-kt+rem*m), integ(-ka+rem*n)
    G = N+t[:, None]*T+u[:, None]*E
    A = integ(Q-vt)[:, None]*T-integ(va)[:, None]*E
    g = t+lam*u
    r = mean(n*g*g+2*va*u*g-va*va/h2)
    return D, Q, G, A, r


def seed(e, k, n):
    t = j.arange(n)*2*j.pi/n
    a = t
    for _ in range(10):
        a = a-(a+e*j.sin(a)-t)/(1+e*j.cos(a))
    return j.stack((e+j.cos(a), j.sqrt(1-(1+k*k)*e*e)*j.sin(a),
                    -k*e*j.sin(a)), axis=1)


def derivative(f, x, v):
    return jax.jvp(f, (x,), (v,))[1]


def quantities(e, k, n):
    x = seed(e, k, n)
    D, Q, G, A, r = maps(x)
    Dg, Qg, Gg, Ag, _ = derivative(maps, x, G)
    Da, Qa, Ga, Aa, _ = derivative(maps, x, A)
    Z = Ag-Ga
    Dz = derivative(lambda y: maps(y)[0], x, Z)
    def GD(y):
        return derivative(lambda z: maps(z)[0], y, maps(y)[2])
    B = derivative(GD, x, A)
    C = derivative(GD, x, Z)
    R = C-B*Dz/Da
    sha = lambda y: maps(x, y)
    zd = j.zeros_like(x)
    _, _, M, N, _ = derivative(sha, zd, G)
    gD, gQ = derivative(sha, zd, M)[:2]
    hD, hQ = derivative(sha, zd, N)[:2]
    G0 = derivative(lambda l: seed(l, k, n), e, 1.)/(k*e)
    print(f"e={e:.4f} k={k:.3f} n={n}: D={D:.2e} GD={Dg:.2e} |G-G0|={j.max(j.abs(G-G0)):.2e} AD-GQ={Da-Qg:.2e}")
    print(f"Q={Q:.8g} AD={Da:.8g} ZD={Dz:.8g} A(GD)={B:.8g} Z(GD)={C:.8g} R={R:.8g}")
    print(f"omega2 const={gD:.2g} zeta={gQ+hD:.9g} zeta^2={hQ:.8g} guess={-r:.8g} omega0/zeta~{-Dz:.8g}")
    return np.array([D, Dg, j.max(j.abs(G-G0)), Da-Qg, gD, hD+gQ+r])


if __name__ == "__main__":
    errs = []
    for n in (96, 192):
        for k, e in ((1., .2), (1., 1/3), (1., .45), (1.5, 1/3), (.8, .4)):
            errs.append(quantities(e, k, n))
    print("Maximum errors", np.max(np.abs(errs), axis=0))
