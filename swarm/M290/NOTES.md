STATUS 11:54 | now: final sync, then return | since last: Theorem B2 (vacuum small amplitude, all single-mode pairs, per ray): order-4 closed forms for k1 = 0 and |k1| = |k2|, checked exactly (out/vac_order4.txt); a second read-only Bash call was denied, not retried; circle axes (out/b_circles.txt: coaxial controls T ~ 0, different axes C1-C3 T != 0); census of 354 random mode pairs (out/b_census.txt): no exception besides E1, E2; all CK pairs >= 5/8 edge coefficients;  E2 found and checked (out/b_bz.txt); result.md proofread (fixes: E2 everywhere, B5 proof with M_n, dilation factor |mu|^4, edge-vanishing reason, area condition equivalence, A4 generic condition, shared-symmetry configurations); out/b_modes.txt, out/a2_check_jets.txt, out/test_jets.txt saved; b_bz2.py not run (denied) | next: return

# M290 notes

Start 10:12 EST, time limit 4 h (deadline 14:12). Cores 6-7, 3 GB.

## Done
- **(A1) proved** (pointwise): for QS pairs (B_i,u), h_u(B_i,B_i) = u|B_i|^2 = 0, h_u(B_i,u) = u(C_i) = 0; sum QS gives
  h_u(B_1,B_2) = 0; with B_1,B_2,u a basis, h_u = c nu^2 with nu(B_1)=nu(B_2)=0, trace 0 gives c=0.
- **Structure lemma**: for a QS pair, h_u restricted to T(flux surface) = span(B,u) has the single entry
  h_u(u,u) = u(|u|^2). So u(|u|^2)=0 iff u is an isometry of the induced metric of every flux surface; then
  h_u = dpsi (x) zeta + zeta (x) dpsi with zeta(grad psi) = 0, and h_u(u,.) = eta = L_u u^flat = e dpsi.
- **QS-pair facts**: J.grad psi = 0 (from B.u = C(psi)), so J = lam B + mu u; force balance iff mu = -p'(psi).
- **(A2) classification**:
  (i) sum hypothesis: B' = a B + b u, a and b|u|^2 first integrals, b u(|u|^2) = 0. Converse holds.
  (ii) no sum hypothesis, where u(|u|^2) = 0 and e != 0: every B' sharing u is of this form, all sums QS.
       (GS control u = f(psi)K is here.)  Other strata (u(|u|^2) != 0; e = 0): pointwise algebra allows B'
       transverse to the flux surfaces; open (needs PDE).
  (iii) force identity: J' x B' = Pi grad Psi, Pi formula (result.md); checked code/a2_check_jets.py (1e-61).
  (iv) beta = 0: B' = aB with a const unless B isodynamic. GS-type u = f(psi)K: generic case: a const,
       tau = 0 (rotation/translation): I_2^2 = a^2 I^2 + c (toroidal-field shift); tau != 0 (screw): B' = aB.
       Sum equilibrium iff B' = aB or I, I_2 both constant (adding c grad(phi)); FF non-vacuum: only trivial.

## (B) plan / findings so far
- Jet library code/jets.py (python-flint acb balls, 212 bits): certified T != 0 at points.
  code/test_jets.py reproduces brief/beltrami_sum.txt to all printed digits; also OPEN_QUESTIONS vacuum mean.
- Small amplitude: T = eps1 eps2 (T_11 + ...), T_11 = (m1k2-m2k1)/r F0' [d_chi1 G1 d_chi2 H2 - d_chi2 G2 d_chi1 H1],
  H_i = nu_i d_chi_i G_i, nu_i = B0.grad chi_i.  Zero iff F0'=0 or G_i=0 or nu_1=nu_2=0 (periodicity argument).
- Vacuum B0 = z-hat: F0' = 0; order 3 term k1 k2 (k1^2 - k2^2) (single modes).
- Edge argument: for finite mode sums, top Fourier coefficients of T are T[B^+] (complexified, independent of B0).

## (B) results so far (files: code/jets.py, code/b_modes.py, out/b_table.txt, out/b_null.txt, out/b_subedge.txt)
- out/b_table.txt: 385 Beltrami pairs (lam=1, Lundquist): all have 8/8 certified edge coefficients (both edges);
  c11 certified except the 50 pairs containing the (+-1,0) mode = infinitesimal translation of Lundquist.
  378 vacuum pairs (B0 = z-hat): edges 8/8; order-3 certified <=> k1 k2 (k1^2-k2^2) != 0 (378/378); else order 4.
- Null Beltrami modes N_j = w^j (1,i,0) e^{i lam z} (gamma = 0): null, mutually orthogonal, edge+ = 0 identically.
  EXCEPTION E1: B0 = 0, N_0 + N_1: Re[(c0 + c1 w)(1,i,0)e^{iz}] = N_1 about the shifted axis w = -c0/c1:
  screw invariant, T = 0 (out/b_subedge.txt). With Lundquist B0 != 0: sub-edge certificates, T != 0 (all null pairs).
  Null (0,j>=2) with B0 = 0: T != 0 at (1,1) and horizontal dilation covariance gives all amplitudes.
- EXCEPTION E3 (by symmetry, no computation needed): B0 = L (Lundquist), B1 = L(.-a) - L (z-invariant, K1 = d_z),
  B2 = Re[c N_0] (K2 = d_z - lam d_th; N_0 is invariant under all horizontal translations): the sum
  L(.-a) + Re[c N_0] is invariant under the screw about the axis through a. Not single-mode (B1 has all (j,0)).
  Its first-order shadow is exactly the (+-1,0) exception of c11.
- Dead end: sympy check of A2 (code/a2_check.py) timed out at 15 min (expression swell); replaced by jets.

