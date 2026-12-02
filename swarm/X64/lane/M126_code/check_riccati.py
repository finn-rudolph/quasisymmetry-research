"""
Floating-point check of the level-2 statements used in Theorems 9'', 11, 12 (result.md, Section 7f):
  * the real Riccati equation (R) for rho = Re(g/K) - c1,
        rho' = (hF - c1^2) - 2 c1 rho - rho^2 - om0^2/kappa^4 + 2 om0 tau/kappa^2,     <rho> = 0,
    has a periodic solution for given periodic kappa > 0, tau and constants om0, c1 (Newton iteration in Fourier space);
  * with g := K (c1 + rho + i om0/kappa^2), K = kappa exp(i Theta), Theta' = tau, Q := (g - K')/(2 conj K), the system (L2)
    holds:  g' = hF K - 2 conj(g) Q,  Im(conj(K) g) = om0;
  * the loop identity (LM):  hF = c1^2 + <rho^2> + om0^2 <kappa^-4> - 2 om0 <tau kappa^-2>.
The functions kappa, tau are arbitrary periodic functions (the curve need not close; the statements are local in the curve).
Run: python3 code/check_riccati.py        (1 s)
"""
import numpy as np

N = 256
s = np.arange(N) * 2 * np.pi / N
k = np.fft.fftfreq(N, d=1.0 / N)


def dx(f):
    return np.fft.ifft(1j * k * np.fft.fft(f))


def integ(f):                      # periodic primitive of a mean-zero function, with mean zero
    F = np.fft.fft(f)
    F[0] = 0
    kk = k.copy()
    kk[0] = 1
    return np.fft.ifft(F / (1j * kk))


for (om0, c1) in ((0.4, 0.05), (-0.03, 0.2), (0.7, 0.0)):
    kappa = 1 + 0.2 * np.cos(s) + 0.05 * np.sin(3 * s)
    tau = 0.3 * np.sin(2 * s) + 0.1 * np.cos(s) + 0.07
    f = -om0 ** 2 / kappa ** 4 + 2 * om0 * tau / kappa ** 2
    rho = np.zeros(N)
    A = 0.0
    D = np.real(np.fft.ifft(1j * k[:, None] * np.fft.fft(np.eye(N), axis=0), axis=0))
    for step in range(1, 21):      # continuation in the size of the forcing, Newton at each step
        ft = f * step / 20
        for it in range(60):       # Newton: rho' + 2 c1 rho + rho^2 - A - ft = 0, <rho> = 0
            res = dx(rho).real + 2 * c1 * rho + rho ** 2 - A - ft
            # linearised: d' + (2 c1 + 2 rho) d - dA = -res, <d> = 0
            M = np.zeros((N + 1, N + 1))
            M[:N, :N] = D + np.diag(2 * c1 + 2 * rho)
            M[:N, N] = -1
            M[N, :N] = 1.0 / N
            sol = np.linalg.solve(M, np.concatenate([-res, [-rho.mean()]]))
            rho = rho + sol[:N]
            A = A + sol[N]
            if np.max(np.abs(sol)) < 1e-13:
                break
    hF = c1 ** 2 + A
    Theta = integ(tau - tau.mean()).real + tau.mean() * s
    K = kappa * np.exp(1j * Theta)
    # K is quasi-periodic; work with weight-0 quantities: mu = g/K, and Q/K^2, which are periodic
    mu = c1 + rho + 1j * om0 / kappa ** 2
    KpK = dx(kappa).real / kappa + 1j * tau                 # K'/K
    QK2 = (mu - KpK) / (2 * kappa ** 2)                     # Q/K^2 = (g - K')/(2 conj(K) K^2)
    # (L2): g' = hF K - 2 conj(g) Q   <=>   mu' + mu K'/K = hF - 2 conj(mu) |K|^2 (Q/K^2)
    lhs = dx(mu) + mu * KpK
    rhs = hF - 2 * np.conj(mu) * kappa ** 2 * QK2
    r1 = np.max(np.abs(lhs - rhs))
    r2 = abs(hF - (c1 ** 2 + np.mean(rho ** 2) + om0 ** 2 * np.mean(kappa ** -4) - 2 * om0 * np.mean(tau / kappa ** 2)))
    print("om0 = %5.2f, c1 = %4.2f:  hF = %+.6f;  residual of (L2) %.1e;  residual of (LM) %.1e;  max|rho| = %.3f" % (om0, c1, hF, r1, r2, np.max(np.abs(rho))))
    assert r1 < 1e-9 and r2 < 1e-12
print("OK")
