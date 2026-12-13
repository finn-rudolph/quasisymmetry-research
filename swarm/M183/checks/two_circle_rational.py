"""Two-circle problem, rational case (M183 result.md section 5).

Fh = P + conj(N) harmonic on the closed unit disk, |Fh| = 1 on |z|=1 and |Fh| = k on |z|=r.
On |z|=1, Fh = A(z) = c prod_i (z-al_i)/(1-conj(al_i) z) * prod_j (1-conj(be_j) z)/(z-be_j)
(a zeros al_i and e poles be_j in the open disk, all nonzero, simple).  Section 5 shows that the
second circle is equivalent to   k = r^(a-e)   and
    Lam(al_i) = 1  (all i),      Lam(be_j) = r^(-2(a-e))  (all j),
    Lam(z) = prod_i m(al_i,z) / prod_j m(be_j,z),   m(g,z) = (1-conj(g) z)/(1-r^2 conj(g) z).

This script (float64 exploration, evidence level: numerical / heuristic)
  1. checks the reduction itself: for random admissible (al,be,r) the residual of the Lam-system
     vanishes iff |Fh| is constant on |z|=r   (tested through the direct evaluation of Fh);
  2. searches the Lam-system from many random starts for admissible roots
     (|al|,|be|<1, distinct, 0<r<1) and re-verifies any root directly on the harmonic function.
Exit status 0; prints NOROOT/ROOT lines.  A search that finds no root proves nothing.
"""
import sys, numpy as np
from scipy.optimize import least_squares

def Afun(z, al, be, c=1.0):
    v = c*np.ones_like(z, dtype=complex)
    for a in al: v = v*(z-a)/(1-np.conj(a)*z)
    for b in be: v = v*(1-np.conj(b)*z)/(z-b)
    return v

def harmonic_ext(al, be, rho, M=4096):
    """harmonic extension of A|_{|z|=1} to radius rho, via FFT of boundary values"""
    s = 2*np.pi*np.arange(M)/M
    u = np.fft.fft(Afun(np.exp(1j*s), al, be))/M
    j = np.fft.fftfreq(M, 1.0/M)
    return np.fft.ifft(u*rho**np.abs(j))*M

def lam(z, al, be, r):
    v = 1.0+0j
    for a in al: v *= (1-np.conj(a)*z)/(1-r*r*np.conj(a)*z)
    for b in be: v /= (1-np.conj(b)*z)/(1-r*r*np.conj(b)*z)
    return v

def system(x, a, e):
    al = x[:a] + 1j*x[a:2*a]; be = x[2*a:2*a+e] + 1j*x[2*a+e:2*a+2*e]; r = x[-1]
    res = []
    for q in al: res.append(lam(q, al, be, r) - 1)
    for q in be: res.append(lam(q, al, be, r) - r**(-2*(a-e)))
    res = np.array(res)
    return np.concatenate([res.real, res.imag, [al[0].imag]])   # last: fix the rotation

def admissible(al, be, r, tol=1e-3):
    pts = np.concatenate([al, be])
    if not (tol < r < 1-tol): return False
    if np.any(np.abs(pts) > 1-tol) or np.any(np.abs(pts) < tol): return False
    d = np.abs(pts[:, None]-pts[None, :]) + np.eye(len(pts))
    return d.min() > tol

def modulus_spread(al, be, rho):
    F = np.abs(harmonic_ext(al, be, rho))
    return (F.max()-F.min())/F.mean(), F.mean()

if __name__ == '__main__':
    rng = np.random.default_rng(7)
    # 1. sanity of the reduction on the known one-circle family (X144 waveform):
    #    A = z (1+a z^2)/(z^2+a): zero at 0 (P = sigma z), poles at +-i sqrt(a); constant modulus only at rho=1
    a0 = 0.2
    al0 = np.array([0j, 0j, 0j])[:0]; be0 = np.array([1j*np.sqrt(a0), -1j*np.sqrt(a0)])
    s = 2*np.pi*np.arange(4096)/4096; z = np.exp(1j*s)
    Ax = z*(1+a0*z*z)/(z*z+a0)
    u = np.fft.fft(Ax)/4096; j = np.fft.fftfreq(4096, 1/4096)
    for rho in (1.0, 0.8, 0.5):
        F = np.abs(np.fft.ifft(u*rho**np.abs(j))*4096)
        print(f"X144 waveform a=1/5: rho={rho}: relative spread of |Fh| = {(F.max()-F.min())/F.mean():.3e}")
    # 2. reduction check: residual of Lam-system small <=> spread small, along random data
    print("reduction check (random data): |Lam residual|  vs  spread of |Fh| on |z|=r")
    for t in range(4):
        a, e = 2, 1
        al = 0.7*(rng.uniform(-1, 1, a)+1j*rng.uniform(-1, 1, a)); be = 0.7*(rng.uniform(-1, 1, e)+1j*rng.uniform(-1, 1, e)); r = rng.uniform(0.3, 0.9)
        x = np.concatenate([al.real, al.imag, be.real, be.imag, [r]])
        print(f"   resid {np.abs(system(x, a, e)[:-1]).max():.3e}   spread {modulus_spread(al, be, r)[0]:.3e}")
    # 3. search
    nstart = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    for (a, e) in [(1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 2), (5, 3)]:
        roots = []; best = np.inf
        for t in range(nstart):
            x0 = np.concatenate([rng.uniform(-.8, .8, 2*a), rng.uniform(-.8, .8, 2*e), [rng.uniform(0.15, 0.95)]])
            lo = np.concatenate([-np.ones(2*a+2*e), [1e-3]]); hi = np.concatenate([np.ones(2*a+2*e), [1-1e-3]])
            try:
                sol = least_squares(system, x0, args=(a, e), bounds=(lo, hi), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=600)
            except Exception as ex:
                continue
            al = sol.x[:a]+1j*sol.x[a:2*a]; be = sol.x[2*a:2*a+e]+1j*sol.x[2*a+e:2*a+2*e]; r = sol.x[-1]
            rn = np.abs(sol.fun).max()
            if admissible(al, be, r):
                best = min(best, rn)
                if rn < 1e-10:
                    roots.append((al, be, r))
        if roots:
            al, be, r = roots[0]
            sp, mean = modulus_spread(al, be, r)
            print(f"ROOT   (a,e)=({a},{e}): {len(roots)} admissible roots; first: r={r:.6f} al={np.round(al,6)} be={np.round(be,6)}; "
                  f"direct check spread(|Fh|, r)={sp:.2e}, k={mean:.6f}, r^(a-e)={r**(a-e):.6f}")
        else:
            print(f"NOROOT (a,e)=({a},{e}): {nstart} starts, smallest residual among admissible minimisers {best:.2e}")
