Last updated 2026-11-26 11:47 by the referee of M98 and M99 (Claude Opus 5.5)

# M99 referee: the residue of F5 at the wall g = 0 (ledger U36), prior-art check without a lane

Short referee of a prior-art check that launched no lane (`rules/REFEREE.md`, last paragraph of "Referee"; the user,
26 Nov: no lane, U35 goes to lane M97 as an exact identity). Batched with M98 (`swarm/M98/REVIEW.md`).

**What I read:** `PRIOR_ART.md`, `MISSION.md`, `prior/res5.py` line by line and its eight logs; `swarm/M94/jetF.py`
(QModel, Jet9.phi6, functionals, polish_ax0), `swarm/M94/review/ref_kg.py` (the exact k(g)), `swarm/M94/REVIEW.md`
verdicts 5-7, 10-11 and Errors 5; facts 68342c39, 0d44ccda, b5b9aa4b, f306189d, 9c93afb9; `rounds/R11/IDEAS.md` U35,
U36, I82.

**How I ran things:** cores 12-15, every run through `swarm/sw run M99` (0.6 GB, 24-38 s per arc). Everything is
numerical (arb midpoints at 300 bits, not intervals). My own route `review/ref99_res.py` uses M94's arc points and
functionals (the tracker, the lift, `jetF.Jet9`; refereed in M94) but nothing of M99's analysis:
- the chain vector is the **exact** k(g) = k0 - (30 g/kappa_6) k1 + 3 h g e8_3 of 68342c39/0d44ccda (k1 and c83 as in
  M94's `ref_kg.py`), not M99's least-squares kernel vector; |A k(g)|/(|A| g^2) stays bounded (0.005-0.2) on every arc;
- C = lim g^2 e7_1 is read off the arc, so the formula is tested as Res F5 = 2240 h s rho C, without the 15th
  condition delta;
- every quantity (g F5, C, 2240 h s rho, m5) is **extrapolated** to g = 0 (polynomial fits through the four smallest
  |g|) instead of compared at the smallest |g|;
- on class 1 the (AX0) stage-9 jet is computed at the h of each of the last three points and extrapolated to the end.
Arcs: 75293- and 24712+ (class 2), 52560- and 50437+ (class 1); logs `review/ref99_res_<arc>.txt`. Rerun of M99's own
script: `res5.py` on 24712+, every number identical (`review/ref99_reruns.txt`). Review 11:30-11:47.

## Verdicts

1. **k0 is invisible to F5 at g = 0** (Sec. 2 item 1): L5(y_lo; 0) . k0 = 0. M99: at most 1.4e-71 relative at every
   point of eight arcs and at random low jets. Mine, at the last point of four arcs: 3e-77, 9e-74, 6e-79, 3e-74 against
   d F5/d e7_1 = 1e3..2e6. **Numerical (to about 1e-70), ACCEPTED as numerical**; as an identity in (y_lo; h, s) it is
   CLAIM (an exact column computation is U35's step, lane M97). Hand reason (heuristic, M99 Sec. 3 item 4): the shear
   x^6 e_y reaches only x-degree >= 4, i.e. among the z-type rows only x^5 z, which no l_i reads.
2. **The first-order footprint of the chain is one read row** (Sec. 2 item 2). Along the exact k(g), (1/g) d_k of the
   z-type rows of Phi_6 tends to 0 linearly in g on xy^4z, x^3yz^2, xy^3z^2, x^3z^3, xy^2z^3, xyz^4, xz^5 (halving with
   g on all four arcs), grows like 1/g on x^5 z, and tends to rho != 0 on x^3 y^2 z. Hence m1..m4 = O(g) and
   m5 -> 2240 h s rho: m5/(2240 h s rho) - 1 = -2e-9 (75293-), -3e-8 (24712+), -2e-6 (52560-), -2e-7 (50437+) after
   extrapolation.
   **Numerical, ACCEPTED as numerical (two constructions of k(g), four plus seven ends).** Why the footprint is one row:
   unexplained (U35, M97).
3. **The residue formula, class 2** (Sec. 2 item 3, Sec. 3 item 1): Res_{g=0} F5 = 2240 h s rho C, C = lim g^2 e7_1;
   with M99's normalisation of the 15th condition (lambda15 . w2 = 1), C = -delta and Res F5 = -2240 h s rho delta.
   - Mine, extrapolated: lim g F5 = -2.917338e2 against 2240 h s rho C = -2.917338e2 at 75293- (relative 3e-11), and
     -4.296038e7 against -4.296039e7 at 24712+ (4e-7). M99: 5e-5..3e-3 at the smallest |g| on four class-2 ends.
   - C = -delta: reproduced by the rerun (same code; 6e-5..4e-4 at the smallest |g|), not re-derived.
   - As a derivation: F5 is affine in y_hi (checked to 1e-68 on every point), y_hi = e7_1 k(g) + O(1) (Proposition P,
     0d44ccda, accepted in outline under (N)), and verdict 1 kills the 1/g^2 term; so g F5 -> C m5 follows once the
     limit C exists (not proved by Proposition P). **Accepted in outline as a derivation (footing: Proposition P in
     outline, verdict 1 numerical, the existence of C); numerical as a measurement (two routes, agreement 3e-11 and
     4e-7).** rho != 0 at all ends measured (seven by M99, four by me); rho has no closed form.
4. **Class 1** (Sec. 2 item 4): F5 -> F5(y0) + 2240 h s rho c', c' = lim g e7_1, y0 the (AX0) stage-9 jet at the end.
   With y0 followed to the end (the jet at the h of each of the last three points, extrapolated): the bounded part
   F5 - 2240 h s rho (g e7_1) tends to -1.633105e2 against F5(y0) = -1.633134e2 at 52560- (1.8e-5), and -2.144853e8
   against -2.144845e8 at 50437+ (3.8e-6). F1..F4 on the arc tend to F_i(y0) as well (to 2e-5 at 52560-; at 50437+
   F4 -> 1.383 against 1.385). **Numerical, ACCEPTED as numerical**; better than M99 measured (Errors 1).
5. **The pole is in l5o, not in Omega** (Sec. 2 item 5): g Omega [x^3 z^3] -> 0 like g, g 2240 h s l5o carries the
   residue (M99's columns); consistent with verdict 2 (x^3 z^3's first-order change is O(g^2)). **Numerical, ACCEPTED
   as numerical.**
6. **Class 3 is not covered** (Sec. 2 item 6): correct as stated (the low jet diverges, e5_1 ~ 1/g, so the affine
   reading fails). No claim to grade; "a simple pole with a three-link chain means two orders cancel" stays unexplained.
7. **The dichotomy through F5 and the reduction to Z_0** (Sec. 3 item 2): near a class-1 end F5 = 0 is solved by
   c' = -F5(y0)/(2240 h s rho), so stage 10 at the wall is F1..F4 = 0 on (AX0)'s stage-9 jets (Z_0, I82), where
   rho != 0; a class-2 end with rho != 0 cannot be approached by stage-10 jets with bounded low jet. **Heuristic,
   accepted as a reading.** It makes M94 REVIEW verdict 11's gap explicit: the reduction needs rho != 0 at the ends,
   class 3, and that every sequence behaves like the arcs.
8. **F5's roles elsewhere** (Sec. 3 item 3): the reading that one block (the z^1 rows, M96's level-8 block) explains
   both F5's absence from the Cramer identities and its pole at the wall. **Heuristic, a reading to be proved.**
9. **Recommendation** (Sec. 6): no lane for U36 alone; the user decided no lane. Agreed.

## Errors and overstatements

1. `PRIOR_ART.md` Sec. 2 item 4: "(1 - ratio about 1.1e3 |g|)" on 52560- and "0.906, 0.961 ... on 50437+ (slower, as
   F4 there, REVIEW Errors 5)". The deviation is mostly the reference, not the arc: y0 was the (AX0) jet over the last
   point's h, and h moves along the arc (at 50437+ the last point's h is 1.245323, the end's about 1.24546; F5 at
   the (AX0) jet changes by about 2.3e5 per 1e-4 in h). With y0 followed to the end the agreement is 1.8e-5 and
   3.8e-6 (verdict 4). Correct statement: "F5 - 2240 h s rho (g e7_1) -> F5(y0_end) on 52560- and 50437+".
