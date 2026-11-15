# M20 NOTES

STATUS (15 Nov ~15:15, resumed session): theorem.md (Lemmas 1-7) and result.md written. Outcome: precise reduction (c) with
closed-form compatibility conditions; NO decision; the search for a real positivity / sign argument was negative
(result.md Sec. 4). All machine checks listed below pass.

## RESUME HERE (state after the resumed session)
### Done in the resumed session
- Clean machine checks (exact symbolic): `check_slice.py` (tau1 = 2F^3p^3[2 kappa - Lap N/N - c]; tr K; Gauss; L1 coefficient
  = 6 tau1 a + (16/3)F^(15/4)p^4 <d_chi gamma, Hess F^(-3/4)>; strain evolution holds modulo tau1), `verify_L1.py` (the L1
  identity; K1 = 4Fp^2 G^chi_psi, K2 = 4p^2 G^chi_t; c_0 = 8F^4p^4 div(N^3 A); Codazzi = div k - A), `check_seed.py`
  (Ricci, frame relations, flow form on the seed), `check_hessian.py` (first and second variation of E along hyperbolic
  geodesics; NOTE the correct weight is N^-1 div(N grad s), my first hand formula had N^-2 div(N^2 grad s), which is the
  form AFTER Codazzi is inserted).
- `flowjet.py`: jets of the flow form in jax (residual = Taylor coefficients of K; chunked Jacobian). Residual on the
  translation seed (psi0 = 1, exp(t0) = 2, G != 0) is 1e-13 through stage 11. Float64 ranks are reliable only to stage 6-7
  (monomial basis; singular values spread over 1e-10); exact ranks at stages >= 8 would need a mod-p or high-precision engine
  (not written).
- `x3_to_flow.py`: X3's certified NON-symmetric stage-9 jet converted to the chart (psi,t,chi) and checked against the
  flow form (float64, residual 2e-9 on all 165 equations; G0 = -0.021173 as in X3's certificate). `x3_kernels.py`: ranks at
  stages 4-6 as expected; beyond that float64 fails in this chart (p = 0.046 at X3's point).
- theorem.md Lemma 6 (deformations at fixed F = V(B)) and Lemma 7 (variations of E; second tower equation).
### Positivity search (negative): see result.md Sec. 4. Short list of what was tried
pivot discriminants; refined Kato identity |K^o|^2 = -(2/3)N^(1/2)(N^(3/2))_tt - Lap_{N gamma} N; convexity
d_chi h = a_c + (|h|^2/2) gamma and its orbit averages for closed u-orbits; second variation + Weitzenboeck ("square form");
strain energy transport along u* = 2B/F - u: (d_chi - 2 beta)|k|^2 = 4 div(beta)|k|^2 + 2<k, E^o> (hand only);
"jets of G(psi,F) determine (p,n)" (equivalent to rigidity, not easier); branches at infinity of the orbit closure
(C6's method; needs the explicit finite-type closure, not available); affine-image ansatz Y = R(chi) Z (forces rotations).
### If continued
1. A mod-p or Arb engine for `flowjet` (dual numbers; Kronecker substitution into flint polynomials) to get exact tangent
   dimensions at the seed for L = 8..11 (expected (3L+14) + L, X15) and reliable stage-9/10 data at non-symmetric points.
2. With it: sample M21's 9-dimensional family in intrinsic variables at well-conditioned points (p ~ 1), look at the
   reduced stage-10 obstruction in the gauge-fixed frame (rotation-invariant: K is a scalar) for any sign pattern.
3. The global (closed-orbit) identities as a route for the toroidal problem.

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

## 4. Flow form (cleanest statement; proved by hand, Sec. to be written in theorem.md)
Y(psi,t,chi) in R^3:   Y_t x Y_psi = Y_t + F(psi,t) Y_chi,   det(Y_psi, Y_chi, Y_t) = 1.
Then chi (as a function on R^3) is harmonic with grad chi = B := Y_t x Y_psi, |B|^2 = F, u := Y_chi is the witness.
Equivalently: evolution Y_chi = (Y_t x Y_psi - Y_t)/F with ONE scalar constraint K := |Y_t x Y_psi|^2 - F(psi,t) = 0 that
must be preserved; tower d_chi^j K = 0 on the initial surface Y_0(psi,t). d_chi K|_{K=0} = F_t/F + 2 sqrt(F) trK.
Symmetric: Y = exp(chi xi) Y_0. In (psi,s,t) with chi = s + Phi(psi,t), Phi_t = F:  X_t = grad(s + Phi(psi,t)), det DX = 1.
COUNT in this form: weight w <-> level w+1; unknowns at weight w: Y at degree w+1 (3(w+2)), F at degree w (w+1); equations
d_chi^j K at degree w-j, j = 0..w (C(w+2,2)); gauge t0(psi): 1 per weight. Stage 4: 45-3+10-20-4 = 28 = dim Z_4 (M16);
increments 4w+6-C(w+2,2) = 7, 5, 2, -2, -7 for w = 4..8 = M16's L+5-C(L-2,2), L = w+1.

## 5. ADM split of the normal-form Ricci equations (nf_split.py; exact symbolic)
- Ric_tt = 0, Ric_psi t = 0 solve for p_chichi (45 terms), mu_chichi (21 terms): evolution; (d_chi + (2/F) d_t) acts on the strain.
- Ric_psipsi reduced by these = tau1 (26 terms): NO chi-derivative at all (= 2 kappa_gamma - N^-1 Lap N - c).
- G^{chi chi}: Gauss, quadratic in the strain (a,b) = (p_chi, mu_chi), no cross term. G^chi_psi, G^chi_t (mixed): Codazzi K1, K2,
  linear in strain and its first slice derivatives.
- FIRST HIDDEN CONDITION, closed form (strain_sys.py): d_chi tau1 = F p^2 [D_psi K1 + mu D_t K1 + F mu D_t... ] + n1 K1 + n2 K2 + L1/(2p),
  L1 = c_a a + c_b b + c_0: ALGEBRAIC and linear in the strain.
  c_b = -2 F p^4 [2F(F_t p_psi - F_psi p_t) - 4 F p (mu F_tt + F_psi t) + 9 F_t p (mu F_t + F_psi)]   (6 terms),
  c_a = 6 tau1 + (first order in p, mu), c_0: 52 terms, third order in (p, mu).   (c_a, c_b) <-> trace-free Hessian of F^(-3/4) on the level set.
- Natural strain-carrying variables: Pi = B(p), Omega = F_psi + B(F mu) (B = d_t + F d_chi); frame (u, B, nu = d_psi + mu d_t):
  [u,B] = 0, [u,nu] = b (B - F u), [B,nu] = B(mu) B - Omega u;  u(nu F) = b G: G != 0 enters here.
## 6. Normal form II (U only): coordinates (psi, F, chi), free function G(psi,F), unknowns p, n = grad psi.grad F/p:
g = dpsi^2/p + dchi^2/F + (p/F)(dchi - (F/G)(dF - n dpsi))^2;  g^-1 = [[p, pn, 0],[pn, p n^2 + G^2(1+p)/(F p), G],[0, G, F]], det g^-1 = G^2.
Gauge-free. Ricci: 60-117 terms (nf2_ricci.py). c_b = 0 <=> n (9G - 4 F G_F) p = 2F (2 p G_psi - G p_psi).
