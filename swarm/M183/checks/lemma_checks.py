"""Small checks for M183 result.md section 5 (internally checked, not proofs).

(1) exact (sympy): coefficients of N1(z) = pb(z) bb(q z) - pb(q z) bb(z) for (a,e) = (3,2), used in the hand
    exclusion of the smallest d = 1 case.  E_k, F_k stand for conj(e_k), conj(f_k).
(2) numerical (float64): the moment identities of Lemma F on ONE circle for the X144 waveform a = 1/5:
    sum |u_j|^2 = 1 and sum j |u_j|^2 = winding = -1.
(3) numerical (float64): the Fourier multiplier of Lemma E, by a centred finite difference of
    G(theta) = nonconstant part of |exp(-t|D|) exp(i(w s + theta))|^2 at theta = 0.
"""
import numpy as np, sympy as sp

# (1)
z, q, E1, E2, E3, F1, F2 = sp.symbols('z q E1 E2 E3 F1 F2')
pb = 1 - E1*z + E2*z**2 - E3*z**3
bb = 1 - F1*z + F2*z**2
N1 = sp.expand(pb*bb.subs(z, q*z) - pb.subs(z, q*z)*bb)
co = sp.Poly(N1, z).all_coeffs()[::-1]
claimed = {5: -E3*F2*q**2*(1-q),
           4: E3*F1*q*(1-q**2),
           3: -E3*(1-q**3) - E2*F1*q*(1-q) + E1*F2*q*(1-q),
           2: (1-q**2)*(E2-F2),
           1: (1-q)*(F1-E1),
           0: 0}
ok1 = all(sp.simplify(co[n]-claimed[n]) == 0 for n in claimed)
print("(1) coefficients of N1 for (a,e)=(3,2):", "PASS" if ok1 else "FAIL")

# (2)
M = 4096; s = 2*np.pi*np.arange(M)/M; zz = np.exp(1j*s); a = 0.2
A = zz*(1+a*zz**2)/(zz**2+a)
u = np.fft.fft(A)/M; j = np.fft.fftfreq(M, 1.0/M)
m0 = np.sum(np.abs(u)**2); m1 = np.sum(j*np.abs(u)**2)
print(f"(2) X144 waveform: sum|u_j|^2 = {m0:.15f}, sum j|u_j|^2 = {m1:.15f} (winding -1)")
ok2 = abs(m0-1) < 1e-12 and abs(m1+1) < 1e-12

# (3)
def G(theta, w, t):
    v = np.fft.fft(np.exp(1j*(w*s+theta)))/M
    Fh = np.fft.ifft(v*np.exp(-t*np.abs(j)))*M
    g = np.abs(Fh)**2
    return g - g.mean()
rng = np.random.default_rng(3)
worst = 0.0
for (w, r) in [(1, 0.5), (1, 0.8), (-1, 0.6), (2, 0.7), (3, 0.4)]:
    t = np.log(1/r)
    th = np.zeros(M)
    for mm in range(1, 9):
        th += rng.normal()*np.cos(mm*s) + rng.normal()*np.sin(mm*s)
    h = 1e-5
    dG = (G(h*th, w, t) - G(-h*th, w, t))/(2*h)
    thh = np.fft.fft(th)/M
    mult = 1j*np.exp(-abs(w)*t)*(np.exp(-np.abs(w+j)*t) - np.exp(-np.abs(w-j)*t))
    pred = np.real(np.fft.ifft(mult*thh)*M)
    err = np.abs(dG-pred).max()/np.abs(pred).max()
    worst = max(worst, err)
    lo = np.min(np.abs(mult[(np.abs(j) >= 1) & (np.abs(j) <= 40)])*np.exp(np.abs(j[(np.abs(j) >= 1) & (np.abs(j) <= 40)])*t))
    print(f"(3) w={w} r={r}: relative error of the multiplier formula {err:.1e}; min over 1<=|m|<=40 of |mult| e^(|m|t) = {lo:.3e}")
ok3 = worst < 1e-7
print("PASS" if (ok1 and ok2 and ok3) else "FAIL")