2. Same cause in M94's referee (`swarm/M94/REVIEW.md` Errors 5 and verdict 11; the note of b5b9aa4b): "at 50437+ F4
   has not converged at that |g| (1.617 at the (AX0) jet)". 1.617 is F4 at the (AX0) jet over h = 1.245323; F4
   changes there by about -1.7e3 per unit h. At the end's jet F4 = 1.385, and the arc's F4 extrapolates to 1.383
   (`review/ref99_res_50437_plus.txt`). F4 converges; M94's conclusion (F1..F3 far from 0 at that end) stands. Fixed in
   the note of b5b9aa4b; M94's REVIEW is left as written.
3. Sec. 3 item 1: "rho ... presumably rational with denominator kappa_6" is a guess, labelled as such. Not an error.

## Graph changes

- New fact **d6cc5cff "F5 at the wall g = 0 of E_T(R): residue 2240 h s rho C on class 2, F5(y0) + 2240 h s rho c' on
  class 1 (M99)"** (side result, group Q2 E_T, status open): statements (a)-(d) = verdicts 1-4; evidence numerical,
  CLAIM (verdicts 1-4); depends on 68342c39, 0d44ccda, f306189d, M40's engine, python-flint. Placed in `layout.toml`
  after 0d44ccda.
- b5b9aa4b: one numerical evidence entry (covers: F1..F5's limits at two class-1 and two class-2 ends, followed to the
  end; verdicts 2-4); its note's F4 sentence corrected (Errors 2); a pointer to the new fact.
