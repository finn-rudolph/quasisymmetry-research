# M18 NOTES (vacuum class (b), stage 10 on the rank-two stratum U: exact / structural route)

Status (15 Nov ~00:20, FINISHED, see result.md): Lemmas 1-3 proved (theorem.md); Proposition 4 = certified non-symmetric rank-two stage-10 jet
at G = 0 (stellarator-symmetric). Stage 10 on U still undecided. Stellarator family: no branch into U, stage-11
obstruction > 0 in the rank-two interior (float). result.md drafted.

## Setting
Witness system (M16, accepted): Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1. Levels chi_k -> k,
u_{k-1} -> k; stage L = levels <= L. Tools: import swarm/M16/vj.py (exact mod p Stage/Jacobian).

## Observations (by hand, to be checked)
- Stellarator symmetry I = rotation by pi about a line l: chi o I = -chi, I_* u = -u (u = e/W, e = grad F x grad G,
  F even, G odd, W even). So at points of l: G = B.grad F = 0. Points of the symmetry line are NOT in
  U = {dF^dG != 0, G != 0}; they lie in {G = 0} (dF in the +1, dG in the -1 eigenspace, so dF^dG != 0 generically).
- Logical gap: a finite-stage statement at points of l gives S_u = 0 (to some order) only ON l; it does not by
  itself give u Killing on an open set. Needs either an all-orders statement or nonexistence of invariant jets.

## R1 results (exact mod p = 67108859; scripts in swarm/M18, logs in runs/)
- inv_counts.py (CLAIM, exact ranks at random invariant data, two seeds): involution-invariant (stellarator-
  symmetric, I = rot(pi) about x-axis, chi odd, u anti-invariant) symbol kernels 3,4,4,5,5,6,6,7,7,8,8 (L=1..11),
  genuine conditions 0,0,0,0,2,2,6,6,12,12,20, transfer ranks (L=4..11) 0,2,2,3,3,4,4,5, junk 3 per level for
  L>=5, residual gauge 3 (rotation about the axis, 2 scalings). Count: invariant stage 10 = 12 conditions on a
  13-dim quotient (1 spare: NOT overdetermined), stage 11 = 20 on 9 (overdetermined by 11). Generic system
  reproduced (M16). => the stellarator reduction does not make stage 10 decisive; it moves the decision to
  stage 11 at symmetry points, which are in {G = 0}, outside U anyway.
- phi_lemma.py: LEMMA 1 (theorem.md): the genuine level-L conditions on Z_{L-1} are exactly the degree-(L-4)
  coefficients of Phi = Delta(u.grad F) (F = |grad chi|^2). Stage 10 = [Delta(u.grad F)]_6 = 0 on Z_9: a cubic
  polynomial map of the stage-9 jet, no projector, no level-10 unknowns. Proof complete (uses X12's symbol lemma
  + integer rank check at B0 = e_z for L <= 10). Transfer T_L read off from Phi (Remark 2).

## R2 results
- transfer_sym.py (exact symbolic, X3 normal form; log runs/transfer_sym.txt, runs/transfer_sym_n8.txt): symbol kernel
  K_n = stream (chi=0, u=(psi_y,-psi_x,0), psi(x,y) deg n; n+1 dims) + A (chi=f(x,y) 2D-harmonic, u=(a z f_xx, a z f_xy,
  -a f_x); 2) + B (chi=g harmonic with (u0.grad)g=0, u=0; 2) [checked n=5..9]. Transfer T_{n+1} (from Lemma 1):
  stream part = 2(H13 d_y - H23 d_x) Delta psi, rank n-2 onto P_{n-3}(x,y) when (H13,H23) != 0; A part has ZERO
  component modulo P_{n-3}(x,y); B part is linear in the strain (s,t), independent of h_ij and w, and its Gram
  determinant = (positive poly in a) a^8 ((a^2+2)^2 s^2 + 4(a^2+1) t^2)^2 (n=5,6,7,8 symbolic; ranks n=9).
  => over R: rank T = L-1 iff a != 0, (H13,H23) != 0 and S_u(0) != 0; = L-3 iff S_u(0) = 0 (symmetric seeds).
  Junk (5) = 2D-harmonic psi (2) + Delta psi = phi(H13 x + H23 y) (1) + A corrected by stream (2).
- No discrete-symmetry coincidence on U: if an isometry sigma != id fixes 0 and the jet (chi o sigma = eps chi,
  sigma_* u = eps u), then eps = -1 gives G(0) = 0, eps = +1 puts B0, grad F, grad G in the fixed space of
  d sigma, so W = det(grad F, grad G, B)(0) = 0 or dF^dG = 0. Either way the point is not in U. (proof: NOTES/theorem)
