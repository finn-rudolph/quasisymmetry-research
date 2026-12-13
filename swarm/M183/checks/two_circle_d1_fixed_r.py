"""Two-circle problem, rational real class with a simple zero of A at the origin (d = 1), FIXED r (M183).

A(z) = z prod_i (z-al_i)/(1-al_i z) prod_j (1-be_j z)/(z-be_j),  al_i, be_j real in (-1,1), nonzero, distinct.
result.md section 5: for rational A the second circle |z| = r is possible only for d = 1 (or the mirror
case), and then is equivalent to
    s_1 = sum al_i - sum be_j = 0,   log Lam(al_i) = 0,   log Lam(be_j) = -2 w log r,   w = 1 + a - e >= 1,
with Lam(z) = g(r^2 z)/g(z), g = prod_j (1-be_j z)/prod_i (1-al_i z).  The equation s_1 = 0 follows from the
others (result.md section 5), so it is dropped here: at fixed r the real system is square (a+e equations and
unknowns) and s_1 is printed as a consistency check.  Roots are re-verified on the harmonic extension by FFT.
Evidence level: numerical exploration (float64).  Finding no root proves nothing.
"""
import sys, numpy as np
from scipy.optimize import root

def Afun(z, d, al, be):
    v = z**d + 0j
    for a in al: v = v*(z-a)/(1-a*z)
    for b in be: v = v*(1-b*z)/(z-b)
    return v

def spread(d, al, be, rho, M=16384):
    s = 2*np.pi*np.arange(M)/M
    u = np.fft.fft(Afun(np.exp(1j*s), d, al, be))/M
    j = np.fft.fftfreq(M, 1.0/M)
    F = np.abs(np.fft.ifft(u*rho**np.abs(j))*M)
    return (F.max()-F.min())/F.mean(), F.mean()

def loglam(x, al, be, r):
    v = 0.0
    for a in al: v += np.log((1-a*x)/(1-r*r*a*x))
    for b in be: v -= np.log((1-b*x)/(1-r*r*b*x))
    return v

def system(y, a, e, r):
    x = np.tanh(y); al, be = x[:a], x[a:]
    w = 1+a-e
    return np.array([loglam(q, al, be, r) for q in al] + [loglam(q, al, be, r) + 2*w*np.log(r) for q in be])

def admissible(x, r, tol=1e-3):
    if not (tol < r < 1-tol): return False
    if np.any(np.abs(x) > 1-tol) or np.any(np.abs(x) < tol): return False
    dd = np.abs(x[:, None]-x[None, :]) + np.eye(len(x))
    return dd.min() > tol

def admissible_x(x, tol=1e-4):
    if np.any(np.abs(x) > 1-tol) or np.any(np.abs(x) < tol): return False
    dd = np.abs(x[:, None]-x[None, :]) + np.eye(len(x))
    return dd.min() > tol

if __name__ == '__main__':
    rng = np.random.default_rng(29)
    nstart = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    print("sanity  monomial z: spread at r=0.6:", f"{spread(1, [], [], 0.6)[0]:.1e}")
    for (a, e) in [(2, 2), (3, 2), (3, 3), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3), (5, 4), (5, 5), (6, 3), (6, 4)]:
        for r in [0.3, 0.5, 0.7, 0.9, 0.97]:
            found = []; nconv = 0
            for t in range(nstart):
                y0 = np.arctanh(rng.uniform(-0.98, 0.98, a+e))
                try:
                    sol = root(system, y0, args=(a, e, r), method='hybr', tol=1e-14)
                except Exception:
                    continue
                f = system(sol.x, a, e, r)
                if not np.all(np.isfinite(f)): continue
                res = np.abs(f).max(); x = np.tanh(sol.x)
                if res < 1e-11:
                    nconv += 1
                    if admissible_x(x):
                        key = tuple(np.round(np.concatenate([np.sort(x[:a]), np.sort(x[a:])]), 7))
                        if key not in [k for k, _ in found]: found.append((key, res))
            print(f"(a,e)=({a},{e}) w={1+a-e} r={r}: {nconv}/{nstart} converged, {len(found)} distinct admissible roots")
            for key, res in found[:3]:
                al = np.array(key[:a]); be = np.array(key[a:])
                s1, _ = spread(1, al, be, 1.0); sr, mean = spread(1, al, be, r)
                print(f"    al={al} be={be} res={res:.1e} s_1={al.sum()-be.sum():.1e} spread(1)={s1:.1e} spread(r)={sr:.2e} mean={mean:.6f} r^w={r**(1+a-e):.6f}")