- No status change. `swarm/sw facts check` passes.

## Knowledge changes

- **K91 rewritten** (Lesson, Scope, Evidence; index line): F5's residue at class-2 ends is 2240 h s rho C, and the
  edge reduces to Z_0 only where rho != 0 (verdicts 3, 7); pitfall: compare an arc's limit with the reference object
  at the end (follow its parameters along the arc), not at the last point's parameters (Errors 1-2). Both change
  decisions: the soundness list of I82's reduction, and whether a limit is called "not converged".
- `knowledge/attempts.md`, (AX)(i) section: one line (M99).
- `knowledge/review_log.md`: the section "Short referee of M98 and M99 (26 Nov)".

## Ideas and unexplained observations

- `rounds/R11/IDEAS.md` **U36**: answered numerically, with the formula (M99; this review). What is left: why the
  first-order footprint is one row (with U35, lane M97), a closed form for rho, class 3, the set {rho = 0}. Not to be
  carried over as its own entry: the "why" is U35's (M97); {rho = 0} and class 3 are soundness items of I82's
  reduction (M97's brief lists class 3's kappa_6 and U36 for class 2); carry them over only if M97's review leaves them
  open.
- **U35**: a pointer only (M99's partial finding m1..m4 = O(g), and verdict 2 with the exact k(g)); its state is M97's.
- No new idea.

## Open ends

- For M97 (I82): the reduction to Z_0 holds at ends with rho != 0 (verdict 7); {rho = 0} and class 3 are the
  exceptional sets to check. When M97 evaluates F1..F4 at class-1 ends from arcs, use the (AX0) jet at the end (Errors
  1-2), not at the last point's h.
- Exact versions of verdicts 1-2: a symbolic column computation (M63's `e7_indep.py` one generation further), U35's
  step in M97. No cluster request; nothing pending.
