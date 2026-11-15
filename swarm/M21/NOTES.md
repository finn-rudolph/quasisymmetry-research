# M21 NOTES (vacuum stage 10 on U: structure / identity among the 28 conditions)

Status (15 Nov, FINISHED; result.md is final). Proved and written in theorem.md: Lemma A, A' (strain form of the
conditions, linear in S), Lemma B (non-absorbed conditions), Lemma C1 and Prop. C2 (second generation in closed form
for symbolic n; injective iff a Q kappa W0 != 0), Cor. D (finite type), Cor. E (28 = A_14 + 14 genuine conditions,
explicit), Lemma F (X7's rank-one family is isolated from U at stages 9, 10 at certified seeds). Exported for the
cluster: exact polynomial models of stage 10 over a fixed 2-jet (core_export.md). Stage 10 on U with S_u(0) != 0 is NOT
decided; blocked by the nonlinear core at levels 3-5 (the 14-dimensional family V_9 of 3-jets is not parametrised).
Order of work below: results before the pause, then "After the resume", then the old "RESUME HERE" (all its items done).

## After the resume (15 Nov, later)
- Item 1 DONE: Lemma F in theorem.md (x7_rigidity.py, runs/x7_rigidity.txt). At the cylindrical seeds d = 0, 2, 3:
  rank J_9 = 560, rank J_10 = 744 (two primes), nullity = 2L+16 = dim of the tail-extended translation-invariant family
  V0 + V1 of X7 (the extra magnetic direction is V1's, chi-derivative Re(w^2)/2); so Z_9, Z_10 coincide with it near
  the seed and contain no point of U there. d = 1 (a = d = c) is exceptional (nullity 2L+17, delta W0 = 0 on the kernel).
  x7_gens.py: surviving junk after two generations is 1 (ridge) at these seeds.

- Item 2 DONE: iso_sym2.py (polynomial bookkeeping: scaled junk 2 kappa J4, H22 = a H13 - H11, level-3 constraints
  substituted at the end) proves the J1 and J4 rows of C2 for SYMBOLIC n in 15 s (runs/iso_sym2.txt); response
  denominators are a, n, n+1, n-1, n-2 only. Proposition C2, Corollaries D and E are now proved for all n >= 6
  (theorem.md updated; non-umbilic density on U: X23 finite_criterion.md Theorem 3). The old iso_sym.py is superseded.
- Item 3 (msolve export of the core for a fixed rational 2-jet): export21.py builds the exact polynomial model mod p with
  python-flint nmod_mpoly: X_L = part_L + A_L a_L + J_L j_L level by level (Sigma_L, T_{L+1} constant for a fixed 2-jet),
  absorbed coordinates a_L eliminated with constant pivots, variables = junk coordinates j_3..j_8 (7,6,5,5,5,5 = 33),
  equations = non-absorbed conditions E_6..E_10 (1,4,8,13,19 = 45).  First run at X7's exact W = 0 solution (jet name x7,
  validation): 374626 terms, max degree 7 (degree per level block in stage 10: 7,3,2,1,1,1); V1 (random points vs M16's
  residual) True; V2: the exact X7 jet is a zero of all 45 equations with W0 = 0.  Degrees exceed the naive weight bound 4
  because each constant-pivot elimination divides by a weight-1 (level-2) constant.  X13's 17 variables are the same
  objects after further constant-pivot eliminations: 7 level-3, 5 level-4, 2 level-5 junk and the three ridge
  coordinates of levels 6, 7, 8 (pivot W0 = their "ranktwo" form).  reduce21.py does that reduction in the adapted
  way (constant combinations found by linear algebra): at each level 5..8 two + two junk coordinates go with constant
  pivots (the J1 and J4 types), one at level 4, leaving 17 variables as in X13's model, BUT the substituted system
  explodes (about 25 MB xz at the x7 jet, against 1.4 MB for M33), so it is not exported.
- Export DONE (core_export.md): two models for the 2-jets x13 (= X13's) and gen, p = 32003 (x13 also p = 65521):
  A63 (63 kernel coordinates, 75 equations, degree 4; x13: 63490 terms) and M33 (33 junk variables, 45 equations,
  degree 7; x13: 183046 terms); guard W0 (x13: -12 c3_0 + 2 c3_6, the same form as X13's "ranktwo"); _sat variants with
  the Rabinowitsch variable tW.  Validation V1 at random points for every file, V2 at X7's exact solution (jet x7);
  msolve 0.11 parses the format.
- Local msolve attempts on the x13 _sat files (4 threads, 4 GB cap): A63 dies in the second degree-5 round, M33 in the
  first degree-8 round, both out of memory (runs/msolve_local_attempts.txt). Not evidence either way.
- Open ends for a successor: the exceptional member a = d = c of X7's family (nullity 2L+17); the export with the 2-jet
  as variables; L = 11 for Lemma F; the cluster runs.

## RESUME HERE (state at the pause; items 1 and 2 are done, see above)
Established (files): theorem.md (all statements above, with proofs / evidence levels); result.md (interim summary);
checks: e1_check.py, lemmaA_check.py (Lemma A, A' identities, exact), lemmaB_check.py, ridge_check.py, iso_check.py,
iso4_fit.py, split_check.py, t2_jet2.py (+ runs/t2_jet2_n7_s3.txt, n8_s4.txt), umb_rank.py, e2/e3/e4 (float).
In the middle of two things:
1. X7 tangent test (NEW, exact mod p, not yet in theorem.md / result.md): `swarm/sw run M21 swarm/M21/x7_tangent.py 10 0`
   at X7's magnetically symmetric non-Killing vacuum germ chi = log r + z, u = F(q) d_phi + d_z, q = z - r^2/2
   (W = 0, G != 0, S != 0, F non-constant), base point (1,0,0). Output:
     L = 6, 7, 8: nullity of the stage Jacobian 40, 42, 40 (= the GENERIC dims of Z_L), projection of the kernel to
       3-jets has rank 19, and kernel vectors with delta W0 != 0 exist;
     L = 9, 10: nullity 34, 36, projection to 3-jets rank 11, and delta W0 = 0 on the WHOLE kernel.
   Reading: from stage 9 on, no tangent direction at this germ leaves the rank-one stratum W = 0 to first order (no
   first-order branch into U there, where the earlier searches drifted). NEXT STEP: turn this into an X15-type local
   rigidity lemma: show nullity(J_L) = dim of the explicit exact family through the jet = [X7 family of (L-2)-jets]
   + dim ker of the two-level block (levels L-1, L) (tails are an exact affine family because stage L is affine in
   levels L-1, L). Compute the first term as the rank of the derivatives of the seed w.r.t. (a, d, c), base-point
   translations, rotations (M16/cont.py gauge_generators shows the rotation action on jets), the Taylor coefficients of
   F and f0, restricted to levels <= L-2; expected totals 34 (L = 9), 36 (L = 10). Then repeat for the general family
   with d != 0 (`x7_tangent.py 10 1`; the seed code already takes dd as second argument, not yet run) and L = 11.
2. Symbolic-n proof of the A-part row of C2: `SW_TIMEOUT=2400 swarm/sw run M21 swarm/M21/iso_sym.py J4 >
   swarm/M21/runs/iso_sym_J4.txt` was STOPPED at the pause after 670 s (response found in 64 s; it was stuck in
   sp.together of the second-generation image). The J1 run is complete (runs/iso_sym_J1.txt). To finish: in
   iso_sym.py replace laurent_terms/together by exact Laurent bookkeeping (represent f = w^(n-s) * polynomial(w, wb, z),
   track the shift s under d/dx, d/dy), or substitute the response into the image monomial by monomial. Target to
   confirm: T2(J4) = alpha z w^(n-3) + 4 a n(n-1)(n-2)(n-3) Q [Q z wb w^(n-4) + i kappa z^2 w^(n-4)] (already exact mod p
   for n = 6..10, iso4_fit.py, and through split_check.py).
After these: add the X7 statement to theorem.md / result.md, finalise result.md (remove "interim" reading), final sync.
Not planned: brute-force elimination of the nonlinear core (levels 3, 4, 5; 12 unknowns, 24 equations per 2-jet).


## Results so far
- **Lemma A (strain form; proof below, numerical check e1_check.py at X3's certified stage-9 centre: |Phi_6 - Xi_6| = 9e-12
  against |Phi_6| = 2244).** For harmonic chi and any u, exactly
      Delta(u.grad F) = 2 div(S grad F) + 4 Hess(chi) : (B.grad) S  +  4 Hess(chi) : grad(e_br) - grad F . grad(e_div),
  S = sym grad u, e_br = [u,B], e_div = div u.  Hence on Z_{L-1}:  Phi_{L-4} = [ 2 div(S grad F) + 4 h : (B.grad)S ]_{L-4}.
  The stage-10 conditions are the degree-6 coefficients of a FIRST-ORDER LINEAR operator in the strain,
      Lop_chi(S) := div(S grad F) + 2 Hess(chi) : grad_B S,
  with coefficients depending on chi only.  Proof: Delta(u.gradF) = Delta u . grad F + 2 grad u : Hess F + u.grad(Delta F);
  Delta u = 2 div S - grad(div u); Delta F = 2|h|^2 (chi harmonic), u.grad|h|^2 = 2 h : grad_u h;
  L_B L_u g - L_u L_B g = L_[B,u] g with L_B g = 2h, L_u g = 2S gives L_u h = L_B S + sym grad(e_br), and
  h : grad_u h = <h, L_u h> - 2<h^2,S>, <h, L_B S> = h : grad_B S + 2<h^2,S>.  QED.
  Geometric meaning: u(Delta F) = -2 div(S grad F) is the variation of the Laplacian under the metric change L_u g = 2S
  (F is u-invariant); u(|h|^2) computed by Leibniz with L_u h = L_B S gives the other side.
- Level-3 kernel in strain terms: stream part psi in P_n(x,y) <-> transverse derivatives of the strain q = s + i t
  (s = psi_xy, t = (psi_yy - psi_xx)/2), M18's stream transfer 2(H13 d_y - H23 d_x) Delta psi = 2 grad F . div S.
  Junk J1,J2 (psi 2D-harmonic) = transverse-divergence-free strain (holomorphic quadratic differentials on the level sets
  of chi); J3 = div S perpendicular to grad_perp F.
- Non-absorbed conditions at level L (to be written as a lemma): functionals d_z R(d) Phi with R vanishing at the two
  isotropic covectors perpendicular to u0; generated by D_B D_u Phi (degree 2) and D_B Delta Phi (degree 3); count
  C(m,2) + m - 2 at m = L - 4, matches M16's 1, 4, 8, 13, 19 at L = 6..10.

- Lemma A' (interpretation): Phi/2 = Lop_chi(S) = - (linearised Ricci of the metric perturbation 2S)(B,B)
  = grad F . div S + 2 B(<S,h>) + 2 <S,h^2>.  It is the variation of the Bochner formula Delta F = 2|Hess chi|^2 along the
  family of flat metrics g_t = phi_t^* g (all compatible with the same vol, chi, B = grad chi).  It holds for EVERY
  v with div v = 0, S_v B = 0 (M8's V(B), = tangent space of the set of flat metrics compatible with (vol, chi, B)),
  not only for the witness.  (hand derivation; numerical check of the Phi form above)
- e2_tangent.py (float, X3 centre): T Z_9 projected to levels <= K has dims 5,12,14,14,14,14,14,19,33; the two
  level-3 directions with frozen 2-jet have both chi_3 and u_2 (strain-derivative) components.
- **Second-generation transfer (exact mod p, random 3-jets in Z_3; t2_rank.py, t2_line.py):** the 5 junk directions of
  level n are ALL killed two levels up for n = 6, 7 (n = 5: one survives to the third generation; n = 4: five).
  With the 2-jet fixed, T2 is affine in the level-3 kernel coefficients and its determinant (5x5 compressions of the
  8 x 5 resp. 13 x 5 matrix at n = 6, 7) is a polynomial of degree ONE in them: T2 degenerates on one real hyperplane
  c(3-jet) = 0 (expected: the ridge junk J3) and otherwise only through a factor depending on the 2-jet alone.
  So the second-generation transfer HAS a real degeneracy hypersurface on U (to be identified in closed form).

- **Pivots of the second generation identified (exact mod p, n = 6, two primes, 2 seeds; t2_jet2.py):** along random lines
  in the 2-jet (level 1 fixed, 3-jet in Z_3) the determinantal divisor of the three-level block (levels n, n+1, n+2;
  generic kernel K_{n+2} + J_{n+1}, i.e. no level-n direction survives) is exactly
      W0 * disc(S|u0-perp) * disc(H|B0-perp)^2 * K_F^3,     degree 3 + 2 + 4 + 6 = 15,
  W0 = det(grad F, grad G, B)(0);  disc(S|u0-perp) = M18's quadric (a^2+2)^2 s^2 + 4(a^2+1) t^2 (zero over R iff S(0) = 0);
  disc(H|B0-perp) = (H11-H22)^2 + 4 H12^2 (zero over R iff the level surface of chi is umbilic at the point);
  K_F = |B|^2 |grad_perp F|^2 (non-zero on U since G != 0).  Along lines in the level-3 data the divisor is W0 alone.
  So on U with S(0) != 0 the only real degeneracy of the second-generation transfer is the umbilic locus (codim 2);
  the rank-two condition W != 0 is the pivot that kills the ridge junk.  (pitfall met: the stage Jacobian is affine, not
  linear, in X (div rows are constant); first runs had a spurious factor (1+t+t^2)^k.)
  Conceptual reason for the W-pivot: in the picture M = Q x R (Q = space of field lines with the flux area form),
  stream directions are Hamiltonian fields X_f on Q, the ridge junk is f = phi(F|_Q), and the next order of u(F) = 0
  gives phi' {F_0, F_1} = 0 with {F_0, F_1} proportional to W.
- Consequence (for the levels checked): at stage n+2 the level-n unknowns are uniquely determined by the lower levels
  (the stage is affine in levels n..n+2, and the direction space projects to zero on level n).

- n = 7, 8: same divisor W0 * disc(S|u0perp) * disc(H|B0perp)^2 * K_F^3 (runs/t2_jet2_n7_s3.txt, n8_s4.txt).
- Lemma C1 proved by hand for all n >= 5 and checked exactly (ridge_check.py, n = 6, 7, 9): explicit response and
  T2(ridge) = -(1/2) n(n-1)(n-2) |h|^2 W0 z l^(n-3) mod P(x,y).
- umb_rank.py: at umbilic 3-jets (H11 = H22, H12 = 0 in normal form) the surviving level-n dims after 1, 2, 3
  generations are 5, 2, 0 (n = 5..8) instead of 5, 0, 0.
- e3_fiber.py (float): the fibre of Z_9 over a fixed 2-jet (2-dim in level-3 coordinates) is curved (off-plane
  deviation ~ 3..30 eps^2): the 14-dim family of 3-jets has no affine structure in these coordinates.
- Reading of the known stage-10 zeros: they all sit on pivot loci: Sym (strain quadric = 0), M18's stellarator jets
  (G = 0, i.e. a H13 = 0), X7's magnetically symmetric germs (W = 0). The remaining pivot locus inside U is the umbilic
  one (codim 2): not explored by any search so far.

- lemmaB_check.py (exact mod p, L = 6..10): im T_L is annihilated exactly by xi_z*(xi.u0, |xi|^2)_{m-1}; ranks 1,4,8,13,19.
- e4_vb.py (float, clean gaps): the LINEAR problem V(B) at a fixed chi-jet (v to degree d, equations to degree d-1).
  Projection of the solution space to the 1-jet of v: d = 4,5,6,7: 8 = 6 Killing + 2 (the base strain (s,t) is free),
  and the 2- and 3-jets are determined by the 1-jet from d = 7 on; d = 8: 6 for a random harmonic chi (Killing only),
  7 for X3's chi (Killing + the witness). So V(B)/Killing injects into the base strain (at most 2-dim), and for fixed chi
  the hidden conditions are a linear map M_d(chi) on (s,t): generic chi has rank 2 at d = 8, a QS chi must have rank <= 1.
  The condition "V(B) != Killing" alone is weak at this order (one determinant on the 80-dim space of harmonic 8-jets);
  the bulk of E is u(chi) = 1, [u,B] = 0, not S_u B = 0.
- X15 has exact non-symmetric stage-10 jets on U of "tail" type (symmetric 8-jet + level-9 junk + response,
  S_u(0) = 0, X15/tail_example.md). So "Z_10 cap U inside Sym" is false as stated for jets; the meaningful question is
  the stratum S_u(0) != 0 (equivalently: non-symmetric low jets).
- iso_sym.py: symbolic-n computation of the second-generation images of the isotropic junk (J1 = stream w^n,
  J4 = A-part w^n + correction); first version (sympy solve with all parameters symbolic) too slow; J1 rerun alone.

- Isotropic junk in closed form: iso_sym.py (symbolic n, J1): T2(J1) = -8 n(n-1)(n-2) Q kappa z w^(n-3); iso_check.py
  (exact mod p, n = 6, 8, 9; the comparison must be made modulo the absorbed part, the solved response contains B-part
  components).  iso4_fit.py: T2(J4) = alpha z w^(n-3) + 4 a n(n-1)(n-2)(n-3) Q [Q z wb w^(n-4) + i kappa z^2 w^(n-4)],
  found by exact fitting and confirmed at n = 6..10.  So T2 is injective on the junk iff a Q kappa W0 != 0 (no strain
  condition; the strain quadric belongs to the first generation).
- split_check.py: the span of the linearised condition values on K_{n+1} + J_n equals the explicit space A
  (n = 6, 8, 9: dims 12, 14, 15): the 28 stage-10 conditions = A_14 (absorbed by K_9 and J_8) + 14 conditions on the low jet.

## Plan
1. (done) Isotropic junk in closed form.  Remaining idea not carried out: Lyapunov-Schmidt at X7's W = 0 germs.
2. What happens on the degeneracy hypersurface (third generation); exact reduced model of stage 10.
