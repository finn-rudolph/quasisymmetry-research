# M20 NOTES

STATUS (15 Nov ~10:05): PAUSED by the orchestrator (usage window). Lane NOT finished; no result.md, no theorem.md yet.
Decision (rigidity / existence): NOT reached. Established so far: two normal forms with explicit Ricci tensors, the flow
form, the ADM split, the first hidden condition in closed form, M16's counts reproduced. No run is in progress.

## RESUME HERE
### Established (evidence level)
- Normal form I, coords (psi,chi,t) (Sec. 2), and II, coords (psi,F,chi) on U (Sec. 6): hand proof (Sec. 1-2, 6) +
  exact symbolic Ricci tensors (`nf_ricci.py` -> `runs/nf_ricci.pkl`, `nf2_ricci.py` -> `runs/nf2_ricci.pkl`).
  Ricci = 0 exactly on the translation seed chi = z + (x^2-y^2)/2 (`check_seed.py`). NOTE: the Cartesian frame
  relations printed in `runs/check_seed.txt` are left unsimplified by sympy (sqrt((x^2+y^2)^2) not reduced); they are
  zero for x, y > 0 by inspection, not by a clean machine "0".
- Flow form (Sec. 4): hand proof only (short; in Sec. 4), not machine-checked.
- ADM split (Sec. 5): exact symbolic (`nf_eqs.py`, `nf_split.py` -> `runs/nf_eqs.pkl`, `runs/nf_split.pkl`).
- First hidden condition L1, algebraic and linear in the strain (a,b) = (p_chi, mu_chi): exact symbolic identity
  d_chi tau1 = sum lam_i D K_i + sum nu_i K_i + L1/(2p) (`strain_sys.py` -> `runs/strain_sys.pkl`; K1, K2 = MIXED
  Einstein components G^chi_psi, G^chi_t; the upper components G^{chi t} are NOT pure Codazzi, first attempt failed for
  that reason).
- `check_slice.py` (exact symbolic, last run, output only on screen, not saved): tau1 = 2 F^3 p^3 [2 kappa_gamma - Lap N/N - c];
  tr K = -F_t/(2F^1.5); Gauss numerator = -2 F^2 p^3 [2 kappa - trK^2 + |K|^2]; c_b = monomial * Hess_gamma(F^-3/4)(e1,e2).
  The c_a check printed a NON-simplified residual: every term cancels in pairs once sqrt(F p) = sqrt(F) sqrt(p)
  (checked by hand, term by term), but there is no clean machine zero yet.
- Counts (Sec. 3 and 4): by hand; they reproduce dim Z_4 = 28 and M16's increments. Not machine-checked.
### Hand-derived, NOT yet machine-checked (do not cite as verified)
- d_chi k = (2 L_beta k)^o + E^o(gamma) + N |k|^2 gamma (trace-free part LINEAR in k; uses beta(log N) = -N trK).
- divdiv(f k) + (1/3)<k, Hess f> = 0, f = F^(-3/4) (consistent with the c_b check above).
- Strain is finite type on a slice given the background (Codazzi + L1: Pfaffian system with one real parameter, needs
  the trace-free Hessian of F^(-3/4) != 0). How this pivot relates to M21's pivots (W0, strain quadric, umbilic of the
  level surface, K_F) is NOT worked out.
### Ideas that turned out empty (do not repeat)
- "u-translation lies in the kernel of d(G-jets) on V_9" as a rigidity criterion: tautological (it is the statement
  u in V(B)); generic non-extension at stage 10 already follows from X12's certificate.
- Brute-force elimination in intrinsic variables: same nonlinear core as X13 / M21 (12 unknowns, 24 equations per 2-jet).
### Where the question stands for this lane
- With M21's finite-type CLAIM (exact mod p, levels 6-8), no Cartan-Kaehler freedom is expected at non-symmetric points
  of U: outcome (b) with arbitrary functions is not expected; (a) is equivalent to emptiness of a finite-dimensional
  variety (M21's nonlinear core). This lane has a precise reduction (c) in three equivalent forms, not a decision.
### Exact next steps (in this order)
1. Rerun `check_slice.py` with the square roots removed (substitute F = Fs^2, p = ps^2 or powsimp(force=True)) and save
   the output to `runs/check_slice.txt`; same clean-up for `check_seed.py`.
2. Machine-check the evolution formula for k against `pcc`, `mcc` in `runs/nf_split.pkl`.
3. Write `theorem.md`: Lemma 1 (normal forms I/II, converse, the (F,G,chi) version, what G != 0, W != 0, positivity add),
   Lemma 2 (flow form), Lemma 3 (ADM split, tau1, tower = M18's conditions), Lemma 4 (L1), Lemma 5 (counts).
4. Exact check not started: tangent dimension of the linearised normal-form system at the translation seed, expected
   4L+11 in intrinsic jets (= X15's 3L+14 minus 3 rotations plus L gauge coefficients of t0(psi)); base point
   (x,y) = (2,1), where cosh 2t0 = 5/4, sinh 2t0 = 3/4 make all Taylor coefficients rational.
5. Then `result.md` (status: reduction, no decision) and the final report.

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