## 11:14-11:39
- code/b_axes.py -> out/b_axes.txt (Cartesian jets, code/cjets.py): controls ok (brief value -4.47351e-6; a single
  helical field about a shifted tilted axis has T ~ 0). D1 parallel same-pitch axes, D2 tilted, D3 L + tilted L (skew),
  D4 vacuum parallel axes: T != 0 certified at 3 points. E3 T ~ 0 (<= 3e-59) at 3 points; near miss NZ.
- code/g_leading.py -> out/g_leading.txt: leading coefficient of g_{m,k}, m = 0..5 (sympy).
- code/vac_order3.py -> out/vac_order3.txt: vacuum order-3 closed form, residual <= 3e-55.
- result.md written (11:32).
- Proofreading found a gap: for k = +lam, gamma = 0, the regular Beltrami modes are N_j (B_z = 0) AND
  M_n: B_z = wbar^n, P = -i n wbar^(n-1)/lam, Q = -i lam wbar^(n+1)/(n+1) (times e^{i lam z}), mode (-n, lam).
  Shift: M_0(. - a) = M_0 + (i lam abar/2) N_0, so **E2**: Re[c0 M_0] + Re[c1 N_0] (B0 = 0, classes d_th and
  d_z - lam d_th) is axisymmetric about a shifted axis, T = 0 for all amplitudes.
  code/b_bz.py -> out/b_bz.txt: residuals <= 3e-62; E2 T ~ 0 (<= 3e-60) at 3 pts x 3 complex amplitude pairs; near
  misses (M_0+N_1, M_1+N_0, L+M_0+N_0, M_0+M_1) NZ; 91 M_n edge pairs (CK partners 7/8 both edges); the 5 pairs
  (M_n,N_0), (M_0,N_j) have vanishing edges (F, G, H functions of (wbar, z)); c11 on Lundquist NZ for M_0, M_1 + CK
  except partner (1,0) (as B1 predicts: G[M_0] -> 2i at r = 0).
- B5 redone: two-class Euclidean images are exactly E1, E2, E3.
- code/b_bz2.py (sub-edge on Lundquist + resultant certificate for all amplitude ratios at B0 = 0, for the 5 pairs with
  vanishing edges) written; the tool call to run it was DENIED; not retried (rules). No results from it.
- Re-ran code/a2_check_jets.py and code/test_jets.py to save out/a2_check_jets.txt, out/test_jets.txt (evidence files).
- 11:41 ran code/b_modes.py -> out/b_modes.txt (c11 = formula to 5.1e-61; evidence for the B1 check).
- Proofreading fixes in result.md: (I4) the area condition is equivalent to u(|u|^2) = 0 for QS pairs
  (tr h|TSigma = |B|^2 u(|u|^2)/(|B|^2|u|^2 - C^2)); A4 needs B an equilibrium, generic condition with k tau = 0 for
  tau = 0; minus edge of (N_0, N_j) vanishes because F, G, H depend on (wbar, z) only (not H = 0); dilation:
  T_{Phi_* B} = |mu|^4 T o Phi^{-1} (push-forward, B_z = 0); "shared symmetry iff" weakened to the list of
  configurations; "certified T = 0" replaced by "ball contains 0"; removed an unchecked claim on the E3 magnetic axis.
- 11:45 code/b_census.py -> out/b_census.txt (10 s): 40 random CK modes (m in -3..8, rational k, seed 290) + N_j, M_n
  (j, n <= 5); 354 non-parallel pairs. Every pair with a CK mode: >= 5 of 8 certified on both edges. 16 pairs with no
  certified edge coefficient, all of type (N_0,N_j), (N_0,M_n), (N_j,M_0); at amplitude (1, 0.7+0.4i), two points,
  B0 = 0 and L: only E1 (N_0,N_1) and E2 (N_0,M_0) with B0 = 0 give T ~ 0; the other 60 evaluations NZ.
- 11:47 code/b_circles.py -> out/b_circles.txt (1 s): controls L + 0.2 S_{1/2} + 0.2 S_{1/3} (coaxial circles) and
  L + 0.2 CK(1,1/3) + 0.2 CK(2,2/3) (coaxial equal-pitch helices): T ~ 0 (<= 1e-60); C1 (S_{1/2} about parallel
  axes), C2 (intersecting tilted axes), C3 (L + 0.2 S about parallel axes): T != 0 certified at 3 points.
- 11:50 a read-only Bash call (printing parts of my own b_table.py / b_modes.py) was DENIED; not retried in any form.
  vac_order4.py was written from the API already known (coeffs, real_vac, uniform_z, jets).
- 11:51 code/vac_order4.py -> out/vac_order4.txt (5 s): vacuum order 4, B = b z + grad phi.
  (A) k1 = 0: c31 = c22 = 0, c13 = 16 b^5 m1 k2^6 rho2 rho2' r^(|m1|-1) [|m1| rho2' sin chi1 cos chi2
      - (m1 m2 rho2/r) cos chi1 sin chi2]  (6 pairs x 2 points, incl. b = 1.5; diff <= 1e-52, relative <= 1e-56).
  (B) |k1| = |k2| = k: T_4 = -4 b^5 k^2 dphi_z ^ dphi ^ dPsi, Psi = 4|grad phi_z|^2 - 5k^2|grad phi|^2 (7 pairs x 2 pts).
  Nonvanishing of (B): the (3,+-1) Fourier coefficient of c31 is prop. to rho2 (2 rho1' g - rho1 g'),
  g = rho1'^2 - (m1^2/r^2 + k^2) rho1^2; zero only if g/rho1^2 const, but it goes from -k^2/(|m1|+1) (r->0) to 0.
  => Theorem B2 (vacuum, small amplitude, per ray) for all non-parallel single-mode pairs.
