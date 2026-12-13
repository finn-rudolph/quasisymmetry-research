"""Exact (sympy) checks of the expansions used in Theorem B''' (M183 result.md section 3.2).

Setting: a(u,chi) = mu(u) * Sigma,  Sigma = A(chi + K(u)) + A(chi - K(u)),  Liouville:  Laplace log a = -2 a, i.e.
    L := (log mu)'' Sigma^2 + Sigma Laplace(Sigma) - |grad Sigma|^2 + 2 mu Sigma^3 = 0.
At fixed u write kap = K'(u), kap1 = K''(u), m2 = (log mu)''(u).

(1) Labels -Xm < -de < de < Xp (torus 2, torus 1, torus 1, torus 2): the divided-difference weights lam_i and the
    ratios  c+ = lam(de)/lam(Xp),  c- = lam(-de)/lam(-Xm),  c+' = lam(de)/lam(-Xm),  c-' = lam(-de)/lam(Xp).
(2) Pole of general order p of a single translate:  a = mu c (chi + k(u))^(-p):
    a Laplace a - |grad a|^2 = mu^2 c^2 p (1 + k'^2) (chi+k)^(-2p-2)   (mu constant; mu' only adds lower orders).
(3) Pole of A(chi + K) (t = chi + K - chi_*):  A_+ = -Lam0/t^2 + r/t + ...,  A_- regular,  mu = (1+kap^2)/Lam0:
    coefficient of t^-6 in L is 0 and of t^-5 is  2 (1+kap^2) Lam0 r - 2 kap1 Lam0^2.
(4) Pole of A(chi - K):  coefficient of t^-5 is  2 (1+kap^2) Lam0 r + 2 kap1 Lam0^2.
(5) mu, kap constant, a = A1(xi) + A2(eta), xi = chi + kap u, eta = chi - kap u:
    Liouville expression  N := a Laplace a - |grad a|^2 + 2 a^3
      = (1+kap^2)(A1+A2)(A1''+A2'') - (1+kap^2)(A1'^2+A2'^2) - 2(1-kap^2) A1' A2' + 2 (A1+A2)^3,
    d_xi d_eta N = (1+kap^2)(A1' A2''' + A2' A1''') - 2(1-kap^2) A1'' A2'' + 12 (A1+A2) A1' A2',
    and  d_xi d_eta [ d_xi d_eta N / (A1' A2') ] = -2 (1-kap^2) (A1''/A1')' (A2''/A2')'.
(6) Symmetric quadratic: q(+-de) = v+-, q(+-X) = w+-  =>  leading coefficient (w+ + w- - v+ - v-)/(2 (X^2 - de^2)).
"""
import sympy as sp
ok = True
def rep(name, cond):
    global ok
    cond = bool(cond); ok &= cond
    print(f"{name}: {'PASS' if cond else 'FAIL'}")

# (1)
de, Xp, Xm = sp.symbols('de Xp Xm', positive=True)
pts = [-Xm, -de, de, Xp]
lam = [1/sp.prod([pts[i]-pts[l] for l in range(4) if l != i]) for i in range(4)]
c1 = sp.simplify(lam[2]/lam[3] + (Xp+Xm)*(Xp+de)/(2*de*(Xm+de))) == 0
c1 &= sp.simplify(lam[1]/lam[0] + (Xp+Xm)*(Xm+de)/(2*de*(Xp+de))) == 0
c1 &= sp.simplify(lam[2]/lam[0] - (Xp+Xm)*(Xm-de)/(2*de*(Xp-de))) == 0
c1 &= sp.simplify(lam[1]/lam[3] - (Xp+Xm)*(Xp-de)/(2*de*(Xm-de))) == 0
c1 &= sp.simplify((-lam[2]/lam[1]).subs(Xm, Xp) - 1) == 0
rep("(1) divided-difference weights and their ratios", c1)

# (2)
u, chi, p, c, mu = sp.symbols('u chi p c mu')
k = sp.Function('k')(u)
a = mu*c*(chi+k)**(-p)
expr = a*(sp.diff(a, u, 2) + sp.diff(a, chi, 2)) - sp.diff(a, u)**2 - sp.diff(a, chi)**2
lead = mu**2*c**2*p*(1+sp.diff(k, u)**2)*(chi+k)**(-2*p-2)
rest = sp.simplify((expr - lead)*(chi+k)**(2*p+1))      # remaining term is of order (chi+k)^(-2p-1)
rep("(2) leading pole coefficient for order p", sp.simplify(rest + mu**2*c**2*p*sp.diff(k, u, 2)) == 0)

