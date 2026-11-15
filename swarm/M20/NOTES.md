# M20 NOTES

STATUS (15 Nov, start): reading done; reformulation checked by hand (see Sec. 1); starting the formal analysis.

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
