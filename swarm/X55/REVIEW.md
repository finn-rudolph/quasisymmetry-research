Last updated 2026-11-27 15:43 by the referee of X55 (Claude Opus 5.5)

# X55 review: Theorems G, G* and their real-geometric steps (review lane, cluster 5)

Read in full: `MISSION.md`, `realgeom.md`, `gaps.md`, `proposals.md`, `result.md`, `NOTES.md`, `projected_rank.py`,
`projected_rank.txt`. Sources checked against: M36 `cert9.py`, `jetsys.py`, `theorem.md` (Prop. 3, Sec. 5); M66
`result.md` (Sec. 2.1, 4.2, 6) and `REVIEW.md` (verdicts 2, 3, 6, 12, 13); M32 `theorem.md` (Lemma 2, Cor. 3, 4,
Lemma 5, Prop. 6); M37 `theorem.md` (Lemma H, Lemma C, Prop. F, Sec. 4); M23 `theorem.md` (Sec. 0, Lemmas 1, 5);
`swarm/ORCH/referee_round3.md` (M23, M32, M36, M37); `swarm/X53/REVIEW.md` (verdicts 4, 7, 12, 14); the facts
6493f896, 313adedb, af717400, 57782af9, 1da07e86, d9e8e3c6, a9af98f1, 2a32ce71, 58ff8e19, cdb49a21, e3a277c0,
a3061058, 1be56361, eed8cb38; K5, K20, K21, K28, K33; `rounds/R11/STRATEGY.md` Sec. 3.

