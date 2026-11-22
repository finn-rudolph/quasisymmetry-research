Last updated 2026-11-22 08:02 by the referee of M66 (Claude Opus 5.5)

# M66 review (round 9): the stage-10 obstruction at general axis-type jets (I16), Theorem G / G*

**What I read:** `MISSION.md`, `PRIOR_ART.md` and `prior/` (`general_pooled.py` in full, the four logs), `result.md`
(all), `NOTES.md`; in full `m66lib.py` (engine G1), `c2_cert10.py`, `a6_recentring.py`, `a4_crosscheck.py`,
`b1_pitchfork.py`, the parts of `a3_structure.py`, `c1_graded.py`, `b3_homotopy.py`, `a5d_mdep.py` the claims rest on;
all logs in `runs/`. Sources: `swarm/M32/theorem.md` Sec. 1, 3, 4 (Cor. 3, 4, Theorem G, Remarks 1-4);
`swarm/M37/theorem.md` Sec. 3 (Prop. T, T.1-T.4) and Sec. 4 (Theorem G*, G*.1-G*.3); `swarm/M36/cert9.py` (box and
scaling); `swarm/M36/jetsys.py`; `swarm/ORCH/referee_round3.md` sections M32, M36, M37; `swarm/M63/result.md` Sec. 3,
`swarm/M63/NOTES.md` H0-H3; `swarm/X39/structure.md` Sec. 2; facts 6493f896, 1da07e86, 57782af9, 2d14d9a0, d9e8e3c6,
2a32ce71, ab73d952, 773c608c, b4e9106f, d23b8cb5, 584ee5f0, f306189d, eaaacfba, 7ba570a5, 892a2711; K4, K5, K9, K21,
K25, K28, K33, K46, K57, K71; `knowledge/attempts.md` ((AXG_10) / (A*_10), Q5); `rounds/R9/IDEAS.md` I5, I16, I30,
U7, U9, U12, U14, U15.

