"""Two-circle problem, rational conjugation-symmetric case, FIXED r (M183).

A(z) = z^d prod_i (z-al_i)/(1-al_i z) prod_j (1-be_j z)/(z-be_j),   al_i, be_j real in (-1,1)\{0}, distinct.
With g(z) = prod_j (1-be_j z)/prod_i (1-al_i z) and Lam(z) = g(r^2 z)/g(z) the second-circle conditions are
    log Lam(al_i) = 0,   log Lam(be_j) = -2 w log r,   w = d + a - e   (and for d>=1: power sums s_l = 0, l=1..d).
In the real class with d = 0 this is a square system at fixed r (a+e equations, a+e unknowns).
Roots are re-verified directly on the harmonic extension (FFT).  Evidence level: numerical, float64.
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
    w = a-e
    return np.array([loglam(q, al, be, r) for q in al] + [loglam(q, al, be, r) + 2*w*np.log(r) for q in be])

def admissible(x, tol=1e-4):
    if np.any(np.abs(x) > 1-tol) or np.any(np.abs(x) < tol): return False
    dd = np.abs(x[:, None]-x[None, :]) + np.eye(len(x))
    return dd.min() > tol

if __name__ == '__main__':
    rng = np.random.default_rng(5)
    nstart = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    for (a, e) in [(1, 0), (2, 1), (3, 2), (3, 1), (4, 3), (4, 2), (4, 1), (5, 4), (5, 3), (6, 5)]:
        for r in [0.3, 0.5, 0.7, 0.9]:
            found = []; nconv = 0
            for t in range(nstart):
                y0 = np.arctanh(rng.uniform(-0.98, 0.98, a+e))
                try:
                    sol = root(system, y0, args=(a, e, r), method='hybr', tol=1e-14)
                except Exception:
                    continue
                x = np.tanh(sol.x)
                res = np.abs(system(sol.x, a, e, r)).max()
                if res < 1e-11:
                    nconv += 1
                    if admissible(x):
                        key = tuple(np.round(np.concatenate([np.sort(x[:a]), np.sort(x[a:])]), 7))
                        if key not in [f[0] for f in found]:
                            found.append((key, res))
            msg = f"(a,e)=({a},{e}) r={r}: {nconv}/{nstart} converged, {len(found)} distinct admissible roots"
            print(msg)
            for key, res in found[:4]:
                al = np.array(key[:a]); be = np.array(key[a:])
                sp1, _ = spread(0, al, be, 1.0); sp, mean = spread(0, al, be, r)
                print(f"    al={al} be={be} res={res:.1e}  spread(1)={sp1:.1e} spread(r)={sp:.2e} mean={mean:.6f} r^w={r**(a-e):.6f}")
