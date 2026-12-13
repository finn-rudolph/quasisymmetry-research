"""Checks of the algebra behind Theorem D (M183 result.md section 5), mpmath 40 digits, random rational data.

A(z)   = c z^d prod_i (z-al_i)/(1-conj(al_i) z) prod_j (1-conj(be_j) z)/(z-be_j)        (|A| = 1 on |z| = 1)
B_r(z) =   z^d prod_i (z-r^2 al_i)/(1-conj(al_i) z) prod_j (1-conj(be_j) z)/(z-r^2 be_j)
A = P + nt,  nt = sum of principal parts at the poles in the open disk (d >= 0: at the be_j),
C = P + nt(z/r^2)  is the function equal to the harmonic extension Fh of A|_{|z|=1} on |z| = r.
Checked:
 (1) C equals the harmonic extension on |z| = r (against a direct Fourier evaluation of the Poisson extension);
 (2) residue ratios:  Res_{1/conj(al_i)} B_r / Res A = 1/conj(Lam(al_i)),
                      Res_{r^2 be_j} B_r / (r^2 Res_{be_j} A) = r^(2(a-e)+2d) Lam(be_j);
 (3) d = 0:  C(0) = A(0)  while  B_r(0) = r^(2(a-e)) A(0)/c   (the contradiction in Theorem D(a));
 (4) d = 1:  C - A = O(1/z) at infinity, and  z (B_r - A/c) -> A'(inf)(1-r^2) s_1,  s_1 = sum al - sum be;
 (5) |B_r| = r^(d+a-e) on |z| = r.
Evidence level: numerical identity checks at 40 digits on random data (not proofs).
"""
import mpmath as mp
mp.mp.dps = 40
import random
random.seed(7)

def rnd_pt(lo=0.15, hi=0.9):
    rho = random.uniform(lo, hi); th = random.uniform(0, 2*mp.pi)
    return mp.mpf(rho)*mp.e**(1j*th)

def A_of(z, d, al, be, c=1):
    v = c*z**d
    for a in al: v *= (z-a)/(1-mp.conj(a)*z)
    for b in be: v *= (1-mp.conj(b)*z)/(z-b)
    return v

def Br_of(z, d, al, be, r):
    v = z**d
    for a in al: v *= (z-r*r*a)/(1-mp.conj(a)*z)
    for b in be: v *= (1-mp.conj(b)*z)/(z-r*r*b)
    return v

def Lam(z, al, be, r):
    v = mp.mpf(1)
    for a in al: v *= (1-mp.conj(a)*z)/(1-r*r*mp.conj(a)*z)
    for b in be: v /= (1-mp.conj(b)*z)/(1-r*r*mp.conj(b)*z)
    return v

def residue(f, p, eps=mp.mpf(10)**(-12)):
    # simple pole: contour average on a small circle
    n = 16; s = 0
    for k in range(n):
        w = eps*mp.e**(2j*mp.pi*k/n)
        s += f(p+w)*w
    return s/n

worst = {k: mp.mpf(0) for k in ['poisson', 'res_al', 'res_be', 'C0', 'Br0', 'inf', 's1', 'modBr']}
for trial in range(12):
    d = trial % 2
    a = random.randint(1, 3); e = random.randint(1, 3)
    al = [rnd_pt() for _ in range(a)]; be = [rnd_pt() for _ in range(e)]
    r = mp.mpf(random.uniform(0.3, 0.9)); c = mp.e**(1j*random.uniform(0, 6.28))
    A = lambda z: A_of(z, d, al, be, c)
    Br = lambda z: Br_of(z, d, al, be, r)
    rho = [residue(A, b) for b in be]
    nt = lambda z: sum(rj/(z-b) for rj, b in zip(rho, be))
    P = lambda z: A(z) - nt(z)
    C = lambda z: P(z) + nt(z/(r*r))
    # (1) Poisson extension by Fourier coefficients (quadrature on the unit circle), compared with C on |z| = r
    M = 256
    zs = [mp.e**(2j*mp.pi*k/M) for k in range(M)]
    vals = [A(z) for z in zs]
    def coeff(j): return sum(v*z**(-j) for v, z in zip(vals, zs))/M
    J = 60
    cf = {j: coeff(j) for j in range(-J, J+1)}
    z0 = r*mp.e**(1j*mp.mpf('0.7'))
    Fh = sum(cf[j]*r**abs(j)*mp.e**(1j*j*mp.mpf('0.7')) for j in range(-J, J+1))
    worst['poisson'] = max(worst['poisson'], abs(Fh - C(z0)))
    # (2) residue ratios
    for q in al:
        p = 1/mp.conj(q)
        ratio = residue(Br, p)/(residue(A, p)/c)
        worst['res_al'] = max(worst['res_al'], abs(ratio - 1/mp.conj(Lam(q, al, be, r))))
    for q, rj in zip(be, rho):
        ratio = residue(Br, r*r*q)/(r*r*rj/c)
        worst['res_be'] = max(worst['res_be'], abs(ratio - r**(2*(a-e)+2*d)*Lam(q, al, be, r)))
    # (3),(4)
    if d == 0:
        worst['C0'] = max(worst['C0'], abs(C(0) - A(0)))
        worst['Br0'] = max(worst['Br0'], abs(Br(0) - r**(2*(a-e))*A(0)/c))
    else:
        big = mp.mpf(10)**12
        worst['inf'] = max(worst['inf'], abs((C(big) - A(big))*big - sum(rho)*(r*r-1)))
        s1 = sum(al) - sum(be)
        lead = A(big)/(c*big)
        worst['s1'] = max(worst['s1'], abs(big*(Br(big)/big - A(big)/(c*big))/lead - (1-r*r)*s1)/ (1+abs(s1)))
    worst['modBr'] = max(worst['modBr'], abs(abs(Br(z0)) - r**(d+a-e)))
for k, v in worst.items():
    print(f"{k:8s} worst deviation over 12 random cases: {mp.nstr(v, 3)}")
print("PASS" if all(v < mp.mpf(10)**(-9) for k, v in worst.items() if k not in ('poisson', 'inf', 's1')) and worst['poisson'] < mp.mpf(10)**(-6) and worst['inf'] < mp.mpf(10)**(-9) and worst['s1'] < mp.mpf(10)**(-9) else "FAIL")
