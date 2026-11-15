# M20 NOTES

STATUS (15 Nov 08:50): normal form found (Sec. 2): coords (psi, chi, t), g^-1 = [[p,0,mu p],[0,F,1],[mu p,1,*]], F = F(psi,t),
two unknown functions p, mu of 3 variables; Ricci computed symbolically (nf_ricci.py). Slice (level sets of chi) picture: Sec. 3.
Next: verify on symmetric seeds, derive tower in closed form, then decision attempt.

## 1. Reformulation (hand-checked, to be written as Lemma 1 in theorem.md)
Coordinates (F, G, chi) on U (W = det(grad F, grad G, grad chi) != 0). u = d/dchi. g^{chi chi} = F, g^{F chi} = G,
g^{G chi} = H. B = G d_F + H d_G + F d_chi, so [u, B] = H_chi d_G: [u,B] = 0 <=> H = H(F,G).
sqrt(det g_ij) = 1/|W|: div u = 0 <=> W_chi = 0. Delta chi = W [d_F(G/W) + d_G(H/W) + d_chi(F/W)].
Extra structure found:
- iota_u vol = dF ^ dG / W is closed and basic: area form mu on the orbit space N = {(F,G)}; B projects to
  Bbar = G d_F + H d_G, div_mu Bbar = 0 <=> Delta chi = 0. Stream function psi(F,G): psi_G = G/W, psi_F = -H/W.
  psi is the flux function and grad psi = u x B exactly (curl(B x u) = [u,B] = 0).
- So the 2-variable data is ONE free function psi(F,G) (W = G/psi_G, H = -G psi_F/psi_G); G != 0 <=> psi_G finite, != 0.
- Equivalent C6-type coordinates (psi, s, t): u = d_s, B = d_t, unit Jacobian, chi = s + Phi(psi,t), Phi_t = F(psi,t).
  g = 2 dchi dt - F dt^2 + h(dpsi, ds).
- Level sets Sigma_chi of chi (ADM picture): lapse N = F^(-1/2), shift beta = -(G d_F + H d_G)/F, comoving coordinates
  (F,G); area form sqrt(F)/|W| dF dG (same on every level set); mean curvature tr K = -G/(2 F^(3/2)) (harmonicity).
  The whole system = Gauss-Codazzi on one level set + "tr K stays -G/(2F^{3/2}) under the flow of u" (a tower of
  conditions d_chi^k). Symmetric <=> the level sets move rigidly.

## Plan
(a) symbolic check of Lemma 1 on exact symmetric seeds; (b) set up the flat-metric system in the frame and compute
its compatibility conditions (prolongation, exact arithmetic); (c) relate to M16's counts; (d) decide.

## 2. Normal form (simpler than (F,G,chi); valid wherever the witness u exists, no G != 0 needed)
u = (B + B x grad psi)/F with grad psi = u x B (psi flux function). Coordinates (psi, chi, t), t with B.grad t = 1,
u.grad t = 0: unit Jacobian, d_chi = u, d_t = B - F u = grad psi x grad chi, B = d_t + F d_chi.
Inverse metric: g^{psi psi} = p = |grad psi|^2, g^{psi chi} = 0, g^{chi chi} = F(psi,t), g^{chi t} = 1,
g^{psi t} = mu p, g^{tt} = mu^2 p + 1/F + 1/(F p)  (det = 1).
Orthonormal coframe: e1 = dpsi/sqrt(p), e2 = sqrt(p/F) (dchi - F dt + F mu dpsi), e3 = dchi/sqrt(F).
Residual gauge: t -> t + t0(psi), psi -> psi + c, chi -> chi + c. Symmetric <=> p_chi = mu_chi = 0.
(F,G,chi) is the same thing with (F, G = F_t) as coordinates on the orbit space instead of (psi,t) (needs U).
C6's variables: U = (1+p)/F, beta_C6 = -mu, alpha_C6 = F mu + Phi_psi.
Strain on the level set: h = d_chi gamma = sigma1 (e2^2 - e1^2) + 2 sigma2 e1 e2 with sigma1 = d_chi log p,
sigma2 = -p sqrt(F) d_chi mu.

## 3. Slice picture (level sets Sigma of chi; gamma = dpsi^2/p + p F (dt - mu dpsi)^2, det gamma = F in (psi,t))
N = F^-1/2, beta = -F^-1 d_t = N * grad psi (rotated), tr K = -F_t/(2 F^1.5), tr K dA = dpsi ^ dlog N.
K = K0 + k, K0 = -(1/2N) L_beta gamma, k = (1/2N) d_chi gamma (trace-free).
Evolution: d_chi gamma = 2 N k, d_chi k = (2 L_beta k)^o + E^o(gamma) + N |k|^2 gamma, E(gamma) = L_beta K0 + N K0 K0 - Hess N.
Constraints: Gauss, Codazzi (div k = A(gamma) := d trK - div K0), and tau_1: 2 kappa_gamma - N^-1 Lap_gamma N = c(psi,t)
 := F_t^2/F^3 - F_tt/(2F^2)   (the trace of the evolution equation; it contains NO chi-derivative).
Tower: tau_{j+1} = d_chi^j tau_1. tau_2 =: C_1:  N divdiv(h) + div(h grad N) = 0, equivalently (with Codazzi)
 <k, T> = -N^-1 div(N^3 A),  T = 2N Hess N + dN dN = (4/3) N^(1/2) Hess(N^(3/2));   divdiv(f k) + (1/3)<k, Hess f> = 0, f = F^(-3/4).
This is M18's Delta(u.grad F) / M21's strain form restricted to the level set.
COUNT (reproduces M16 exactly): weights w(gamma)=w(F)=0, w(k)=1, w(d)=1, weight w <-> level L = w+1. New unknowns at
weight w: 5w+3 (gamma 2(w+1), F w+1, k 2w), gauge 1; new equations 4(w-1) [tau_1, Gauss, Codazzi x2 at degree w-2] +
C(w-1,2) [tau_j, j>=2, at degree w-1-j]. Increment L+5-C(L-2,2); total at L=4: 42-4-13 = 25 = 28-3 rotations. OK.
So M16's C(L-2,2) genuine conditions at level L = Taylor coefficients of total degree L-4 in (psi,chi,t) of d_chi[E(gamma)],
E(gamma) = 2 kappa_gamma - N^-1 Lap_gamma N.
