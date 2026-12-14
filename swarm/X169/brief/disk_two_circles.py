"""X169 brief, first test: the rapid-spin two-circle disk problem (graph d63ddb2c, M183 sections 4-5).

At first order in X144's rapid-spin chart, two transverse QS circles |y| = 1 and |y| = r need a complex harmonic
F = P + conj(N) on the closed unit disk, N(0) = 0, with constant modulus on both circles and P'(0) != 0.
With A = F on the unit circle, unimodular after scaling, A = exp(i Theta), Fourier coefficients a_j, the trace on
|z| = r is sum_j a_j r^|j| e^{ij theta}. Using unimodularity on |z| = 1, its squared modulus is constant iff for all l >= 1

    E_l := sum_{j>=1} (1 - r^{2j}) [ a_{j+l} conj(a_j) + a_{-j} conj(a_{-j-l}) ] = 0 .

(E_l is r^{-l} times the l-th Fourier coefficient of |F|^2 on |z| = r; all weights are at most one, so the rescaled
system is well conditioned.) Monomials a_w = 1 solve it for every r; their linearization is diagonal and invertible
(multiplier proportional to r^|w+l| - r^|w-l|), so they are isolated.

Search: Theta = w*theta + sum_{j<=K} (alpha_j cos j theta + beta_j sin j theta), random starts, least squares on
E_1..E_L with L > K (more equations than unknowns in the truncation; a genuine smooth solution must make the
residual fall as K grows). Report the final residual, the distance from a monomial and the windings of F on both circles.
Float64 exploration only: it can show candidates or their absence in the sampled region, never an exclusion.

Usage: disk_two_circles.py r w K L starts seed amplitude
"""
import sys
import numpy as np
from scipy.optimize import least_squares

def coeffs(theta_par, w, K, Ngrid):
    th = 2 * np.pi * np.arange(Ngrid) / Ngrid
    al, be = theta_par[:K], theta_par[K:]
    j = np.arange(1, K + 1)
    Theta = w * th + np.cos(np.outer(th, j)) @ al + np.sin(np.outer(th, j)) @ be
    a = np.fft.fft(np.exp(1j * Theta)) / Ngrid  # a[j] for j = 0..N/2, negative j at the end
    return a

def E(a, r, L, Jmax):
    N = len(a)
    get = lambda j: a[j % N]
    out = np.empty(L, dtype=complex)
    jj = np.arange(1, Jmax + 1)
    mu = 1 - r ** (2 * jj)
    for l in range(1, L + 1):
        out[l - 1] = np.sum(mu * (get(jj + l) * np.conj(get(jj)) + get(-jj) * np.conj(get(-jj - l))))
    return out

def winding(vals):
    ph = np.unwrap(np.angle(vals))
    return int(round((ph[-1] - ph[0] + (ph[1] - ph[0])) / (2 * np.pi)))

def trace(a, rho, Ngrid):
    N = len(a)
    j = np.fft.fftfreq(N, 1.0 / N).astype(int)
    return np.fft.ifft(a * rho ** np.abs(j)) * N

def main():
    r = float(sys.argv[1]); w = int(sys.argv[2]); K = int(sys.argv[3]); L = int(sys.argv[4])
    starts = int(sys.argv[5]); seed = int(sys.argv[6]); amp = float(sys.argv[7])
    Ngrid = 2048
    Jmax = Ngrid // 2 - L - 2
    rng = np.random.default_rng(seed)

    def res(x):
        e = E(coeffs(x, w, K, Ngrid), r, L, Jmax)
        return np.concatenate([e.real, e.imag])

    print(f"r={r} w={w} K={K} L={L} starts={starts} seed={seed} amp={amp} grid={Ngrid}")
    print("start  residual      nonmono   |a_1|     wind_out wind_in  max|a_j|,|j|>K+8   modulus ratio")
    best = []
    for s in range(starts):
        decay = np.exp(-0.3 * np.arange(1, K + 1))
        x0 = amp * rng.standard_normal(2 * K) * np.concatenate([decay, decay])
        meth = "lm" if L >= K else "trf"  # lm needs at least as many residuals as unknowns
        sol = least_squares(res, x0, method=meth, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000 * (2 * K))
        a = coeffs(sol.x, w, K, Ngrid)
        rn = np.linalg.norm(res(sol.x))
        nonmono = 1 - np.max(np.abs(a) ** 2)
        tout = trace(a, 1.0, Ngrid); tin = trace(a, r, Ngrid)
        modin = np.abs(tin)
        jj = np.fft.fftfreq(Ngrid, 1.0 / Ngrid).astype(int)
        tail = np.max(np.abs(a[np.abs(jj) > K + 8 + abs(w)]))
        line = (f"{s:5d}  {rn:.3e}  {nonmono:.3e}  {abs(a[1]):.3e}  {winding(tout):6d} {winding(tin):7d}"
                f"  {tail:.2e}   {modin.min()/modin.max():.6f}")
        print(line, flush=True)
        best.append((rn, nonmono, s))
    best.sort()
    print("smallest residuals with nonmono > 1e-3:", [(f"{b[0]:.2e}", f"{b[1]:.2e}", b[2]) for b in best if b[1] > 1e-3][:5])

if __name__ == "__main__":
    main()
