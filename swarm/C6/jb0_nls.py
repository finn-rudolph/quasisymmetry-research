"""J.B = 0 (C = D = 0), one flux surface, general branch.  Arclength l on B-lines, r = |u|, rho = ln r, R = r^2,
w = II(e_s,e_l) (torsion of the B-lines), profile: lam = n/(2 sqrt b) (line curvature = lam*r), sig = b^(-1/2),
kap1 = n_psi - beta n_t - 2 beta_t n + n(n-P)/b.  Surface metric r^2 ds^2 + dl^2, II = (r^2 h, r w, lam r).
Checks (symbolic): from Gauss, Codazzi a/b and Q (NOTES R6):
  (I)  rho_s = (w_l + 2 rho_l w)/lam            (II') w_s = d_l[(w^2 - rho_ll - rho_l^2)/lam] - lam R rho_l
  (Q)  (2 lam/sig) alpha_s = [8 w^2 - 4 rho_ll - 4 s1 rho_l + 2 sig_ll/sig]/R - kap1,   alpha_l = 2 sig w / R
  K0 := d_l(alpha_s) - d_s(alpha_l) = 0  <=>  d_l[ mu (w^2 + rho_l^2 - s1 rho_l) + mu lam^2 R/4 ] = kt R + ct
  Jacobian form:  d(y,alpha)/d(s,l) = sig/(lam R) * [ (lam1/2 + s1) Zh + (kap1 - lam^2) R_l/4 + k2 R + c2 ]."""
import sympy as sp
s, l = sp.symbols('s l')
rho = sp.Function('rho')(s, l); w = sp.Function('w')(s, l)
lam = sp.Function('lam')(l); sig = sp.Function('sig')(l); kap1 = sp.Function('kap1')(l)
r = sp.exp(rho); R = r**2; d = sp.diff
# Gauss -> h ; Codazzi a -> rho_s ; Codazzi b -> w_s   (orthogonal metric r^2 ds^2 + dl^2)
K = -d(r, l, 2) / r
h = (w**2 + K) / (lam * r)                        # II_ss = r^2 h,  det II / det I = h lam r - w^2 = K
rho_s = (r * d(w, l) + 2 * d(r, l) * w) / (lam * r)       # lam r_s = r w_l + 2 r_l w
w_s = d(r * h, l) - lam * r * d(r, l)
print('(I)  ok:', sp.simplify(rho_s - (d(w, l) + 2 * d(rho, l) * w) / lam) == 0)
print("(II') ok:", sp.simplify(w_s - (d((w**2 - d(rho, l, 2) - d(rho, l)**2) / lam, l) - lam * R * d(rho, l))) == 0)
# Q in arclength form: n alpha_s = 2 lam h / r + 6 w^2/R + (2 /(sig r)) (sig/r)_ll - kap1,  n = 2 lam / sig
n = 2 * lam / sig
al_s = (2 * lam * h / r + 6 * w**2 / R + 2 / (sig * r) * d(sig / r, l, 2) - kap1) / n
s1 = d(sig, l) / sig; lam1 = d(lam, l) / lam
print('(Q)  ok:', sp.simplify(al_s * n - ((8 * w**2 - 4 * d(rho, l, 2) - 4 * s1 * d(rho, l) + 2 * d(sig, l, 2) / sig) / R - kap1)) == 0)
al_l = 2 * sig * w / R
sub_s = lambda e: e.subs({sp.Derivative(rho, s): rho_s, sp.Derivative(w, s): w_s}).doit()
K0 = d(al_s, l) - sub_s(d(al_l, s))
mu = sig / sp.sqrt(lam)
Zh = w**2 + d(rho, l)**2 - s1 * d(rho, l)
k = (d(kap1, l) + (s1 - lam1) * kap1) / 4
c0 = -(s1 - lam1) * (d(s1, l) + s1**2) / 2 - d(d(s1, l) + s1**2, l) / 2
hand = 2 * d(mu * Zh, l) / mu + lam**2 * d(R, l) / 2 - k * R - c0     # = 0 is the hand form of K0
ratio = sp.simplify(K0 / hand)
print('K0 / hand-form =', ratio, '  [free of rho,w:', not (ratio.has(rho) or ratio.has(w)), ']')
J = sub_s(rho_s * al_l - (d(rho, l) - s1 / 2) * al_s)
k2 = k / 2 - s1 * kap1 / 4
c2 = sp.Function('c2')(l)
Jhand = sig / (lam * R) * ((lam1 / 2 + s1) * Zh + (kap1 - lam**2) * d(R, l) / 4 + k2 * R)
rest = sp.simplify((J - Jhand) * lam * R / sig)
# J - Jhand should equal (sig/(lam R)) * [ c2(l) + (multiple of K0) ]: remove the K0 multiple (w w_l term)
wl = sp.solve(hand, sp.Derivative(w, l))[0]
rest2 = sp.simplify(rest.subs(sp.Derivative(w, l), wl))
print('Jacobian form on K0: (lam R/sig) J - [(lam1/2+s1) Zh + (kap1-lam^2) R_l/4 + k2 R] =', sp.factor(rest2), ' [profile only:', not (rest2.has(rho) or rest2.has(w)), ']')