Reruns (workstation, cores 8-11, `swarm/sw run X55`):
- the lane's `projected_rank.py` on both jets, unchanged: identical output to `projected_rank.txt` (5.7 s and 4.9 s);
- my own engine `review/ref_rank.py` (below), four runs, 13-14 s each: `review/ref_rank_{a,ell}.txt` (cert9's chart,
  harmonised by labels only: `review/ref_frozen_{a,ell}.json`, written by `review/ref_dump_labels.py`) and
  `review/ref_rank_own_{a,ell}.txt` (the engine's own chart).

## Verdicts

1. **Moving second jets at stage 9** (`realgeom.md` Sec. 5, `projected_rank.py`, `result.md` first item). At each of
   M36's certified real stage-9 jets A (hyperbolic, det Q = -0.0042) and E (elliptic, det Q = 1.032), the stage-9 set
   in axis-type normal form is near the jet a 26-dimensional analytic manifold, and the differential of its projection
   to the second jet q = (P, T, u11, u12, u21), and of (c, x~, y~) with c = d^3/W^2, has rank 3. Hence E_9 contains
   real-analytic arcs along which the second jet moves, also with c fixed and also with det Q > 0, and by truncation
   the same holds for E_L, 3 <= L <= 9. **ACCEPTED (exact, computer-assisted)**, relative to M36 Theorems 4, 4'
   (referee_round3 M36, ACCEPTED: the root in the Krawczyk box, and through Prop. 3 that the 680-equation square
   system cuts out the stage-9 set) and python-flint's arb. "Locally a 3-manifold" (rank exactly 3 nearby) needs in
   addition that the fibre over the levels <= 6 is 23-dimensional at every nearby jet, which is M66 verdict 3
   (ACCEPTED, exact) on W0 sigma eta != 0. The refutation itself needs only rank >= 1.
   - Lane's proof checked line by line: the IFT identity (1 - C) U = R with C = 1 - Y g_z, R = -Y g_a at the root;
     enclosures of g_z, g_a on cert9's box contain the values at the root; the Neumann tail
     ||C||^2 ||R_j|| / (1 - ||C||) is a correct column bound; the coordinate dictionary (P = 2 chi_020, T = -chi_110,
     u11, u12, u21) and scalings match cert9; d, y, c and their differentials are right (W = -4y at kappa = 1, M32
     Lemma 2 (d)). The row-basis matrices A_n of Prop. 3 depend only on the fixed 1-jet, so Prop. 3 holds at every
     nearby jet, not only at the root; this is what makes the zero set of G the stage-9 set near the root.
   - **Independent cross-check (decisive claim).** `review/ref_rank.py` is my own engine, written from the guide's
     Definition 4.1: all 765 equations, the exact Jacobian of the bilinear system (self-checked against residual
     differences on 101 columns), its own row choice, and W, d computed from their definitions (W = B.(grad F x
     grad G), d = det Hess_perp psi with grad psi = B x u), not from the formulas. It encloses the full Jacobian on
     a box of radius 1.01e-40 lam^8 (contains cert9's box) and solves a 680 x 680 block in ball arithmetic; with
     dim T = 26 (M36) this gives T = ker J and the tangent as a graph over the parameters. Results: residual of the
     stored jets 1.6e-59 and 2.2e-58 (the regression value of `qslib`); at cert9's chart the minors agree with the
     lane's to all printed digits (A: second jet -0.00037720007327536, (c, x, y) -4.7711686552602e-9; E: 0.65993181760838
     and 0.047427830884174, the last up to the row order the lane's pivoting chose); in the engine's own chart rank 3
     is certified again for q and for (c, x, W) at both jets. Numerically the 5 x 26 derivative of q has singular
     values ending ... 1.3e-2, 1.6e-16 (A) and ... 0.55, 9e-17 (E): rank exactly 3, as the fibre statement says.
     The full 765-row Jacobian has s_681/s_1 = 1e-16: the stage-9 scheme is reduced at both jets (numerical). (My
     first version added one term of the u-columns three times and disagreed with the lane; a column check against
     residual differences found the bug, and that check is now built in.)
   - What it changes: M36's C1 (rank 3 of the second-jet projection, float64 at 16 jets) is now exact at A and E;
     af717400's "not expected at L = 9" becomes "false for 3 <= L <= 9" (new fact 395fa4f1 below; af717400 stays
     open, being "for some L"). No status of an existing fact changes. It does **not** refute M37's Corollary F'
     (first-integral form): with the four integrals of M37 Prop. F, M37 measured rank 3 of dI on the tangent at 16
     jets (CLAIM, float), so the fixed-integral fibres there may be the 23 fibre directions only; X55's negative
     concerns c alone.

2. **No moving arc iff finite image** (`realgeom.md` Sec. 2). For L >= 3 the following are equivalent: E_L contains no
   real-analytic arc with non-constant second jet; Z_L = pi_2(E_L) is finite; dim Z_L <= 0; also for E_L restricted
   to det Q > 0. **ACCEPTED (proved; standard semialgebraic geometry).** Z_L is semialgebraic (Tarski-Seidenberg,
   Coste Thm. 2.3); a finite decomposition of E_L into Nash cells (C^infinity semialgebraic manifolds diffeomorphic to
   open cubes) on each of which pi_2 is constant or has a non-zero derivative somewhere, and a chart line through
   such a point, give the arc; the converse is connectedness. Nothing in it is specific to our systems: Prop. Z's
   hypothesis is exactly finiteness of the guarded second-jet image (X53 verdict 7 had the easy direction). Citation
   errors: Errors 1. The remark that the elimination ideal of a guarded lift gives the scheme-theoretic image (Stacks
   056A) and may contain images of complex jets is right.

3. **Weaker sufficient inputs at fixed first integrals and per-c weights** (`realgeom.md` Sec. 3, first and third
   paragraphs). (a) If for every c0 the set {(x~, y~)(j) : j in E_L, c(j) = c0} is finite, the conclusion of Theorem G
   holds (c is constant on an axis: W' = d' = 0, M37 Lemma H (ii), and dilation invariant; (x~', y~') != 0 where
   S != 0, Remark H.5). **ACCEPTED (proved).** By verdict 1 this input is false at stage 9 as well. (b) If the joint
   image of (c, p) (and any further integrals) has dimension <= 1, only finitely many c0 are bad: **ACCEPTED**
   (Coste Cor. 4.2, checked). (c) The weight of G*.1 may depend on the axis through c: it suffices that for every c0
   some a != 0 makes {A + a x~' E = 0} empty on the strained jets with c = c0; with w = exp(a x~ + b y~) each
   strained jet excludes one line of (a, b) (as (x~', y~') != 0), so a finite image of (A/E, x~', y~') at fixed c0
   suffices. **ACCEPTED (proved)**; I re-derived the stationary equation A/E + a x~' + b y~' = 0 and the invariant
   case (y~' = 0, a != 0 still needed).

4. **The guarded maximum** (`realgeom.md` Sec. 3, second paragraph). On a closed axis with W != 0 and S not
   identically 0, the analytic function f E / kappa^2, f = (P/kappa)^2 + (s1/kappa)^2, has a positive maximum (on a
   strained open arc (P, s1) is not identically 0 by M32 Cor. 4); there f > 0, E > 0, so the normal-form jet lies in
   E_L, and f A + E Df = 0. Hence "no real stage-L jet in E_L with f A + E Df = 0" implies the closed-axis conclusion
   of Theorem G; (AXG'_L) implies it trivially; it contains no jet of symmetric type, invariant or not. With the extra
   factor (P^2 + T^2)/kappa^2 the maximum lies where eta != 0 unless P = T vanish identically on the axis (zeros of an
   analytic function on an arc are isolated), i.e. in M66's regular chart W0 sigma eta != 0. **ACCEPTED (proved) as an
   implication**, the same proof as M37's Theorem G* (ACCEPTED) with a non-negative weight that is positive at the
   maximum. D(P/kappa) = P' + s1 P and D(s1/kappa) = s1' + s1^2 at kappa = 1 checked; the explicit normal-form
   polynomial of Df (P', s1' in level-3 coefficients) is not written, so the test is not yet runnable. Recorded as a
   note on a9af98f1 (not a new fact: no lane is set to test it; IDEAS I113).

5. **Closed axes with P = T identically 0** (`realgeom.md` Sec. 4).
   - **Periodic Riccati: ACCEPTED (proved).** With P = T = 0, M37 Lemma H (vii) gives x' = x^2 - y^2 + d, y' = 2xy; at
     a minimum of |y| > 0 on the closed axis x = 0 and |y|'' = 2 (d - y^2)|y| >= 0, so d > 0: the axis is elliptic.
     (Equivalently: z' = z^2 + d has no periodic orbit in the half-plane unless d > 0.)
   - **Reduction to M23 Lemma 5: accepted in outline.** The chart (F, G, chi mod l) (inverse function theorem;
     injectivity near the compact axis), Lemma C (u = d_chi, psi = psi(F, G)), the Hamiltonian reading of
     V = (G d_F + H d_G)/F for mu = (F/W) dF ^ dG (I checked i_V mu = -d psi and that mu is the flux form on the
     section), the flattening of the density and the analytic isochore Morse lemma at the definite critical point
     give B/F = d_chi + Lambda'(I) d_theta, volume F^-1 dI dtheta dchi, B^flat = d chi, |B| independent of chi: vacuum
     Boozer coordinates with g = 1, psi = r^2/2, nu = Lambda'(0) != 0, eta != 0 (kappa > 0), analytic in (X, Y, chi).
     M23 Lemma 1 (i) identifies its P, T with the transverse Hessian of the potential, the same P, T as here. Lemma 5
     then excludes non-constant curvature; constant curvature with tau = -nu/kappa^2 != 0 cannot close. Footing:
     M23 Lemmas 1 and 5 are accepted in outline (referee_round3 M23), and the dictionary between this chart and X28's
     conventions (the chart angle theta absorbs the helicity N; eta = 1 scaling) is sketched, not written. For
     ACCEPTED: an exact re-derivation of M23's Q3 on P = T = 0 and a written dictionary (X55 Next step 1).
   - Scope, as the lane says: a statement about closed-axis **fields**; the real eta = 0 stratum stays inside the
     pointwise inputs (AXG'_L), (A*_L), (A^a_L) and af717400.

6. **The chain from the field to the jet sets** (`realgeom.md` Sec. 1). **Accepted** as bookkeeping; each step agrees
   with the record: W constant on the axis and C^1 suffices (X53 verdicts 4, 7; e3a277c0, a3061058); the normal-form
   jet curve is analytic (kappa > 0; Teschl); (x~', y~') from M32 Lemma 2 and Remark H.5 (re-derived:
   (x/kappa)' = (-2 y s2 + s1 x)/kappa, (y/kappa)' = 3 y s1/kappa); the maxima of E/kappa^2 and exp(a x~) E/kappa^2
   (M37 Sec. 4, a9af98f1); Cor. 3 and det Q = -(P^2 + T^2) < 0. Nothing new beyond Sec. 2-4; "Standard" and
   "specific" are labelled correctly.

7. **Certificate frameworks** (`realgeom.md` Sec. 5, first and last paragraphs). M36's step is Krawczyk's theorem
   (Rump Thm. 13.3, checked: S(X, x~) in int(X) gives non-singularity and a unique root) plus the specific Prop. 3;
   M66's non-extension holds for every stage-9 jet with the regular guards in its full-coefficient box and for all
   completions of its six-jet (the six coefficients are constant on the fibre). **Correct**, and the same scope as
   cdb49a21 ("a neighbourhood of each, not quantified"); no change.

8. **`gaps.md`.** "No gap in the implications" agrees with verdicts 2-6. The five corrections:
   (1) re-centring is pointwise, not a statement about curves: **real, not new** (X53 verdict 12 (c), already in
   af717400's note); the example t^2 v = t is a correct illustration.
   (2) the normalised rate of P + u11 is -2 s2 (T - tau) + u11 (P + u11): **real, not new** (referee_round3 M32,
   "Proposition 6: accepted in outline ... rate is misstated"; 58ff8e19 uses the corrected x~'). No fact affected.
   (3) G* normalisation: **partly.** M37 G*.1's literal "maximum of w E gives D(w E) = 0" is itself a valid (different)
   test along a fixed axis; it is inconsistent only with its own "instead of A = 0" and "the condition is the same"
   for w = w(c), which need w E / kappa^2, the form the graph and M66 use. No fact affected. "Codimension one" (M37
   Sec. 4) and "a pencil of 2-folds" (M66 Sec. 6.3, 58ff8e19) are expected dimensions, not checked on the stage-L set
   (A vanishes identically on the invariant locus): **real**; 58ff8e19's note corrected. The 44 sampled a* are
   already labelled heuristic in 58ff8e19. That (A*_L) and (A^a_L) keep non-invariant symmetric-type jets is true
   (their scope), not a correction.
   (4) scope of samples and certificates: **real, mostly restating** cdb49a21 and K5; the reading of M66's case IV
   ("only for arcs with eta = 0 identically" is about the field implication; the pointwise (AXG'_10) contains all of
   IV) is correct.
   (5) field-to-jet converse, Artin approximation: correct caution; Rond's section is mis-cited (Errors 2).

9. **`proposals.md`** (see Graph changes, Knowledge changes). Adopted: af717400 (stage 9, the equivalence), the new
   fact, the first-integral and weight variants (notes), the eta = 0 reduction (note, in outline), 58ff8e19's wording,
   K5, K21. Not adopted: restating 6493f896, 313adedb, d9e8e3c6, a9af98f1 with a C^1 witness and W != 0 on the whole
   axis (already notes from X53's referee; statements are frozen and a restatement adds nothing); "elliptic-only
   refinement" (M37 has (A*_L, ell); trivial restriction); cdb49a21 / 1be56361 scope (already "not quantified");
   K20, K28, K33 (wording; no decision changes); R11 STRATEGY Sec. 3 already says "expected two-dimensional set".

10. **Citations.** `swarm/sw stacks check` on `realgeom.md`, `gaps.md`, `proposals.md`, `result.md`: one tag, 056A
    (Example 29.6.4, "If A -> B is a ring map with kernel I, then the scheme theoretic image of Spec(B) -> Spec(A) is
    the closed subscheme Spec(A/I)"), used exactly so. Books and papers (checked on the authors' PDFs, arXiv, the
    journal's PDF, a GDZ scan of Artin, a library contents scan of Krantz-Parks):
    - verified as used: Axler-Bourdon-Ramey 2nd ed. Thm. 1.28, p. 21; Teschl Thms. 4.1-4.2 (both p. 113; complex
      domain, real by restriction); Coste (arXiv:2611.31550v1) Thm. 2.3 (p. 26), Thm. 2.6 (p. 28), Sec. 3.3.1,
      Thm. 3.20 (p. 58), Thm. 4.1 and Cor. 4.2 (p. 62); Rump, Acta Numer. 19 (2010), Thm. 13.3; Krantz-Parks 2nd ed.
      Sec. 2.3 "The Implicit Function Theorem", p. 35 (contents only; the theorem text not seen); Artin, Invent. Math.
      5 (1968), Thm. (1.2), p. 277; Anastassiou arXiv:2609.21417v4 Lemma 3.3, p. 5 (assumes dx ^ dy and a minimum;
      the lane does the density flattening and the sign change itself, as Remark 3.5 (ii) there does).
    - wrong place: Coste Sec. 3.1.3 and Cor. 3.8 as sources for Nash cells and curve selection; Rond Sec. 5.2
      (Errors 1, 2).
    - unverified: Milnor, Ann. Math. Studies 61, Lemma 3.1, p. 25 (Sec. 3 "The curve selection lemma" starts on p. 25
      by the publisher's contents; cited only for comparison); do Carmo Sec. 1-5, p. 19 (helix; a standard
      consequence of the fundamental theorem of curves); Bochnak-Coste-Roy, *Real Algebraic Geometry*, Prop. 2.9.10
      (Nash cells) and Prop. 8.1.8 (Nash functions are analytic), which I name as the right source for Verdict 2;
      Vey, *Sur le lemme de Morse*, Invent. Math. 40 (1977), the classical analytic isochore Morse lemma.

## Errors and overstatements

1. `realgeom.md` l. 75: "Coste ... §3.1.3 (Nash cells), Cor. 3.8 and §3.3.1". Sec. 3.1.3 is "The finiteness theorem"
   (Thm. 3.10). Cor. 3.8 (p. 48) is the stratification into cells diffeomorphic to (0,1)^d (with the remark after
   Thm. 3.6 that they can be taken Nash), not curve selection, which is Thm. 3.13 (p. 55) and gives only a continuous
   semialgebraic curve. Coste defines Nash manifolds as semialgebraic C^infinity submanifolds and never says
   "analytic"; that Nash maps are analytic needs BCR Prop. 8.1.8 (unverified). The argument is unaffected.
2. `gaps.md` l. 51: "Rond ... §5.2, Thm. 5.30 and Remark 5.31". Sec. 5.2 is nested approximation in the algebraic
   case (a positive result); Thm. 5.30 and Remark 5.31 are in Sec. 5.4.2, p. 176, and Thm. 5.30 is a positive
   strong-approximation theorem for differential polynomials; the failure the lane means is Remark 5.31 (n >= 2 over
   R[x] or Q[x]) and, for nested equations, Sec. 5.3 (Gabrielov).
3. `realgeom.md` l. 29: Teschl "pp. 113-114": both theorems are on p. 113. Cosmetic.
4. `result.md` l. 5, `NOTES.md` l. 5, `realgeom.md` l. 189: "exact, internally checked" was accurate for the lane;
   after this review the rank claim is independently cross-checked (verdict 1).
5. `proposals.md` l. 15: "Replace 'a pencil of 2-folds'" also for R11 STRATEGY Sec. 3: STRATEGY already says
   "expected two-dimensional set"; only 58ff8e19 needed it.

No mathematical error found in the lane's own arguments.

## Graph changes

`swarm/sw facts check` passes (0 errors; its one warning, 0e3b3ff8, is outside this review).
- **New 395fa4f1 "(AXG'_9) for curves"** (finite statement, group (AXG'_9), refuted): E_9 contains real-analytic arcs
  with moving second jet; evidence exact, ACCEPTED (verdict 1); the lane's script and the referee's engine and logs
  are its files; `depends_on` python-flint (M36's certificate enters through the note, as in cdb49a21, since
  57782af9 is refuted); layout after af717400.
- **af717400** "(AXG'_L) for curves (M66 Prop. Z)": `missing` rewritten (false for 3 <= L <= 9 by 395fa4f1; open for
  L >= 10); note: the equivalence with finiteness of the second-jet image (verdict 2) replaces "a finite second-jet
  projection suffices".
- **313adedb** "Theorem G for curves of jets (M66 Prop. Z)": note on the weaker fixed-first-integral input (verdict 3)
  and that it fails at stage 9 with c alone.
- **a9af98f1** "Theorem G* with an odd weight": note on the per-axis weight a(c), two-parameter weights, the guarded
  weight f and the factor |eta|^2/kappa^2 (verdicts 3-4), and the closed-axis eta = 0 case through M23 (verdict 5, in
  outline).
- **58ff8e19** "(A^a_L) (odd weight)": "a pencil of 2-folds" made "expected" (verdict 8 (3)).

## Knowledge changes

- K5 (`knowledge/mathematics.md`): lesson and scope rewritten: the curve form (Prop. Z's input) also fails at stage <= 9,
  exactly, with c fixed too; Prop. Z's input is finiteness of the guarded second-jet image; evidence and index line.
- K21 (`knowledge/methods.md`): "never a branch" replaced: a point certificate of a square system with frozen
  parameters also certifies the local branch through it (IFT) and, by interval minors, the local rank of any
  projection; a patch still needs a parametric inclusion; evidence and index line.
- `knowledge/attempts.md`, section (AXG'_10): new line for X55.
- `knowledge/review_log.md`: section "Referee of X55".

## Ideas and unexplained observations

- I113 (`rounds/R11/IDEAS.md`): a certified (c, x~, y~) patch of Y' around E for the closed-axis tests (the guarded
  stationary function f A + E Df, (A^a) with a per-c weight, M66's 14 functionals), built from the IFT chart of
  verdict 1. Source: X55 Next steps 2; this review.
- Not followed (no entry): certifying M37's rank-3 claim for the four first integrals of Prop. F at A and E with the
  same engine (cheap, but two points decide nothing for Corollary F').
- No IDEAS entry of the round was tried by X55.

## Open ends

- The smallest next steps are X55's two: (1) exact re-derivation of M23 Lemma 5 and a written dictionary from the
  analytic flux chart to X28's conventions (would make verdict 5 ACCEPTED); (2) I113.
- No cluster requests; no unfinished runs.
