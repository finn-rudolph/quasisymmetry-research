"""M292 brief check (numerical): on the conic K=k^2=A+B cos(2 w l), A^2-B^2=1, tau=alpha-w/K,
the parallel-transport (Bishop) complex curvature k*exp(i*int tau) equals
exp(i*alpha*l)*(cosh(rho/2) e^{-i w l} + sinh(rho/2) e^{i w l}), A=cosh(rho).
Also: the first-order ellipse matrix [[1/k,0],[k sigma,k]], sigma=Dk/(w k) ... has trace(M M^T)
= K(1+sigma^2)+1/K; we check it equals 2A (constant elongation e^rho)."""
import mpmath as mp
mp.mp.dps = 30
for (A, w, alpha) in [(mp.mpf('1.9206'), mp.mpf('0.8136'), mp.mpf('0.3840')),
                      (mp.mpf('5.3'), mp.mpf('0.2'), mp.mpf('-0.7'))]:
    B = mp.sqrt(A**2 - 1); rho = mp.acosh(A)
    K = lambda l: A + B*mp.cos(2*w*l)
    k = lambda l: mp.sqrt(K(l))
    tau = lambda l: alpha - w/K(l)
    err = 0; errf = 0
    for l in [mp.mpf(j)/7 for j in range(0, 40)]:
        phase = mp.quad(tau, [0, l])
        lhs = k(l)*mp.e**(1j*phase)
        rhs = mp.e**(1j*alpha*l)*(mp.cosh(rho/2)*mp.e**(-1j*w*l) + mp.sinh(rho/2)*mp.e**(1j*w*l))
        err = max(err, abs(lhs - rhs))
        sigma = mp.diff(k, l)/(w*k(l))
        f = K(l)*(1 + sigma**2) + 1/K(l)
        errf = max(errf, abs(f - 2*A))
    print(f"A={A} w={w} alpha={alpha}: max|bishop - two-exponential| = {mp.nstr(err,3)}, "
          f"max|trace(MM^T)-2A| = {mp.nstr(errf,3)}")
