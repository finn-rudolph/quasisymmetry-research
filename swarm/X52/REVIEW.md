Last updated 2026-11-27 14:59 by the referee of X52 (Claude Opus 5.5)

# Review of X52: why stage 10 works for (AX)(i)

X52 (Astra/Codex, structural and explanatory review lane, one turn, 27 Nov 14:17 to 14:31, no runs) was asked for one
mechanism behind the stratified Cramer rules (6cde18ab, 75e0c575, 2755f7f2, 634ee970, 53994033), the container forms
(30948700, 4fdfb117), M63's functionals (f306189d), the shear chain (68342c39, 0d44ccda, b5b9aa4b, 13108f34), Lemma 1
and its pressure form (6770bf8b, 67e22ac9), K10's count criterion and the counts (f04ab334, 028c727c), plus a map of
what is standard. Files read: `MISSION.md`, `mechanism.md` (all 430 lines), `standard.md`, `proposals.md`,
`result.md`, `NOTES.md`; the facts above and 319e2825, d6cc5cff, dd5bb762, d23b8cb5, 6394de0d; `swarm/M96/theorem.md`
Sec. 3-4 (Corollary 4), `swarm/M94/theorem.md` (all), `swarm/X45/theorem.md` (the augmented minor), `swarm/X45/rank.txt`,
`swarm/X45/REVIEW.md` verdicts 2-4, `swarm/X46/REVIEW.md` verdicts 1-8, `swarm/M19/theorem.md` (identities, Lemmas 1-2),
`swarm/M63/result.md` Sec. 4, K10, K45, K71, K91.

