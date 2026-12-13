"""Two-circle problem, rational case with a pole of P at infinity (M183 result.md section 5, case P-infinity).

A(z) = c z^d prod_i (z-al_i)/(1-conj(al_i) z) prod_j (1-conj(be_j) z)/(z-be_j),  d>=1, al_i, be_j in D\{0}.
Section 5: the second circle |z|=r is equivalent to k = r^w, w = d+a'-e, and
    s_l := sum al_i^l - sum be_j^l = 0  (l=1..d),   Lam(al_i)=1,   Lam(be_j)=r^(-2w),
    Lam(z) = prod_i m(al_i,z)/prod_j m(be_j,z),  m(g,z)=(1-conj(g) z)/(1-r^2 conj(g) z).
Numerical search (float64) from random starts; any root is re-verified on the harmonic extension itself.
Evidence level: numerical exploration.  No root found proves nothing.
"""
import sys, numpy as np
from scipy.optimize import least_squares

def Afun(z, d, al, be):
    v = z**d + 0j
    for a in al: v = v*(z-a)/(1-np.conj(a)*z)
    for b in be: v = v*(1-np.conj(b)*z)/(z-b)
    return v

def spread(d, al, be, rho, M=8192):
    s = 2*np.pi*np.arange(M)/M
    u = np.fft.fft(Afun(np.exp(1j*s), d, al, be))/M
    j = np.fft.fftfreq(M, 1.0/M)
    F = np.abs(np.fft.ifft(u*rho**np.abs(j))*M)
    return (F.max()-F.min())/F.mean(), F.mean()

def lam(z, al, be, r):
    v = 1.0+0j
    for a in al: v *= (1-np.conj(a)*z)/(1-r*r*np.conj(a)*z)
    for b in be: v /= (1-np.conj(b)*z)/(1-r*r*np.conj(b)*z)
    return v

def unpack(x, a, e):
    return x[:a]+1j*x[a:2*a], x[2*a:2*a+e]+1j*x[2*a+e:2*a+2*e], x[-1]

def system(x, d, a, e):
    al, be, r = unpack(x, a, e); w = d+a-e
    res = [np.sum(al**l)-np.sum(be**l) for l in range(1, d+1)]
    res += [lam(q, al, be, r)-1 for q in al]
    res += [lam(q, al, be, r)-r**(-2*w) for q in be]
    res = np.array(res)
    return np.concatenate([res.real, res.imag])

def admissible(al, be, r, tol=2e-2):
    pts = np.concatenate([al, be])
    if not (tol < r < 1-tol): return False
    if np.any(np.abs(pts) > 1-tol) or np.any(np.abs(pts) < tol): return False
    dd = np.abs(pts[:, None]-pts[None, :]) + np.eye(len(pts))
    return dd.min() > tol

if __name__ == '__main__':
    rng = np.random.default_rng(11)
    nstart = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    # reduction check on a deliberately one-sided test: the Lam-system residual and the direct spread
    # should vanish together.  Test: monomial limit al,be -> (none): d=2, spread must be 0 at any r.
    print("monomial z^2: spread at r=0.5:", f"{spread(2, np.array([]), np.array([]), 0.5)[0]:.2e}")
    for (d, a, e) in [(1, 2, 2), (1, 3, 2), (1, 3, 3), (1, 4, 3), (1, 4, 2), (2, 3, 3), (2, 4, 3), (1, 5, 4), (1, 1, 1), (1, 2, 1)]:
        w = d+a-e
        best = np.inf; bestx = None; roots = 0
        for t in range(nstart):
            x0 = np.concatenate([rng.uniform(-.8, .8, 2*a+2*e), [rng.uniform(0.2, 0.9)]])
            lo = np.concatenate([-np.ones(2*a+2*e), [0.02]]); hi = np.concatenate([np.ones(2*a+2*e), [0.98]])
            sol = least_squares(system, x0, args=(d, a, e), bounds=(lo, hi), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=500)
            al, be, r = unpack(sol.x, a, e)
            if admissible(al, be, r):
                rn = np.abs(sol.fun).max()
                if rn < best: best, bestx = rn, sol.x
                if rn < 1e-11: roots += 1
        if bestx is None:
            print(f"(d,a',e)=({d},{a},{e}) w={w}: no admissible minimiser in {nstart} starts (all runs end at degenerate/boundary configurations)")
            continue
        al, be, r = unpack(bestx, a, e)
        sp, mean = spread(d, al, be, r)
        tag = "ROOT" if best < 1e-11 else "NOROOT"
        print(f"{tag} (d,a',e)=({d},{a},{e}) w={w}: best admissible residual {best:.2e} ({roots} roots); at it r={r:.4f}, "
              f"direct spread(|Fh|,r)={sp:.2e}, mean={mean:.5f}, r^w={r**w:.5f}")
