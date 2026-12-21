"""Spectral evaluation of the rotational first series via its differential equation.

Numerical diagnostics only. Angles are normalized magnetic time t and line
label alpha, in the rotating frame. Leading batch axes are allowed. Keep a
singleton component axis on scalars (t is always axis -2).

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/meridian.py
"""
from functools import lru_cache
import sys
import time
import numpy as np
from scipy import fft
from scipy.integrate import solve_ivp


def dot(x, y):
    return np.sum(x*y, axis=-1, keepdims=True)


def rot(X):
    return np.stack([-X[..., 1], X[..., 0], np.zeros_like(X[..., 0])], axis=-1)


def av(x):
    return x.mean(axis=-2, keepdims=True)


def maxabs(x):
    return np.max(np.abs(x))


@lru_cache(maxsize=256)
def freq(n, order, modes, real):
    if real:
        j = np.arange(n//2+1)
    else:
        j = np.rint(fft.fftfreq(n, d=1/n))
    if order == -1:
        f = -1j*j/np.maximum(1, j*j)
    else:
        f = (1j*j)**order
    if n % 2 == 0 and order % 2:
        f[n//2] = 0
    if modes is not None:
        f[np.abs(j) > modes] = 0
    return f[:, None]


def diff(x, order=1, modes=None):
    n = x.shape[-2]
    real = np.isrealobj(x)
    f = freq(n, order, modes, real)
    if real:
        return fft.irfft(f*fft.rfft(x, axis=-2), n=n, axis=-2)
    return fft.ifft(f*fft.fft(x, axis=-2), axis=-2)


def grid(n):
    return 2*np.pi*np.arange(n)/n


def kepler(s, t, elongation=1., e02=1/9):
    """X, T, T_t, X_s, (X_s)_t and (X_s)_tt at label s."""
    k = elongation
    e = np.sqrt(e02+2*np.asarray(s)[..., None]/k)
    I = np.sqrt(1-(1+k*k)*e*e)
    a = t+np.zeros_like(e)
    for _ in range(6):
        a = a-(a+e*np.sin(a)-t)/(1+e*np.cos(a))
    S, C = np.sin(a), np.cos(a)
    w = 1+e*C
    p = lambda *a: np.stack(np.broadcast_arrays(*a), axis=-1)
    X = p(e+C, I*S, -k*e*S)
    T = p(-S, I*C, -k*e*C)/w[..., None]
    Tt = -X/(w[..., None]**3)
    G = p(1/(k*e), -(k+1/k)*S/I, -S/e)-(S/(k*e))[..., None]*T
    Gt = (p(0., -(k+1/k)*C/(w*I), -C/(w*e))
          -(C/(k*w*e))[..., None]*T-(S/(k*e))[..., None]*Tt)
    Gtt = -G/(w[..., None]**3)+3*X*dot(X, G)/(w[..., None]**5)
    return X, T, Tt, G, Gt, Gtt


class Surface:
    def __init__(self, T, U, Tt, Ut):
        self.T, self.U, self.Tt, self.Ut = T, U, Tt, Ut
        a, b, c = dot(T, T), dot(T, U), dot(U, U)
        self.a, self.b0, self.c0 = a, b, c
        area = self.area = a*c-b*b
        n = self.n = np.cross(T, U)/area
        l, m, o = self.l, self.m, self.o = c/area, -b/area, a/area
        f, g = -2*dot(Tt, n), -2*dot(Ut, n)
        self.f, self.g = f, g
        k1, k2 = l*f+m*g, m*f+o*g
        self.ra = ra = av(k2)/av(o)
        self.la = la = -av(m)/av(o)
        self.v1, self.v2 = v1, v2 = l+la*m, m+la*o
        self.mu1, self.mu2 = mu1, mu2 = k1-ra*m, k2-ra*o
        self.D, self.Q = av(mu1), av(v1)
        w = diff(np.concatenate((-mu1, -mu2, -v1, -v2), axis=-1), -1)
        self.eta1, self.eta2, self.xi1, self.xi2 = h, j, p, q = np.split(w, 4, axis=-1)
        self.G, self.A = n+h*T+j*U, p*T+q*U

    def rows(self):
        """Adjoint of the derivatives of D and Q with inputs dT and dU."""
        T, U, n = self.T, self.U, self.n
        v1, v2 = self.v1, self.v2
        V = T*v1+U*v2
        l, m, o = self.l, self.m, self.o
        P = self.Tt*v1+self.Ut*v2
        at, au = T*l+U*m, T*m+U*o
        M = T*self.mu1+U*self.mu2
        pn = 2*dot(P, n)
        H1, H2 = np.split(diff(np.concatenate((n*v1, n*v2), axis=-1)), 2, axis=-1)
        D1 = 2*n*dot(P, at)+pn*at-M*v1-V*self.mu1+2*H1
        D2 = 2*n*dot(P, au)+pn*au-M*v2-V*self.mu2+2*H2
        return D1, D2, -2*V*v1, -2*V*v2

    def shifts(self):
        """Columns multiplying an angular shear in the volume coordinate gauge."""
        v = self.eta2
        h = self.eta1+self.la*v
        return av(self.o*h*h+2*self.v2*h*v-self.v2**2/self.area)


def step(v):
    """chi, chi', chi'' on [-1, -1/4], logistic form."""
    if v <= -1:
        return 0., 0., 0.
    if v >= -.25:
        return 1., 0., 0.
    x, y = 1+v, -.25-v
    logit = -1/x+1/y
    if abs(logit) > 700:
        return float(logit > 0), 0., 0.
    u = np.exp(-abs(logit))
    d = 1/x**2+1/y**2
    g = u/(1+u)**2
    f = u/(1+u) if logit < 0 else 1/(1+u)
    return f, g*d, g*((1-2*f)*d*d-2/x**3+2/y**3)


class Reference:
    def __init__(self, delta=.02, a=1., c=1.e5, n=144, modes=38):
        self.delta, self.a, self.c = delta, a, c
        self.d, self.n, self.modes = c*delta**3, n, modes
        self.t = grid(n)
        self.start = -delta

    def profile(self, s):
        if s >= -.25*self.delta:
            return self.d*s**3, 3*self.d*s**2
        if s <= -self.delta:
            return 0., 0.
        f, g, h = step(s/self.delta)
        return (self.d*s**3*f-self.a*self.delta**2*g,
                self.d*s*s*(3*f+s/self.delta*g)-self.a*self.delta*h)

    def state(self, s, q):
        x, t, tt, g, gt, gtt = kepler(s, self.t)
        x = x+q
        t = t+diff(q)
        tt = tt+diff(q, 2)
        S = Surface(t, rot(x), tt, rot(t))
        S.X = x
        D1, D2, _, _ = S.rows()
        F, Fp = self.profile(s)
        dG = diff(S.G-g, 0, self.modes)
        A = diff(S.A, 0, self.modes)
        GD = av(dot(D1, gt+diff(dG))+dot(D2, rot(g+dG)))
        AD = av(dot(D1, diff(A))+dot(D2, rot(A)))
        S.AD, S.GD = AD, GD
        S.zeta = (Fp-GD)/AD
        S.beta = -F-S.zeta*S.Q
        S.dX = dG+S.zeta*A
        S.Xs = g+S.dX
        S.Ts = gt+diff(S.dX)
        S.Tts = gtt+diff(S.dX, 2)
        return S

    def rhs(self, s, y):
        S = self.state(s, y[:-2].reshape(-1, 3))
        dy = np.empty_like(y)
        dy[:-2] = S.dX.ravel()
        dy[-2], dy[-1] = S.beta.item(), np.exp(2*y[-2])*S.zeta.item()
        return dy

    def solve(self, end, rtol=2.e-11, atol=1.e-15):
        self.end = end
        self.sol = solve_ivp(self.rhs, (self.start, end), np.zeros(3*self.n+2),
                             method='DOP853', atol=atol, rtol=rtol,
                             max_step=self.delta/16, dense_output=True)
        if not self.sol.success:
            print("Reference integration failed", self.sol.message, self.sol.t[-1])
            sys.exit(3)
        return self

    def get(self, s):
        y = self.sol.sol(s)
        S = self.state(s, y[:-2].reshape(-1, 3))
        S.b, S.p = np.exp(y[-2]), 1+y[-1]
        return S

    def report(self, points=17):
        print(f"Reference: delta={self.delta} a={self.a} c={self.c} d={self.d:g} "
              f"n={self.n} m={self.modes} nfev={self.sol.nfev}")
        print("    s        D-F          AD         GD        zeta      b         p          "
              "r2       tang      tailXs      deltaX")
        for s in np.linspace(self.start, self.end, points):
            S = self.get(s)
            F, _ = self.profile(s)
            tang = dot(S.Tt, S.U)-dot(S.T, S.Ut)
            tail = maxabs(S.Xs-S.G-S.zeta*S.A)
            disp = maxabs(S.X-kepler(s, self.t)[0])
            print(f"{s: .5f} {S.D.item()-F:+.3e} {S.AD.item(): .5f} {S.GD.item(): .4e} "
                  f"{S.zeta.item(): .4e} {S.b:.7f} {S.p:.7f} {S.shifts().item(): .4f} "
                  f"{maxabs(tang):.1e} {tail:.1e} {disp:.3e}")
        print(flush=True)


if __name__ == "__main__":
    start = time.monotonic()
    for m in (22, 30, 38, 46, 54):
        ref = Reference(modes=m).solve(.02)
        ref.report(17 if m == 30 else 3)
    print(f"Completed in {time.monotonic()-start:.1f} s")