Runs (cores 12-15, through `swarm/sw run X52`):
- `review/ref_transfer_rank.py` (M40's engine through M63's `m63lib.Slice`, as M96's referee did): at 8 rational
  invariant stage-9 orbits and one random point of each free family, slices (3, 5, 7) and (1, 6, 0) mod 65521, (2, 2, 3)
  and (7, 10, 2) mod 11 (the last orbit is on H, rank S = 1). 97 s and 85 s. Output
  `review/ref_transfer_rank.txt`.
- `review/ref_N_automatic.py` (M56's Q-model read with M94's referee's `ref_sbchain.column`, exact over Q, plus
  mpmath at 60 digits): 12 random rational points (y_lo, h, s), 2 s. Output `review/ref_N_automatic.txt`.
- Stacks tags: the local mirror (M109's `qslib.stacks`, mirror commit a04446e, `swarm/sw run X52 -m qslib.stacks tag
  ...`); `swarm/sw stacks` does not exist yet. Textbooks: WebFetch of the publishers' and authors' pages and PDFs (text
  extracted with `pdftotext`, scanned pages read as images).

## Verdicts

1. **The transfer map** (`mechanism.md` Sec. 1, (1)-(2)). On the three strata (h g s != 0; s = 0, h g != 0; g = 0,
   h s != 0), p_9 R A = 0, so p_9 R induces lambda: coker A -> Q_9 = coker C with lambda(o_10) = S v; it factors
   through the stage-10 rows with z-exponent >= 2 modulo the projected image of A; im lambda = ker(Q_9 -> coker C_8);
   so rank lambda = dim Q_9 - dim coker C_8. **ACCEPTED (proved; exact as a level, from the exact inputs of M63, M96,
   M101, M103).**
   - Read line by line. p_9 R (b + A a) = S v for every family point a because S is constant on the family (Z in
     im C, the changes of M in Z: M96 Lemma 2, M101 (a), M103 (a)) and v depends on the 3-jet; hence p_9 R A = 0. The
     z^0 rows are killed by R and the z^1 rows land on e_500, e_320, e_140, which lie in Z. R maps the 12 even
     stage-10 monomials onto the 9 odd stage-9 monomials (x^a y^b z^c is hit by x^a y^b z^(c+1)); with the level-8
     columns zero on the earlier rows (T1), the projection to the stage-4..8 rows sends im C onto im C_8, and (2)
     follows.
   - It is a basis-free restatement of M96 Theorem 1 (whose proof is exactly this) and of the first sentence of M96
     Corollary 4 ("rank L = 2 unless some kappa in K is supported on the rows of stages <= 8"). X52 adds the
     identification of those kappa with the left kernel of the stage-8 block C_8, which makes the hypothesis
     "rank L = 2" equivalent to "C_8 is onto" wherever rank C = 26. X52 does not credit Corollary 4.
   - The linear algebra is standard and should be cited, not proved: lambda is the map induced on cokernels by the
     commutative square R A = C T (functoriality of cokernels), and (2) is the right end of the snake lemma for the
     map of short exact sequences (level-8 columns -> all columns -> lower columns) over (stage-9 rows -> all rows ->
     earlier rows): Stacks 07JW (Lemma 10.4.1; abelian categories 010H). It is not a connecting map of a long exact
     sequence. The specific content is the jet identities (T1)-(T3), their face and wall versions, M40 Lemma 1, and the
     surjectivity of R.
   - Check (`ref_transfer_rank.txt`): at all 16 points the level-8 columns vanish on the 19 earlier rows, R is onto,
     rank C = 26, rank C_8 = 19, and rank L = rank of K on the stage-9 rows = dim im p_9 R = 2 = dim Q_9 - dim coker
     C_8. The formula is a tautology of the setup; the run checks the indexing and measures rank C_8 = 19 (the
     `mechanism.md` table says "measured" without a source; this run is one). CLAIM for "C_8 onto" beyond these points.

2. **The strata and the functionals they read** (Sec. 2). **ACCEPTED** as a correct account of 6cde18ab, 634ee970,
   53994033 and f306189d. I re-derived by hand the coefficients of kappa R on l1..l4 (5 kappa_104, 4 kappa_113,
   3 kappa_122, 2 kappa_311), kappa_302 = 3 kappa_122 - 8H kappa_311 from the [x^3 z^3] coefficient, and the face
   formula (3) with its G term (3 (kappa_302 - 3 kappa_122 + 8h kappa_311)). The leading pivots 2688 s, -336 g, 1680 h,
   2240 h s are M63's (G, SB at c = 1; K at c = 2; X0 at c = 3; `swarm/M63/result.md` Sec. 4); the projected rank 2 on
   the z >= 2 rows follows because l1..l4 (supported there) annihilate A and K, X0 carry independent leading terms.
   "F5 is absent because the level-8 block fills the z-free rows" is already the note of 75e0c575 and M96's proof
   (kappa_320 = 0); X52's "factors through z >= 2" is the same fact stated as a factorization. Nothing new here.

3. **The two field containers** (Sec. 3). **ACCEPTED as a summary** of 30948700, 4fdfb117 and dd5bb762 (checked
   against the facts: D_ell = {g s != 0, g (g - 4h + 4s) > 0}; M40 Theorem 2 has no hypothesis on h; Remark C2 uses
   q = 2 nr2 at s = 0). No new content; (3) is correctly called unnecessary for the field implication.

4. **The shear wall: a 13-column Schur chart** (Sec. 4, (4)-(5)). With kappa_6 a unit and rank A_9(0) = 13 at the
   limit, y_hi = J x + t k(g) (t = e7_1 exactly, since k1 and e8_3 have no e7_1 entry), elimination of x on a non-zero
   13-minor gives g^2 t r(g) = -bbar_9(g), with r regular; M94's non-degeneracy (N) sigma_min(A) >= c g^2 along a
   convergent arc is equivalent to r(0) != 0, and then lim g^2 e7_1 = -bbar_i(0)/r_i(0) exists; bbar_9(0) = 0 iff
   the limit low jet is the low part of an (AX0) stage-9 jet; Lemma L's limit is the annihilator of the 13 wall columns
   and r(0). **ACCEPTED (proved; elementary)**, given 68342c39.
   - Re-derived: the row and column operations are bounded with bounded inverses near the limit, A_9 [J | k(g)] is
     equivalent to diag(B, g^2 rbar), so sigma_min(A_9) is comparable with g^2 |rbar(g)|. This is a shorter proof of
     M94's Proposition P than the singular-vector argument, and it proves what 0d44ccda lists as not proved: the
     limit of g^2 e7_1 (and its value). The limit of g e7_1 on class 1 still needs a first-order numerator limit
     (X52 says so). The chart is the real-arc version of X45's two-link coordinates (`swarm/X45/theorem.md`, "y = t
     k(g) + b'", "M = [A_s, E, D]"), which X52 does not cite.
   - **The referee's addition: (N) and rank A_0 = 13 are automatic where h* s* kappa_6* != 0.** Since A k0' = 30 g E
     exactly and A k1 = kappa_6 E + g D (X45 verdicts 2, 4), A k(g) = -30 g^2 D / kappa_6, so r is the Schur residual
     of -30 D / kappa_6 modulo the columns [A_s | E] (whose span is that of A_9(0) J when kappa_6 != 0). X45's exact
     Bareiss run (`swarm/X45/rank.txt`, "strict fifteenth-row Schur residuals on the g*w column") has the 14-minor
     1696708289769976627200000 h^3 s^3 on row (8, (1, 2, 1)) over the 13-th pivot 28278471496166277120000 h^3 s^3:
     the residual entry is the constant 60, identically in y_lo. So r(0) != 0 at every point with h s kappa_6 != 0, and
     (N) holds on every convergent arc ending there; the 12-minor and E give rank A_0 = 13 there as well. Checked with
     a second row source (`ref_N_automatic.txt`, M56's Q-model through M94's referee's reader, not X45's rows): at 12
     random rational points rank A(0) = 13, rank A(0) J = 13, rank [A(0) J | rho0] = 14, rho0 = -30 D(0)/kappa_6
     entrywise, and sigma_min(A(g))/g^2 converges to a non-zero constant as g = 1e-2 .. 1e-6. Level exact (X45's
     residual) plus this proof; my own finding, so it enters the graph as a note, not as a graded entry.
     Consequence: on h* s* kappa_6* != 0 the hypotheses of 0d44ccda (b) and 319e2825 reduce to a convergent bounded
     low jet; this is the real counterpart of X45's p-adic statement "without (N)".

5. **The U35 footprint and the two asymptotics** (Sec. 4, (6) and the paragraph after it). **ACCEPTED as a
   restatement** of 13108f34 (exact over Q, X45 REVIEW verdict 13), 319e2825 and d6cc5cff: d_{k(g)} F5 =
   2240 h s g (3600 P5 / kappa_6) + O(g^2) on the stage-9 variety, P3 in (g, E_5(0,1,0)), the [x^5 z] row read by no
   l_i, the residue 2240 h s rho C on class 2 and the shift 2240 h s rho c' on class 1. Correctly restricted: F1..F4
   keep the bounded representative's limits only for t = O(1/g). The k1-shift remark for the odd quotient restates
   b5b9aa4b's note (M103 verdict 8). Nothing new.

6. **The counts** (Sec. 5). **ACCEPTED** for the arithmetic: I recomputed the per-level parity split
   (floor(n/2) + 3 even, floor((n+1)/2) + 2 odd), the rows k(k+1) and m^2, and the table (even 26/16, 33/28, 40/40;
   odd 26/19, 32/28, 39/44 at stages 8-10; odd excess 9 at stage 10 with four idle directions). The parity split is
   a consequence of the symbol (67e22ac9's hand argument at P = l = 0), which f04ab334 still calls measured. The
   threshold readings (stage-9 cover nonempty, 13abce5a; stage-10 generic validity, fc3ae9bc; margins of two and three)
   are heuristic and labelled so.

7. **Infinitesimal re-centring with pressure** (Sec. 6, first subsection): a stage-(L+1) jet with invariant
   truncation gives v^p in Pi_L^p for M35's Cartesian pressure system with Q. **Accepted in outline.** The steps are
   right: translation by eps e_z keeps the axis-type normalization to first order (grad psi(eps e_z) = eps Hess psi(0)
   e_z = 0; d_z F(0) = 0 since grad F(0) = 2 e_x, so the rescalings are stationary), the Frenet rotation acts on
   covariant equations, and the odd projection retains the velocity of 6770bf8b. It is a sketch of the pressure
   Theorem 2 that X46's referee called "not written" (X46 verdict 4); details (the covariance of the corrected
   residual of M19 under the rotation, the profile centres) are asserted, not written. The pcross dictionary
   (q_v = 2 nr2, the sign of g0) remains open, as X52 says.

8. **The pressure top block** (Sec. 6, second subsection): at the crossing the top harmonic and stream directions of
   level n transfer into z-free rows only and fill them; odd images of ranks 3 (level 8) and 4 (level 9); hence
   rank C_9^p <= 27, rank C_10^p <= 34, coker C_10^p >= 10, and, where rank C_9^p >= 26, a relative odd cokernel
   k_10^p - k_9^p >= 8. **Accepted in outline** (the hand computation), **heuristic** (the count reading).
   - Re-derived: delta u_(n-1) = delta B + grad zeta x e_z - 2k e_z, d_z delta u_(n-1) = grad k, and
     d_z (delta Q)_(n-1) = 2 k_x + 2 k_x + 4 k_x = 8 k_x (harmonic, so the Laplacian kills it); the current term is
     z-free after one d_z and the divergence vanishes. The stream part is M19 Lemma 2 with w = 2 e_y at grad p(0) = 0.
     The crossing is special: M19's generic rank(d_z T_L) = 2 was measured at points with grad p(0) = e_x, not at
     an axis-type point (there u0 is parallel to B0 and grad psi(0) = 0); in vacuum, (T1) and d23b8cb5 (a) show the
     same z-free image at the crossing. Consistent with X46 verdict 2 (coker C_10^p >= 7 from the shape alone): the top block sharpens 7 to
     10. The bounds use M19's Ccal operator and M35's normalization; no pressure odd engine exists.
   - The relative count needs Q_10^p -> Q_9^p onto, i.e. the level-9 columns zero on the rows of stages <= 9: true
     by the weight filtration of M19.

9. **The dimension test** (Sec. 6, third subsection; K10). **Accepted (standard dimension count; heuristic as a
   prediction).** The refinement is right: with expected codimension k_eff on a (d + f)-dimensional base the image
   is proper iff k_eff > f and expected non-empty iff k_eff <= f + d, so k_eff = f + d (a finite set) also localizes;
   k_eff is the relative cokernel when the earlier-stage compatibility is automatic; and generic rank S = 2 does not
   give codimension 2 of {S v = 0} (X52's example S = diag(a, 1), v = (1, 0) is correct). None of this changes
   X46's conclusion for pressure (stage 9 dominant, stage 10 expected empty).

10. **`standard.md`** (citations). Stacks tags checked in the local mirror, one by one:
    - Correct: 00FV (Thm 10.34.1, Nullstellensatz; (2) gives the radical statement over Q), 00T6 (Def. 10.137.5,
      standard smooth), 00T7 (Lemma 10.137.6), 056G (Lemma 29.35.10, smooth is universally open), 0B2L (Lemma
      33.20.4, fibre dimension), 05F7 (Lemma 37.30.1, generic fibre dimension), 0BBZ (Lemma 10.60.12, Krull's height
      bound), 04GG (Lemma 10.153.3; items (2) Hensel, (8) etale retraction), 07QY (Thm 16.13.1, approximation for
      henselian G-rings), 07ZD (Lemma 15.8.8, locally free iff Fitting conditions).
    - Imprecise: "0B28, Sec. 33.16.3" is the section tag; Definition 33.16.3 is 0B2C and Lemma 33.16.6 is 0B2F.
      00U0 is the section on etale maps; the statement used (an invertible square Jacobian) is 00T7 with c = n, and
      the converse presentation is 00U9. 07ZA is "Fitting ideal basics"; rank by minors is 07Z7/07Z8 (Lemmas
      15.8.1-15.8.2) with 07ZD.
    - Missing: the snake lemma 07JW (or 010H) for (2), see verdict 1.
    - Textbooks: Strang, ILA 6th ed., Sec. 3.5 "Dimensions of the Four Subspaces", p. 120: verified (contents page
      in the author's PDF). Mattuck, 18.02 notes M, Sec. 2-3, (14) (A adj A = |A| I) and (18)-(19) (Cramer): verified
      (text of the author's PDF). Birkhoff-Rota, ODE, Ch. 6 Sec. 5 "Normal systems", Example 3 (the Frenet-Serret
      formulas), p. 159: verified (scanned chapter). Horn-Johnson, Topics: Sec. 3.1 "The singular value
      decomposition" starts p. 144 and Sec. 3.3 "Basic inequalities for singular values and eigenvalues" p. 170
      (publisher's contents); the theorem numbers 3.1.2 and 3.3.16(c) and pages 148-149, 178 are unverified.
      Puntanen-Styan in Zhang (2005), Sec. 0.9 with the Aitken formula (0.9.1) and Guttman's rank additivity
      (0.9.2): verified from an excerpt and the abstract; p. 14 unverified (the Springer page needs a login).
      Olver Thm 2.36 p. 110, Edelman-Arias-Smith Sec. 2.3.2 p. 314 (SIAM returned 403), Krantz-Parks Cor. 1.2.7 p. 14:
      unverified. The citations are relevant where used; Olver's prolongation formula is more than the plain Taylor
      shift needs.

11. **`proposals.md`.** Judged item by item (Graph changes and Knowledge changes below say what was done):
    - Adopted: a basis-free companion of 6cde18ab (as the new fact 684e7444, not by editing the frozen statement);
      the rank-L reading via C_8 (notes on 2755f7f2, 6cde18ab); the Schur chart for 0d44ccda (note, with the referee's
      stronger consequence); the pressure top block and re-centring sketch (notes on 67e22ac9, 6770bf8b); the K10
      refinement; K71's pointer; K91's stale "U35 not shown".
    - Already done before X52 (no change): F5's polynomial normalization (f306189d note); U35's exact-over-Q level
      (13108f34, X45 REVIEW verdict 13); kappa_6 = 30 g'(x0) exact over Q (68342c39, M106 REVIEW verdict 10, not
      "grade pending" as X52 writes); [x^5 z] at kappa_6 = 0 (53994033 note, M103 verdict 5); the scopes of 2755f7f2
      and dd5bb762 (four-row form on h g s != 0, whole extension on g s != 0, h = 0 included).
    - Declined (wording only, no decision changes): reorganizing 634ee970 and 30948700/4fdfb117; splitting
      d23b8cb5/ae63ff29/f306189d into "distinct claims" (they are distinct facts already); K45 (its "Method for a
      new wall" already states the test im dM in Z in im C); retiring "three functions on a curve" in K71 (it is
      already qualified by "where rank L = 2").

12. **What is new and what is standard, overall.** New: the identification of M96's rank-L hypothesis with
    "C_8 onto" (small); a shorter proof of M94's Proposition P with the limit of g^2 e7_1 (verdict 4); the pressure
    top block and the pressure re-centring sketch (verdicts 7-8, in outline); the endpoint k_eff = f + d in K10's
    criterion. Standard: the transfer is the map induced on cokernels plus the snake lemma; S is a Schur complement and
    rank M = rank C + rank S is Guttman's rank additivity; the shear-wall estimate is block elimination with singular
    values under bounded invertible factors. The mechanism (verdict 1) is correct but is M96's proof written
    basis-free; it does not, by itself, decide anything new. The open problem is unchanged: emptiness on E_T, on E_A
    and on Z_0's sets V and P.

## Errors and overstatements

1. `result.md` ("Three additions are written with proofs for review") and `mechanism.md` Sec. 1 present the rank
   formula and the explanation of F5's absence as additions. Both are in M96 (Corollary 4, first sentence; the proof
   of Theorem 1) and in 75e0c575's note. Correct: a basis-free restatement with C_8 named.
2. `mechanism.md` Sec. 4 identifies (N) with "a single divided-column test" but does not notice that the test is
   already settled: X45's exact Schur residual is the constant 60 (verdict 4). Correct: (N) holds wherever h s kappa_6
   != 0.
3. `mechanism.md` Sec. 4 and `standard.md` do not cite X45's two-link chart, of which the Schur chart is the real
   version.
4. `mechanism.md` Sec. 5 table: "Rank C_8 = 19 is measured" has no source. Now measured at 8 orbits mod 11 and 65521
   (`review/ref_transfer_rank.txt`).
5. `standard.md`: the tag imprecisions of verdict 10 (0B28, 00U0, 07ZA as pinpoints); the snake lemma is missing.
6. `proposals.md`: "kappa_6 = 30 d_x W(0)/2 ... with its grade pending review" is stale: exact over Q and ACCEPTED
   since 26 Nov (68342c39). Several other proposals ask for changes the graph already has (verdict 11).

## Graph changes

- New fact **684e7444** "Stage-10 transfer at invariant stage-9 jets: lambda(o) = S v, image ker(Q_9 -> coker C_8)
  (X52)" (lemma, group Q2 invariant jets): exact | ACCEPTED (verdict 1), depends on 6cde18ab, 634ee970, 53994033,
  75e0c575, d23b8cb5, f306189d, ae63ff29; a CLAIM entry for rank C_8 = 19 at the tested orbits.
- 0d44ccda "Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P)": a new evidence entry
  (exact | ACCEPTED, covers (b) by the Schur chart with the limit of g^2 e7_1; verdict 4) and a note ((N) and
  rank A_0 = 13 automatic where h* s* kappa_6* != 0, the referee's finding).
- Notes added: 6cde18ab (basis-free form and its standard frame), 2755f7f2 (Corollary 4's hypothesis is "C_8 onto"
  where rank C = 26), 319e2825 ((N) automatic on its stratum), 67e22ac9 (the pressure top block: coker C_10^p >= 10),
  6770bf8b (the Cartesian re-centring sketch), f04ab334 (the parity split follows from the symbol).
- No statement or status changed. Restating 0d44ccda (b) and 319e2825 without (N) (hypothesis h* s* kappa_6* != 0) is
  left to the orchestrator (Open ends).
- `swarm/sw facts check` passes.

## Knowledge changes

- K91 (`mathematics.md`): (N) automatic where h s kappa_6 != 0; the stale "Not shown: why the chain's footprint is one
  row (U35)" removed (13108f34 answers it); evidence line.
- K10 (`mathematics.md`): the count criterion rewritten (relative k_eff, the finite endpoint, transversality at
  zeros, rank S alone insufficient); pressure stage 10 k_eff >= 8 (relative, if rank C_9^p >= 26) from the top block;
  the reopen condition made precise (rank C_10^p <= 34 by the top block).
- K71 (`mathematics.md`): the M96 bullet names the transfer fact and the C_8 reading of rank L = 2.
- `INDEX.md`: the K10 and K91 lines.
- K45: unchanged (verdict 11).
- `attempts.md`: (AX)(i), one line for X52.
- `review_log.md`: a section for this review.

## Ideas and unexplained observations

In `rounds/R11/IDEAS.md`:
- New I111: prove "C_8 onto" (C on the 19 rows of stages 4-8; levels <= 7) as an identity on the strata; then
  rank L = 2 follows from rank C = 26 on E_T, and rank L' = 2 on E_A (M101 verdict 9's missing piece) from rank
  C = 26 there. First test: a symbolic 19-minor, or the rank at M92's certified E_A jet.
- I82 (d): "Proposition P's (N)" removed from the open strata on h* s* kappa_6* != 0 (verdict 4). What is left of
  the real g0-edge (kappa_6* = 0, P5* = 0 with g e7_1 unbounded, unbounded low jets, the corners) is unchanged.
- I102 (pressure Cramer rule, walled by X46): state extended by X52's sharper count (verdicts 7-8); still not to be
  carried over.
- U35: its state now says exact over Q (13108f34 since X45); X52 relied on it.
- Not taken up: X52's "relation of the measured even stage-11 increment to the odd cokernel" is U44, unexplained as
  before (X52's relative count is not compared with it).

## Open ends

- Restate 0d44ccda (b) and 319e2825 with h* s* kappa_6* != 0 in place of (N) and rank A_0 = 13 (verdict 4); the
  orchestrator's call, since it changes two proved statements.
- `standard.md`'s unverified pinpoints (Horn-Johnson theorem numbers, Puntanen-Styan page, Olver, Edelman-Arias-Smith,
  Krantz-Parks): a library check if any of them is ever load-bearing; none is now.
- The pressure top block and re-centring need a pressure odd engine (K10, 67e22ac9 Missing) before they count beyond
  "in outline".