# (3), (4)
t, Lam0, r, kap, kap1, m2 = sp.symbols('t Lam0 r kap kap1 m2')
al = sp.symbols('al0:4'); bb = sp.symbols('b0:4')
sing = -Lam0/t**2 + r/t + sum(al[i]*t**i for i in range(4))
regu = sum(bb[i]*t**i for i in range(4))
muv = (1+kap**2)/Lam0
def Lexpr(Ap, Am):
    S = Ap + Am
    Sx = sp.diff(Ap, t) + sp.diff(Am, t); Sxx = sp.diff(Ap, t, 2) + sp.diff(Am, t, 2)
    Su = kap*(sp.diff(Ap, t) - sp.diff(Am, t))
    Suu = kap1*(sp.diff(Ap, t) - sp.diff(Am, t)) + kap**2*(sp.diff(Ap, t, 2) + sp.diff(Am, t, 2))
    return sp.expand(m2*S**2 + S*(Suu + Sxx) - Su**2 - Sx**2 + 2*muv*S**3)
L3 = Lexpr(sing, regu)
rep("(3) pole of A(chi+K): t^-6 -> 0, t^-5 -> 2(1+kap^2) Lam0 r - 2 kap1 Lam0^2",
    sp.simplify(L3.coeff(t, -6)) == 0 and sp.simplify(L3.coeff(t, -5) - (2*(1+kap**2)*Lam0*r - 2*kap1*Lam0**2)) == 0)
L4 = Lexpr(regu, sing)
rep("(4) pole of A(chi-K): t^-6 -> 0, t^-5 -> 2(1+kap^2) Lam0 r + 2 kap1 Lam0^2",
    sp.simplify(L4.coeff(t, -6)) == 0 and sp.simplify(L4.coeff(t, -5) - (2*(1+kap**2)*Lam0*r + 2*kap1*Lam0**2)) == 0)

# (5)
xi, eta = sp.symbols('xi eta')
A1 = sp.Function('A1')(xi); A2 = sp.Function('A2')(eta)
uu, ch = sp.symbols('uu ch')
av = (A1 + A2)
# derivatives in (u, chi):  d_chi = d_xi + d_eta,  d_u = kap (d_xi - d_eta)
dch = lambda f: sp.diff(f, xi) + sp.diff(f, eta)
du_ = lambda f: kap*(sp.diff(f, xi) - sp.diff(f, eta))
N = sp.expand(av*(du_(du_(av)) + dch(dch(av))) - du_(av)**2 - dch(av)**2 + 2*av**3)
Nform = (1+kap**2)*(A1+A2)*(sp.diff(A1, xi, 2)+sp.diff(A2, eta, 2)) - (1+kap**2)*(sp.diff(A1, xi)**2+sp.diff(A2, eta)**2) \
        - 2*(1-kap**2)*sp.diff(A1, xi)*sp.diff(A2, eta) + 2*(A1+A2)**3
c5 = sp.simplify(N - sp.expand(Nform)) == 0
N2 = sp.diff(N, xi, eta)
N2form = (1+kap**2)*(sp.diff(A1, xi)*sp.diff(A2, eta, 3) + sp.diff(A2, eta)*sp.diff(A1, xi, 3)) \
         - 2*(1-kap**2)*sp.diff(A1, xi, 2)*sp.diff(A2, eta, 2) + 12*(A1+A2)*sp.diff(A1, xi)*sp.diff(A2, eta)
c5 &= sp.simplify(N2 - sp.expand(N2form)) == 0
N4 = sp.diff(N2form/(sp.diff(A1, xi)*sp.diff(A2, eta)), xi, eta)
N4form = -2*(1-kap**2)*sp.diff(sp.diff(A1, xi, 2)/sp.diff(A1, xi), xi)*sp.diff(sp.diff(A2, eta, 2)/sp.diff(A2, eta), eta)
c5 &= sp.simplify(N4 - N4form) == 0
rep("(5) separated form: N, d_xi d_eta N, and the second mixed derivative", c5)

# (6)
aq, Pq, Rq, X = sp.symbols('aq Pq Rq X')
q = lambda s: aq*s**2 + 2*Pq*s + Rq
rep("(6) leading coefficient of a quadratic from two symmetric pairs",
    sp.simplify((q(X)+q(-X)-q(de)-q(-de))/(2*(X**2-de**2)) - aq) == 0)
print("PASS" if ok else "FAIL")
