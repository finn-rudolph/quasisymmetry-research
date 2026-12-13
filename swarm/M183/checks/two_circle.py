"""First-order two-torus test in the rapid-spin (X144) seed, M183.

At the seed kappa=sigma=0 of swarm/X144/transverse.md the k=1 time harmonic of the linearized
trace F at radius rho is a complex harmonic function  Fh(z) = P(z) + conj(N(z)),  z = rho e^{is},
P,N holomorphic in the unit disk, N(0)=0 (derivation in swarm/M183/result.md, section 5).
A transverse (T-type) first-order QS torus at radius rho  <=>  |Fh| constant on |z| = rho.

Question: is there a non-monomial Fh with |Fh| constant on |z|=1 and on |z|=r<1 ?

Numerical exploration only (float64, truncated Fourier support K).  A truncated solve cannot prove
existence or non-existence; it reports the best residual of the mode equations
    c_l(rho) := l-th Fourier coefficient of |Fh|^2 on |z|=rho,  l = 1..L,  rho in {1, r}
found by least squares from many random starts, together with the distance of the minimiser from
the monomials.  Evidence level: numerical exploration (heuristic).
"""
import sys, numpy as np
from scipy.optimize import least_squares

def modes(p, n, rho, L, M=256):
    s = 2*np.pi*np.arange(M)/M
    z = rho*np.exp(1j*s)
    P = np.polyval(p[::-1], z)
    N = np.polyval(np.concatenate([[0], n])[::-1], z)
    F = P + np.conj(N)
    a = np.fft.fft(np.abs(F)**2)/M
    return a[1:L+1], a[0].real

def unpack(x, K):
    p = x[:K+1] + 1j*x[K+1:2*K+2]
    n = x[2*K+2:3*K+2] + 1j*x[3*K+2:4*K+2]
    return p, n

def resid(x, K, r, L, wdecay):
    p, n = unpack(x, K)
    c1, m1 = modes(p, n, 1.0, L)
    c2, m2 = modes(p, n, r, L)
    res = np.concatenate([c1.real, c1.imag, c2.real/ max(m2,1e-30)**0.0, c2.imag])
    # normalisation: mean of |F|^2 on unit circle = 1
    return np.concatenate([res, [m1-1.0]])

def monomial_distance(p, n):
    v = np.concatenate([p, n]); e = np.abs(v)**2
    return 1 - e.max()/e.sum()

def run(K, r, L, nstart, seed):
    rng = np.random.default_rng(seed)
    best = []
    for it in range(nstart):
        dec = rng.uniform(0.3, 0.9)**np.arange(K+1)
        p0 = (rng.normal(size=K+1)+1j*rng.normal(size=K+1))*dec
        n0 = (rng.normal(size=K)+1j*rng.normal(size=K))*dec[1:]
        x0 = np.concatenate([p0.real, p0.imag, n0.real, n0.imag])
        sol = least_squares(resid, x0, args=(K, r, L, 0.0), method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        p, n = unpack(sol.x, K)
        best.append((np.abs(sol.fun).max(), monomial_distance(p, n), p, n))
    return best

if __name__ == '__main__':
    r = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
    for K in (4, 6, 8, 12):
        L = 2*K   # all modes that the truncated product can populate: exact for the truncation
        out = run(K, r, L, 40, 1)
        nonmono = [b for b in out if b[1] > 1e-6]
        mono = [b for b in out if b[1] <= 1e-6]
        print(f"K={K} r={r} L={L}: {len(mono)} starts -> monomial (max resid {max([b[0] for b in mono], default=0):.1e}); "
              f"{len(nonmono)} starts -> non-monomial, their min resid {min([b[0] for b in nonmono], default=float('nan')):.2e}")
    # under-determined variant: only modes l<=K imposed (possible spurious truncation solutions)
    for K in (8, 12, 16, 24):
        L = K
        out = run(K, r, L, 40, 2)
        nonmono = sorted([b for b in out if b[1] > 1e-6], key=lambda b: b[0])
        print(f"[L=K] K={K} r={r}: non-monomial minimisers {len(nonmono)}, best resid {nonmono[0][0] if nonmono else float('nan'):.2e}")
        if nonmono:
            b = nonmono[0]
            # check the unimposed modes l in (K, 2K] : true residual of the truncated polynomial pair
            c1,_ = modes(b[2], b[3], 1.0, 2*K); c2,_ = modes(b[2], b[3], r, 2*K)
            print("     full residual incl. modes up to 2K:", f"{max(np.abs(c1).max(), np.abs(c2).max()):.2e}",
                  " |p| tail", np.abs(b[2][-3:]).round(4), " |n| tail", np.abs(b[3][-3:]).round(4), " monodist", round(b[1],4))