**How I ran things:** a scratch copy by `git archive HEAD` (37abc41; M36's gitignored `runs/*.npz` copied in), cores
8-11, `ulimit -v` 3 GB, the repository's `.venv`. Every lane leg the verdicts rest on reproduces; logs identical to the
committed ones up to time stamps unless said:
- `c2_cert10.py` on both jets: 11.6 s and 11.8 s, identical (every enclosure, rank 440, the bounds 2.27e-30, 1.88e-27);
- `a3_structure.py` L = 9, 10, 11 (37.9 s, 43.0 s, 47.8 s), `a7_T10.py` (5.7 s), `a9_m63check.py` (2.2 s), `a5_omega.py`,
  `a5c_allL.py`, `a5d_mdep.py` (< 0.1 s each, on the rerun's pickles), `a8_phi0.py` (0.9 s): identical;
- `a6_recentring.py` seeds 1, 2 (identical to `runs/a6_recentring.txt`) and fresh seeds 5, 9: ALL CHECKS PASS (5 s each);
- `a4_crosscheck.py` at (L, seed) = (10, 1), (11, 7) and fresh (9, 11), (10, 12), (11, 13): ALL CHECKS PASS (1-2 s);
- `prior/general_pooled.py` on three strata (eta = 0, W0 = 0, S = 0; 1 s each): identical to `runs/d1_strata.txt`;
- `c1_graded.py` on the two json jets (6 s each): the graded residuals and the six coefficients identical; the
  stage-9 control column differs (see Errors 6);
- `b1_pitchfork.py 5 1` (16 s): the same point of H (s12 3.35e-15, s13 4.2e-08, (T, u12, u21) to 5 digits) and the same
  four branch jets (residuals 9e-13, odd parts 0.225, 0.050, 0.0155, nullity 26, parameter rank 3; 4th-5th digits move
  with BLAS); `b3_homotopy.py` on `ell[1]` and `s9_seed2[7]` (12 s, 16 s): the same end points and verdicts.
Independent legs written for this review (in `review/`, logs in `review/logs/`):
- `ref_fibre10.py`: step (2) of the certificate with M36's `jetsys.py` as exporter (refereed in referee_round3 M36),
  my own re-solve of levels 3-4 and my own evaluation of Phi_6 (no code of G1 or of the pooled engine; python-flint
  only for exact rref). At the exact stage-4 jets within 1e-40 of both certified jets: B 534 x 463 of rank 440, ker 23,
  image on Phi_6 of rank 14 (z-free 7 of 7, z-type 7 of 21), filtration [7, 4, 2, 0, 0, 0]: no fibre direction reaches
  a coefficient with z^>=4 (5 s each; also at 60 digits). Control: one level-3 coefficient moved (not a jet): ker 21,
  filtration [5, 2, 0, ...].
- `ref_z1_functionals.py`: the three Z^1 functionals of `result.md` Sec. 2.5 (the E_C and A0 rows, G1-only in the lane)
  on the pooled engine's whole stage-10 image at four random rational 4-jets: they annihilate all 23 image vectors;
  controls (144 -> 143, A0 -> A0 + 1) fail (4.5 s).

## Verdicts

1. **General re-centring identity, Proposition R and the first generation** (`result.md` Sec. 2.1-2.2;
   `a6_recentring.py`, `a7_T10.py`). Statement: for a stage-(k+4) jet y in axis-type normal form, any second jet, and
   xi(y) = d_z y + a.y with a in the Lie algebra of rotations, dilations and the scaling, c [Phi_(k+1)(y)]_(a,b,c) =
   [D Phi_k(y)[xi(y)]]_(a,b,c-1) for every z-type monomial; the level-(k+4) stream directions change Phi_(k+1) by
   2 d_y Lap_2 psi, z-free and onto the z-free coefficients. **ACCEPTED (proved).** Read line by line and re-derived:
   (T) translation covariance gives d_z Psi(y) = D Psi(y)[d_z y] for every polynomial pair; d_z y has levels <= k+3, so
   the only terms of [D Psi(y)[d_z y]]_k beyond D Phi_k(y)[d_z y] contain chi_(k+4) paired with level-1 factors:
   2 Delta[(d_z u_1 . grad)(B0 . grad) + (u0 . grad)(grad d_z chi_2 . grad)] chi_(k+4) = 4 d_x d_z Delta chi_(k+4) = 0
   in normal form (u_(k+4) meets only B0 . B0 or B0 . grad d_z chi_2, constants); (E) equivariance under a group acting
   degree-wise gives D Phi_k(y)[a.y] = a.Phi_k(y) = 0 on a stage-(k+4) jet. No symmetry is used; M63's proof of
   d23b8cb5 is the case a = rho. The identity holds for every a, so the precise normal-form-restoring a(y) matters only
   for the reading. The first generation is M63 NOTES H1 (written for every axis-type second jet, every n), exact in G1
   at n = 6..9. Consequence: the 7 z-free rows of stage 10 that K28 left open never obstruct.

2. **Corollary R1** (`result.md` Sec. 2.1): y in N_L extends to N_(L+1) after a change of its level-L stream
   coordinates iff D Phi_(L-4)(y)[xi(y)] = 0, i.e. iff xi(y) (levels <= L-1, tangent to N_(L-1) by M32 Lemma 5) lifts
   to a Zariski tangent vector of N_L at y; a 6-jet extends to stage 10 iff xi(y) is tangent to N_9 at some point of
   its stage-9 fibre. **ACCEPTED (proved)**, from verdict 1: the monomials x^a y^b z^(c-1), c >= 1, of degree L-4 are
   all monomials of that degree, so the 21 z-type conditions are the whole linearised stage-L obstruction on xi; the
   stream change does not move xi below level L (d_z s(psi) = 0). The "Reading" [x^a y^b z^c] Phi = (1/c!) xi^c C and
   "M37's T.4 iteration with the whole xi is the stage tower" (Sec. 2.1, 6.4, 8 item 1) are **accepted in outline** as
   interpretations: the first step is exact; the iteration identifies N_(L+2) with tangency to N_(L+1), not to the
   projection of N_(L+1) on stage L, which is what T.4 iterates.

3. **The nine fibre directions, their columns and pivots** (`result.md` Sec. 2.3, first bullet of 2.4; `a3_structure.py`
   L = 9, 10, 11; `a4_crosscheck.py`). Statement: the leading columns of G(c), SH(c), SB, K(c), X(c) on the z-type rows
   (pivots W0, sigma, nu, eta, sigma eta), nothing at z^>=4, F(c) = G(nu c) - SH(sigma c) invisible, the shear law
   (K: d_y Lap_2 p~_1 = 0, X: Lap_2 p~_2 = 0 with Z' = Z - 2 Re(conj(lambda) zeta), lambda = eta + 2 sigma).
   **ACCEPTED (exact)**: G1's identities in the 2-, 3- and 4-jet are symbolic over Q (rerun, identical, with negative
   controls); a second engine (the pooled engine, written by the prior-art checker from the X39 referee's
   `ref_pooled.py`, no named directions; shares only python-flint) agrees on the span (rank 7 = 7 = 7 together) at 8
   rational points (5 of the lane, 3 fresh), and my jetsys-based check gives the same filtration at M36's two jets.
   Completion by the referee (the lane states it only for the image): **the fibre is exactly the level-(L-1) symbol
   kernel plus the nine directions wherever W0 sigma eta != 0 (real), for L = 10, 11.** Proof: levels L-3, L-2, L-1 are
   triangular; the level-(L-3) part lies in ker T_(L-2) (7-dimensional at every second jet: M63 H1) and must have zero
   z-type second-generation column at stage L-1, where G, SH, SB (pivots sigma, nu, W0 at z^1) and K (pivot eta at
   z^2) have rank 5 iff W0 eta != 0 and (sigma, nu) != 0 (the stage-(L-1) identities of G1), leaving F(c), i.e. 2
   dimensions; the level-(L-2) part is ker T_(L-1) (7) plus a particular solution (the stream part of T_(L-1) is onto
   the z-free rows); level L-1 adds its symbol kernel. So dim = (L+4) + 9 (23 at L = 10), the image has rank 7
   (block-triangular in the z-exponent with the pivots above), and "K20 does not apply" is right for the image as
   well. The same count gives the fibre jumps of Sec. 3 (verdict 11). Hand derivations: G, SH, SB from M63 H4 (general
   second jets); K's pivot via "Prop. R applied to directions": **accepted in outline** (the step differentiates
   verdict 1 along fibre directions without writing the extra terms; the identity itself is exact by engine); X's
   pivot: engines only.

4. **The stage-10 obstruction: 14 functionals** (`result.md` Sec. 2.5; L = 10). Statement: on the jets of verdict 3 the
   stage-10 conditions are 14 functionals of the z-type part of Phi_6: the six coefficients with z^>=4, Lap_2 p_3 (2),
   Lap_2 p_2 + 12 (lam_r d_x + lam_i d_y) p_3 (3), and three on p_1 (one with E_C = (eta - sigma)(5 eta + 4 sigma), two
   with the 3-jet number A0, denominator sigma eta). **ACCEPTED (exact).** Count 21 - 7 = 14 from verdict 3; the 11
   functionals of the first three kinds annihilate the pooled image at 8 points (lane 5, referee 3; control lambda + 1
   fails); the three Z^1 functionals are G1 identities (`a5*.py`) and annihilate the pooled image at 4 points
   (`review/ref_z1_functionals.py`; controls fail). Half-turn split 5 + 9 and the invariant specialisation to M63's
   l1..l5 (`a9_m63check.py`, rerun): exact. The general cokernel formula (d^2 + d - 14)/2 is "z-type rows minus 7":
   proved for L = 10, 11 by verdict 3, at points for L = 8, 9. "8 of the 14 are xi-derivatives of stage-9 functions, 6
   of absorbed rows" and "[z^6] Phi_6 = xi^6 Phi_0 / 720" are readings (verdict 2), not computed.

5. **The third-order term** (`result.md` Sec. 2.4 second bullet; `a5_omega.py`, `a5b_div.py`, `a5c_allL.py`,
   `a5d_mdep.py`): R = Re(m[(m-3) A1 + A0] c'' zeta^(m-1)) + 24 m (m-1) r^2 Re(i E_C c'' zeta^(m-3)) at m = 2, 3, 4,
   A1 = -12 (u12 - u21)(5 eta + 4 sigma), E_C, A0 the general Omega; the Q = Hess_perp psi form; the dictionary to
   X39's (CF). **Accepted in outline (exact, one symbolic engine).** Rerun identical; the A0 functional is confirmed
   by the second engine at points (verdict 4). The dictionary checked by hand: with H = h + 2s, X39's t = 36 h(2h+s)
   = 12 (H^2 - E) is the shear's 12 l^2 with l = H y plus an E-term, and 6E - beta = 3(5h+4s)(2h - 2s - g) =
   3(5h+4s)(u12 - u21) on invariant jets, as the lane says; the term-by-term reduction to (CF) was checked by engine
   only at L = 10 (m = 3, where the (m-3) term vanishes; M63's Omega reproduced). The Q-form (eta - sigma = i Q_tf,
   u12 - u21 = tr Q, W0 = -4 Q_bb) re-derived from Q = [[h - u21, P + u11], [P + u11, u12 - h]]. The all-stage general
   (CF): conjecture (three stages).

6. **Certified non-extension of M36's two certified jets** (`result.md` Sec. 4.2; `c2_cert10.py`). Statement: the
   6-jets of the real stage-9 jets of M36 Theorems 4 (hyperbolic) and 4' (elliptic) do not extend to stage-10 jets.
   **ACCEPTED (exact, computer-assisted)**, relative to M36 Theorems 4, 4' (referee_round3 M36, ACCEPTED), engine G1's
   identities (verdict 3) and arb. Checked: (1) the stage-9 jets over the 6-jet of y* are y* + ker B(y*) and Phi_6 is
   affine there (level count: two factors of level >= 7 exceed 12); (2) ker B(y*) is spanned by the 23 named
   directions, whose z^>=4 coefficients vanish identically: the 23 are independent at y* (levels 9, 8, 7; the X(c)
   independent because sigma != 0) and dim ker B <= 23 on the box by the rank certificate (exact block at an exact
   level-<=4 solution x1, |x1 - x0| <= 1.1e-61; B affine in the level-2, 3 coefficients, so the row-sum bound is an
   exact Lipschitz bound; the constant lap / div rows of `linres` sit on other row keys than the bilinear ones, so no
   cancellation hides in the absolute sums); by verdict 3 the dimension is 23 anyway, so step (2) holds by two routes;
   my `ref_fibre10.py` confirms it at x1 with an independent exporter; (3) the six coefficients enclosed in arb on a
   box of uniform radius R = 1.01e-40 lam^8 with all non-fixed coefficients (frozen ones included) as balls. Box
   containment: I recomputed cert9's lam from its own code: 1e-40 lam^8 = 8.705e-39 (a), 1.569e-36 (ell) <= R =
   8.792e-39, 1.585e-36; cert9's fixed coordinates are stored exactly. Every enclosure excludes 0 by 20 orders. This is
   the first exact stage-10 statement on Y' (K5 had "float evidence only"); it excludes two points of a 3-fold, and
   by continuity of the constant coefficients a neighbourhood of each (not quantified).

7. **Graded obstruction at 43 real jets; signs** (`result.md` Sec. 4.1; `c1_graded.py`): **CLAIM (numerical**; float64
   data read as exact rationals, exact projections, float residuals; values 1e-8 and larger against a floor 1e-13 at
   the jets with S = 0 that extend). Reproduced at the two certified jets. The sign table is right as a record, but
   five of the six constant functionals change sign under a symmetry of the real stage-9 set: the half-turn acts on
   Phi_6 by -(-1)^(b+c) and the reflection y -> -y by (-1)^b, so [z^6], [y z^5], [x^2 z^4], [y^2 z^4] (b + c even) and
   [y z^5], [x y z^4] (b odd) cannot be definite on a symmetric set (the branch jets at t and -t in
   `runs/b1_graded_K5_d1.txt` show exactly these flips). Only [x z^5] is invariant under both, and it takes both signs
   (8 of 21 positive): that one observation carries the "no sign" conclusion.

8. **Closedness near the invariant family** (`result.md` Sec. 5.1). Statement: where W0 sigma eta != 0 the set of
   stage-9 jets whose 6-jet extends to stage 10 is relatively closed (constant fibre dimension and image rank, so the
   distance of Phi_6 to the image is continuous); hence non-invariant stage-10 jets accumulate only at invariant
   stage-10 jets (an invariant jet that extends extends invariantly, by averaging), and near every invariant stage-9 jet
   with h g s != 0 that does not extend, (AXG'_10) holds. **ACCEPTED (proved)**, with verdict 3 for the constancy. As
   the lane says, it is not uniform; a "(TR_10)" would add uniformity and the neighbourhoods of invariant stage-10 jets,
   i.e. it matters only at a counterexample to (AX)(i). Invariant stage-10 jets lie on H: M32 Cor. 7.

9. **The pitchfork at real points of H** (`result.md` Sec. 5.2; `b1_pitchfork.py`, `runs/b1_*.txt`): at three real
   invariant stage-9 jets with strain (two hyperbolic, one elliptic) the 12th odd singular value drops to 3e-15 against
   4e-8 .. 1e-6 for the 13th, and real non-invariant stage-9 jets with odd part proportional to t, nullity 26 and
   parameter rank 3 branch off. **CLAIM (numerical, float64**; not certified, K46). Reproduced at `symtype[5]`. New:
   M40's prediction (Sec. 6 step 5), never checked before. The `symtype[10]` run of `runs/b1_more.txt` reports first a
   non-zero minimum (9.3e-8) with branch runs that stall (residual 1e-8); the lane says so (relative criterion
   adopted, `runs/b1_K10_d1.txt` is the valid run).

10. **M36's samples and H** (`result.md` Sec. 5.3; `b3_homotopy.py`, `b4_curve.py`, `b5_connect.py`, `b6_walk.py`):
    2 of 21 real jets of Y' (one elliptic, on the same real sheet as the certified elliptic jet) are carried to
    invariant jets on H with odd part proportional to s; 15 stop at turning points. **CLAIM (numerical)**; reproduced for
    `ell[1]` and `s9_seed2[7]`. Overstatement: of the "4 that land on M36's curve C6", `s9_seed2[16]` ends at
    W0 = 0.0000 with nullity 32 (Errors 3); three end at non-invariant jets over symmetric-type second jets with
    W0 != 0. "(AX)(i) at two more real points of H" (r_1 = 0.15, 0.07): numerical.

11. **Strata** (`result.md` Sec. 3; `runs/d1_strata.txt`, `d2_eta0.py`): cokernel 14 at stage 10 at one rational point of
    each stratum; fibre 10 on W0 = 0, 11 on eta = 0, filtration 7, 2, 0 on S = 0. **CLAIM (exact ranks at points)**,
    three rerun. The fibre jumps follow from the count of verdict 3 (W0 = 0 loses SB's pivot, eta = 0 the two of K at
    stage L-1): **accepted in outline**. The guards W0, u11^2 + s2^2, P^2 + h^2 for exact runs are a sound
    recommendation (their real zero sets are W0 = 0, S = 0, eta = 0).

12. **What Theorem G / G* need: the case table** (`result.md` Sec. 6.1-6.3). (AXG_10) = I (invariant: (AX)(i)) and II
    (non-invariant, P = u11 = 0) and III, IV ((P, u11) != 0; eta != 0, = 0); (AXG'_10) = III and IV; Theorem G needs
    (AXG'_L), whose scope contains no invariant jet (invariant jets have P = u11 = 0). **ACCEPTED** as bookkeeping: the
    table is complete for real jets with W0 != 0, S != 0 and the directions are right (K33). Not new in substance: M32
    Remark 2 ("(AXG'_L) would replace (AX) altogether"), referee_round3 M36 ("Meaning") and M37 (c) say it; the lane
    corrects its first version (NOTES item 15). New: the four-case decomposition and the pointers. Cell I "NOT for
    Theorem G / G*" holds for Theorem G and for G* with an odd weight only (Errors 5). Sec. 6.3, (A^a_L) with
    A_a = A + a x~' E, x~' = s2 W0/2 + u11 (P + u11): the implication "(A^a_L) for some L and some a -> conclusion of
    Theorem G* for closed axes" is **ACCEPTED (proved)**: it is M37's proof with the weight exp(a x~) of G*.1
    (positive, invariant under both scalings), as referee_round3 M37 (c) noted; x~' re-derived from M32 Lemma 2 (e)
    with the M32 referee's corrected rate; A_a = 2 a g s^3 != 0 on invariant jets checked.

13. **Proposition Z** (`result.md` Sec. 6.4): if the real stage-L jets with W0 != 0, S != 0, (P, u11) != 0 contain no
    real-analytic curve along which the second jet moves, the conclusion of Theorem G holds. **ACCEPTED (proved).** Read
    line by line: the normal-form jets of an axis arc form a real-analytic curve (Frenet frame, kappa > 0), the second
    jet moves where S != 0 (v = 0 forces S = 0, M37 H.5), and M32 Cor. 4 handles P = u11 = 0 on an arc. It is a
    weakening of M37's T.2 (ACCEPTED), which already needs only the curves tangent to v; not new in substance. The
    consequence "an isolated real stage-10 jet with strain is harmless for arcs" is right.

14. **Prop. T inside the 14, first integrals, positivity** (`result.md` Sec. 4.3): **heuristic; correct as such**
    (nothing computed; the 2-dimensional quotient argument is the mechanism of M63's "v in Pi carries 2 of 5").

15. **Prior-art first test** (`PRIOR_ART.md`, `prior/`): **CLAIM (exact ranks at points)**; consistent with every rerun
    here; its count and filtration are now proved where W0 sigma eta != 0 (verdict 3).

**Which observations are new:** verdicts 1-2 (the general identity; d23b8cb5 was the invariant case; K28's 7 z-free
rows), 3-5 (the general obstruction: complex pivots, the shear lambda = eta + 2 sigma behind U7's factors, the factor
5 eta + 4 sigma behind U9's plane, 14 functionals), 6 (first exact stage-10 statement on Y'), 9-10 (Y'-type branches at
real points of H, two of M36's samples connected to H). Verdicts 12-13 restate the record with a sharper table.

## Errors and overstatements

1. `result.md` Sec. 2.6, last row, and Sec. 0 ("rank exactly 7 where W0 sigma eta != 0 follows from the pivots; K20
   does not apply"): true, but the lane proves only the rank of the nine named columns; that the fibre consists of
   them needs the stage-(L-1) pivots (verdict 3). `c2_cert10.py` certified it separately on its boxes.
2. `result.md` Sec. 0 and 2.6 ("two engines for ... the 2-jet functionals"): 11 of the 12 functionals with second-jet
   coefficients; the E_C row (and the two A0 rows) were G1 only. Closed here (verdict 4).
3. `result.md` Sec. 0 and 5.3 ("4 land on M36's curve of non-invariant jets over symmetric-type 2-jets"):
   `s9_seed2[16]` ends at W0 = +0.0000, nullity 32 (`runs/b3_batch.txt`), outside W0 != 0; correct: 3 with W0 != 0, 1
   drifts to W0 = 0 (K25's pattern).
4. `result.md` Sec. 4.1 and 4.3 ("No functional has a sign"): forced by symmetry for five of the six (verdict 7); only
   [x z^5] is a test.
5. `result.md` Sec. 6.1 cell I ("NOT for Theorem G / G*") and Sec. 0 E ("G* ... needs none either"): G* as stated
   (d9e8e3c6, weight 1) needs (A*_L), which contains (AX)(i) (referee_round3 M37 (a)); only G* with an odd weight
   (G*.1) avoids it. Sec. 6.3 says so; the table and the summary should.
6. `runs/c1_cert.txt`: the stage-9 control column ("|Phi_5|/scale" 9.2e+00, 1.3e+01) comes from an earlier version of
   `c1_graded.py`; the committed script prints |Phi_5|/|b| = 4.5e-39, 5.5e-41. The graded values agree.
7. `result.md` Sec. 2.4 ("on invariant jets it reduces to (CF) term by term"): checked by engine at L = 10 only, where
   the (m-3) term vanishes; the (m-3) constant matches X39's by the hand dictionary of verdict 5.
8. `NOTES.md` l. 5-7 (Status): "L = 11 running. Next: second engine cross-check ..." is stale (the lane finished).
9. The brief (`MISSION.md` Sec. 1, 4; `PRIOR_ART.md`, Expected failure mode and Recommendation; writer: the
   prior-art checker): "(AXG_10) and (A*_10) contain (AX)(i) ... no general-jet structure decides (AXG_10) without it"
   is true but beside the point for Theorem G, and "Theorem G / G* depend on the same bottleneck as Theorem 1" is
   wrong for Theorem G and for G* with an odd weight. The source is K5 and the attempts ledger, which named (AXG_10)
   as the general statement; both are corrected here (Knowledge changes). The graph was right (6493f896 assumes
   1da07e86).

## Graph changes

`swarm/sw facts check`: 0 errors (one old warning, 0e3b3ff8). New facts:
- c437be02 "General re-centring identity at axis-type jets (M66)" (lemma; proved; ACCEPTED, verdicts 1-2; group
  "General axis jets", new in `layout.toml`, section "Finite statements").
- eed8cb38 "Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals (M66)"
  (lemma, L = 10, 11; proved, exact ACCEPTED, verdicts 3-4; same group; depends on c437be02).
- cdb49a21 "The 6-jets of M36's certified real stage-9 jets do not extend to stage 10 (M66)" (finite statement, group
  "(AXG'_9)"; proved, exact ACCEPTED, verdict 6; depends on eed8cb38; M36 Theorems 4, 4' named in the note, because
  57782af9 is refuted and cannot be a dependency; not a part of 1da07e86: two points are no region).
Changed (notes or `missing`, `updated`; no status change):
- 1da07e86 (AXG'_L): `missing` points to cdb49a21; note: its scope has no invariant jet (verdict 12), only curves
  matter for arcs (verdict 13), structure in eed8cb38.
- 2d14d9a0 (AXG_10): note: (AXG_10) = (AX)(i) + case II + (AXG'_10); Theorem G needs only 1da07e86.
- d9e8e3c6 Theorem G* and 2a32ce71 (A*_L): note on the odd weight and (A^a_L) (verdict 12).
- d23b8cb5 "Invariant stage 10 is the re-centring condition (M63)": note: generalised by c437be02.
- 584ee5f0 "Fibre directions are triangular in the z-exponent, stages 9-11 (M63)": note: complex version eed8cb38.
- `layout.toml`: group "General axis jets" (heading "Stage-L structure at general axis-type jets (inputs of Theorems
  G, G*)"), order entries for it and for cdb49a21.

## Knowledge changes

- K5 (mathematics.md) rewritten (title, Lesson, Scope, Evidence, index line): state the finite input the theorem needs:
  (AXG'_10) for Theorem G (no invariant jet), not (AXG_10); G* with weight 1 contains (AX)(i), an odd weight does not;
  for arcs only curves of jets matter; first exact stage-10 statement on Y' (verdicts 6, 12, 13).
- K28 (methods.md) rewritten (Lesson's last sentence, Scope, Evidence, index line): the re-centring identity holds at
  every axis-type jet and the z-free rows never obstruct (verdicts 1-2).
- K71 (mathematics.md) rewritten (Lesson's addition, Scope, Evidence, index line): the general axis jets are examined:
  the same structure with complex constants, no decision; odd-type functionals cannot carry a sign (verdicts 3-4, 7).
- K21 (methods.md) rewritten (Lesson, Scope, Evidence, index line): a certified point's non-extension by fibre-
  invariant coefficients in seconds; pitfall: build the fibre block at an exact solution of levels <= 4 (verdict 6).
- `attempts.md`: section "(AXG_10) / (A*_10)" retitled and its statement paragraph rewritten ((AXG'_10) is Theorem G's
  input; the odd weight); M66 line appended; "Leads" line added.
- `review_log.md`: section "Review of M66 (22 Nov)".

## Ideas and unexplained observations

States set in `rounds/R9/IDEAS.md`: I16 (tried by M66: worked: count confirmed, obstruction named; no decision on Y'),
I30 (tried by M66: partly), U7 (partly explained: the factors are the invariant trace of the shear lambda = eta +
2 sigma), U9 (the plane is the trace of the complex factor 5 eta + 4 sigma; unexplained), U12 (the square odd sector
has its predicted pitchfork, numerically), U14 (at M66's real points of H the rows are not uniformly small).
New entries: I31 (Y' from H, exactly: certify the pitchfork, J7), I32 (certified exclusion on boxes of Y' with the
odd weight, J2 + J5), I33 (the odd constant-coefficient towers as a filter, J3), U16 (what replaces eta and sigma eta
on eta = 0, O3), U17 (why the shear vector is lambda = eta + 2 sigma and the third-order factor 5 eta + 4 sigma, O1-O2).
Not entered: J1 (done here: K5, ledger), J4 (in K5 / verdict 11), J6 (a reading of U17), O4 (r_6 small on Y': a
scaling question, no lead), O5 (answered: at a non-solution the filtration is [5, 2, 0], so the two lost directions are
the X(c), `review/logs/ref_fibre10_*.txt`).

## Open ends

- No cluster request. Smallest next steps: I31 (Krawczyk on the bordered system at one of M66's points of H, then a
  ball for a branch jet; multiprecision continuation from M36's certified jets to H, where float64 stalls); I32 (a box
  around M36's certified jets with `c2_cert10.py`'s method, then (A^a_10) on a 2-fold); a second symbolic engine for
  A0 (the referee's check is at points).
- For the orchestrator: whether to record "Theorem G* with an odd weight" (hypothesis (A^a_L), no invariant jet) as an
  implication fact of its own (verdict 12 accepts it; now only notes at d9e8e3c6 and 2a32ce71); and whether to fix
  the stale lines of `result.md` / `NOTES.md` (Errors 3, 5, 8) or leave them with this review.