- inv_cont.py (float continuation on the invariant subspace, apolar Gauss-Newton + homotopy):
  * without guard (seed 1): drifts to rank one (|dF x dG| 1.18 -> 0) at stage 9 (dim 26, then 47 at stage 10).
  * with |dF x dG|^2(0) fixed (M18_FIXCROSS=1, seed 1): stages 4..10 converge, residual 1.4e-15 on ALL rows (anti-
    invariant rows exactly 0), sigma = |S_u(0)|/|grad u(0)| = .27, G0 = 0, |dF x dG| = 1.18. inv_spectrum.py:
    dim T Z_inv = 16,19,23,23,24,19,15 (L=4..10) = the invariant count; stage-10 gap 1e-9 | 8e-17 (clean).
    Projections of T Z_inv_10 onto levels<=K: [3,4,4,4,4,4,4,4,7,15]: mod gauge a 1-parameter family moving the
    2-jet; stage 9: [3,7,9,9,9,9,9,12,19] (same structure as M16's generic jets). Jets: runs/inv_s1_L*.npy.
  => CLAIM (numerical, clean ranks): non-symmetric, rank-two, stellarator-symmetric vacuum witness jets exist through
    stage 10, at G = 0 (outside U). Stage-10 overdetermination is beaten on the invariant locus.
- inv_branch.py (float, clean gaps) at X9 = stage-9 truncation of the invariant stage-10 jet (runs/inv_s1_L10.npy):
  full Z_9 smooth there with the GENERIC dimension 33 (gap 6.4e-9|1.4e-15): the invariant jets lie on M16's generic
  component. dPhi_6 is equivariant: invariant block 12 conditions on 19 tangent dims, rank 12 (kernel 7 = family 1
  + inv gauge 3 + inv junk 3); anti-invariant block 16 conditions on 14 dims, rank 10, kernel 4 (= rotations about
  y,z + 2 anti-invariant junk), gap 3.1e-4|2.4e-14. => the stage-10 zero set near the family is exactly its
  gauge/junk orbit (Zariski tangent dim 11 = orbit dim, so locally irreducible and smooth); G(0) = 0 on all of it:
  NO stage-10 jets on U near the stellarator family (CLAIM, float). Any proof that stage 10 forces symmetry must
  use G != 0 (dF^dG != 0 and sigma != 0 are not enough).
- mp_refine.py (exact-rational assembly of the bilinear system, mpmath 60 digits, float pseudo-inverse chord):
  the invariant stage-10 jet refines geometrically (1e-15 -> 1e-22 -> ... -> 2e-58 max raw residual over ALL 980 rows)
  with total change 1.7e-12; sigma .2729, G0 = 0, |dF x dG| 1.1800. runs/inv_s1_L10_mp60.json. Strong numerical
  evidence of a true zero (not an interval certificate).
- Lemma 2 (theorem.md) proved for all n >= 5 by hand (T(B) = 4 sym(U):grad grad d_z g; zeta^n computation).
- Lemma 3 (theorem.md): no isometry fixes a point of U (so no discrete-symmetry coincidences on U).
- Stage 11 for invariant jets (count: 20 conditions on a 9-dim quotient, overdetermined by 11):
  * inv_cont.py to L=11 (runs/inv_cont_s1_L11.txt): "converges" to raw 9.6e-10 only by shrinking |X_2| .78 -> .26
    (M16's root-at-infinity pattern); in the fair normalisation the residual is ~1e-4. Not a stage-11 jet.
  * trace_inv.py (gauge B0 = e_z, |X_2| = 1, family parameter p = u0_y; runs/trace_inv_short.json): the stage-10
    family is followed (stage-10 LSQ residual ~1e-14) for p in [-.846, -.546]; the exact affine LSQ stage-11
    obstruction (levels <= 8 fixed, levels 9..11 free) stays r11 = 2.1e-4 .. 3.0e-4 (weighted), raw max ~5e-3;
    sigma .22-.27, |dF x dG| .12-.16. Corrector failed at p = -.4957 (fold or conditioning; retry with smaller steps).
- trace_inv.py step .01 (runs/trace_inv_long.txt, traceA.txt/json): the family has several sheets over p (step .05
  and .01 follow different ones). Direction +p: sigma -> 0 with coefficients blowing up (max 3000 at p = -.496):
  the near-symmetric singular regime predicted by Lemma 2. Direction -p: r11 falls 2.8e-4 -> 1.6e-5 (p -.546 -> -.796)
  while |dF x dG| falls .159 -> .102; then at p ~ -.806 the family turns sharply to the rank-one stratum
  (|dF x dG| .034, .024; |dF| .24, |dG| .14; max coefficient 40) and r11 -> 3.8e-7, 1.1e-7, i.e. r11 ~ |dF x dG|^3.4
  near the end. => along this family the stage-11 obstruction vanishes only at the rank-one boundary (where X7's
  exact magnetically symmetric S_b solutions live); no rank-two invariant stage-11 jet on it (CLAIM, float).
- certify_inv10.py: CERTIFICATE PASSED (Proposition 4 in theorem.md): real invariant stage-10 jet, all 980 rows vanish,
  G0 = 0, dF x dG = (0,.2189,1.1595), strain -.1052, Killing 6x6 minor -.00395; radius 1e-40, contraction 1.02e-5.
- traceA (step .01, -p): ends at p = -.8257 (corrector fails |F| 8e-9) after |dF x dG| -> .024: rank-one degeneration.
- seeds 2,3 (inv_cont + trace_inv at the endpoint): landed on the SYMMETRIC locus (sigma = 0); r11 = 4e-16, 3e-15:
  calibration (symmetric jets extend). Seed 4: on the rank-one stratum (|dG| .008), r11 ~ r10 ~ 1e-12 (degenerate).
## Dead ends / not done
- Exact elimination of stage 10 on U (too large as estimated: 17 vars, 22 high-degree rational equations).
- Stellarator reduction as a shortcut: not decisive at stage 10 (count), symmetry-line points are outside U.
- Second-generation transfer in closed form: not attempted (next step).
