"""Two-circle problem, rational odd real class A(z) = z R(z^2), FIXED r (M183, result.md section 5).

R(x) = prod_i (x-xi_i)/(1-xi_i x) prod_j (1-eta_j x)/(x-eta_j),  xi_i, eta_j real in (-1,1), nonzero, distinct.
(xi > 0: a pair of real zeros +-sqrt(xi) of A; xi < 0: an imaginary pair.  d = 1 and s_1 = 0 automatically.)
Second-circle conditions (section 5, with g2 = prod (1-eta_j x)/prod (1-xi_i x)):
    g2(r^4 xi_i) = g2(xi_i),     g2(r^4 eta_j) = r^(-2w) g2(eta_j),     w = 1 + 2(a'-e').
Square system at fixed r (a'+e' real equations and unknowns), so solutions would come in curves in r.
The X144 waveform is the member a'=0, e'=1, eta=-a (w=-1), which is excluded by w >= 1.
Roots are re-verified on the harmonic extension by FFT.  Evidence level: numerical exploration (float64).
"""
import sys, numpy as np
from scipy.optimize import root

def Afun(z, xi, eta):
    x = z*z; v = z + 0j
    for a in xi: v = v*(x-a)/(1-a*x)
    for b in eta: v = v*(1-b*x)/(x-b)
    return v

def spread(xi, eta, rho, M=16384):
    s = 2*np.pi*np.arange(M)/M
    u = np.fft.fft(Afun(np.exp(1j*s), xi, eta))/M
    j = np.fft.fftfreq(M, 1.0/M)
    F = np.abs(np.fft.ifft(u*rho**np.abs(j))*M)
    return (F.max()-F.min())/F.mean(), F.mean()

def loglam2(x, xi, eta, r):
    q = r**4; v = 0.0
    for a in xi: v += np.log((1-a*x)/(1-q*a*x))
    for b in eta: v -= np.log((1-b*x)/(1-q*b*x))
    return v

def system(y, a, e, r):
    x = np.tanh(y); xi, eta = x[:a], x[a:]
    w = 1+2*(a-e)
    return np.array([loglam2(q, xi, eta, r) for q in xi] + [loglam2(q, xi, eta, r) + 2*w*np.log(r) for q in eta])

def admissible(x, tol=1e-4):
    if np.any(np.abs(x) > 1-tol) or np.any(np.abs(x) < tol): return False
    dd = np.abs(x[:, None]-x[None, :]) + np.eye(len(x))
    return dd.min() > tol

if __name__ == '__main__':
    rng = np.random.default_rng(23)
    nstart = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    sp1 = spread([], [-0.2], 1.0)[0]; sp8 = spread([], [-0.2], 0.8)[0]
    print(f"sanity  X144 waveform (xi none, eta=-1/5): spread at rho=1: {sp1:.1e}, at rho=0.8: {sp8:.3f}")
    for (a, e) in [(1, 1), (2, 1), (2, 2), (3, 1), (3, 2), (3, 3), (4, 2), (4, 3), (4, 4), (5, 3)]:
        for r in [0.3, 0.5, 0.7, 0.85, 0.95]:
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
                    if admissible(x):
                        key = tuple(np.round(np.concatenate([np.sort(x[:a]), np.sort(x[a:])]), 7))
                        if key not in [k for k, _ in found]: found.append((key, res))
            print(f"(a',e')=({a},{e}) w={1+2*(a-e)} r={r}: {nconv}/{nstart} converged, {len(found)} distinct admissible roots")
            for key, res in found[:3]:
                xi = np.array(key[:a]); eta = np.array(key[a:])
                s1, _ = spread(xi, eta, 1.0); sr, mean = spread(xi, eta, r)
                print(f"    xi={xi} eta={eta} res={res:.1e} spread(1)={s1:.1e} spread(r)={sr:.2e} mean={mean:.6f} r^w={r**(1+2*(a-e)):.6f}")
