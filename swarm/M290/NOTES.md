STATUS 11:39 | now: result.md written; proofreading and strengthening (B) | since last: different axes D1-D4 T!=0 (exact); g_leading formula; vacuum order-3 closed form exact; THIRD EXCEPTION E2 (B0=0, Re M_0 + Re N_0 = axisymmetric M_0 about a shifted axis; M_n = gamma=0 modes with B_z != 0, missed before), B1 proof and B5 extended to M_n; 91 M_n edge pairs; b_bz2.py (amplitude-free certificates) NOT run: tool call denied, not retried | next: proofread result.md; sync; return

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
