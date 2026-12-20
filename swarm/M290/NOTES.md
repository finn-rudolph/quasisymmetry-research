STATUS 11:14 | now: (B) different axes (Cartesian jets), then (C) and write-up | since last: (B) small-amplitude theorem (Beltrami) proved; vacuum order 3 formula matches 378/378; edge certificates for 385 Beltrami + 378 vacuum pairs; EXCEPTION found: shifted null mode (B0=0, null j=0 + j=1) and Lundquist translate + null_0 | next: Cartesian jets for non-coaxial summands; (C); result.md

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
