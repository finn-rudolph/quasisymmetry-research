Last updated 2026-11-26 08:28 by the prior-art checker of M95 (Claude Opus 5.5)

# M95 prior-art check: I27, full-jet closure at singular crossing fibres

Question (the orchestrator and the user, 26 Nov; `rounds/R11/IDEAS.md` I27): smooth crossing fibres add no closure
condition (e6dbe69f). At the singular fibres (h0 = 0; the non-reduced fibres of M68's branch locus B; s0 = 0 for
(ii-a)), can the closure of the regular locus (a0 != 0) of the jet scheme be smaller than what the stages at the
crossing cut out, and so give a necessary condition the stages do not see? What is the geometry there, and what does
it say about how the finite stages capture (or miss) what a real quasisymmetric field must satisfy (U2)?

Measured on cores 12-15 with `swarm/sw run M95` (3 GB), msolve 0.11.0, python-flint, M25's engine (`swarm/M25/pjet.py`,
`slice.py`, as in X40's `full_jet_arc.py`). Scripts in `prior/`; outputs in `prior/runs.txt` (reproduced by `prior/run_all.sh`) and `prior/c0_scan_p53.txt`. Evidence words as
in `rules/COMMON.md`. About 30 min of computing.

## Answer in brief

- **At stage 9 the question is answered: there is no hidden closure condition at any singular fibre tested, and a
  dimension count shows there can be none wherever the crossing locus has its expected dimension.** The proposed
  first test ran at 2 points of B, 4 (ii-a) jets on s0 = 0, 4 symmetric jets on s0 = 0 and 3 jets on h0 = 0 (table
  below).
- **The test as proposed asks the wrong closure.** "Rank 37 of the 56 raw rows in the 43 fibre columns" tests the
  frozen slice ((h0, g0, s0) fixed). That slice does not bound an analytic solution, whose re-centred jets move h, g,
  s (X40 REVIEW verdict 11). The relevant closure is that of the **total** family: the 47 columns of the 43 fibre
  coordinates and h0, g0, a0, a1 (a1 stands for s0 by (E0)). Where the two differ, they differ instructively:
  - at a point of B (a fold of the cover) the frozen rank is 36, yet the total family is smooth and a0 is a
    submersion on it;
  - at h0 = 0 the frozen slice really excludes the jet (the frozen family lies inside a0 = 0 there), yet the total
    family is smooth with a0 a submersion: the jet continues once the parameters move.
- **Why (Lemma K, Sec. 3).** By the T-D syzygy the stage-9 ideal has at most 37 local generators near a0 = 0. The
  count holds uniformly with the parameters free, not only on frozen fibres. So in the total family A^47 every
  component through a crossing jet has dimension >= 10. Where the crossing locus has its expected dimension 9, no
  component can hide in a0 = 0: the jet lies in the closure of the regular jets.
  - This holds for every finite fibre, reduced or not, so all of B and the escape cone D are covered over C, not only
    the points tested.
  - Over R one needs smoothness of the total family (total rank 37), which holds at every non-symmetric jet tested.
- **Where closure could still bite.**
  - (a) Excess components of the stage-9 crossing locus. The one found is the symmetric family L on s0 = 0 (dimension
    12 against 9). Its jets are symmetric, so it is irrelevant to (AX). Its first-order picture is consistent with
    L being the a0 = 0 slice of a smooth 13-dimensional family.
  - (b) Stages >= 10. There the crossing locus keeps 6 free top coordinates while the total family's generic
    dimension drops by about 5 per stage (heuristic count), so Lemma K is silent. But no non-symmetric stage-10
    crossing jet is known to exist ((i) and the (ii-a) first target hold at every point computed). For (AX) this is
    vacuous unless a point of Z is found.
- **For U2 and the "why".** Closure adds nothing at stage 9, and stage 9's failure sets (E_T) lie over reduced fibres
  (M68 T3; confirmed here in a second engine), so closure does not repair stage 9. What repairs it is contact: stage
  10 is the X-derivative of the five level-5 functions (M64, X39, X40 Sec. 5). The finite stages at the crossing
  already contain the contact conditions. Closure (any curve, not a prolongation) is weaker, and at expected-dimension
  points it is automatic.
- **Recommendation: do not launch I27 as posed.** The findings stay here. Two follow-ups are cheap and worth having:
  - a short referee reading of Lemma K and the rank table, to extend e6dbe69f and rewrite K72 (frozen against total);
  - a "reopen if" for I27: a non-symmetric jet that every computed stage admits.
  If the user wants an explanatory lane on this theme anyway, `MISSION.md` carries a re-posed brief (the boundary
  geometry of the stage-9 cover at h0 -> 0, s0 -> 0 and B, and closure at stage >= 10). It is exploration, Fable, and
  overlaps M94 at s0 -> 0.

## 1. Closest earlier attempts (by substance)

| Lane | What it did | What came out | Files |
|---|---|---|---|
| X40 (R9) | bounded full-jet closure at fixed (h0, g0, s0); actual arcs; bounded-input images | e6dbe69f: at a smooth 6-dim crossing fibre the frozen family is smooth over a0 (37 generators, rank 37); five fibres mod 65521 reduced (CLAIM); the scope table: only a closure exclusion of the TOTAL family implies analytic nonexistence (verdict 11). Not tested: h0 = 0, s0 = 0, non-reduced fibres | `swarm/X40/result.md` Sec. 1, 6-7; `closure_audit.md`; `REVIEW.md` v1, v2, v11, Errors 3 |
| M68 (R10, prior art) | monodromy, escape cone D, branch locus B of the stage-9 cover | S_536; B about 0.8/p of the points, not a cone; non-reduced points (632, 45, 269) mod 1009, (1, 12, 17) mod 53; E_T's point (1, 3, 39) mod 53 over a reduced fibre (T3) | `swarm/M68/PRIOR_ART.md` T1-T3; `REVIEW.md` |
| M70 (R10) | M40's model on h = 0 | 11 even equations in 10 unknowns: crossing jets only over a curve C0 (26 of 900 points mod 31, one jet each); ET0 (24 in 23) | fact 841e645a; `swarm/M70/REVIEW.md` v5 |
| M52, M61's referee | (ii-a) chart AN on s0 = 0 | V9 has 338 jets over (h0, g0), [1, 6, 18, 86, 227] at (3, 5); 332 on g0 = 2h0 (pcross) | `swarm/M52/result.md` Sec. 2; `swarm/M61/review/ref_runs.txt` Sec. 3-4 |
| M64 | T-D syzygy; stage 9 square, stage 10 first excess | d3987f71 (over Q[h0, g0, s0, 1/g0]); U2/U12 | `swarm/M64/REVIEW.md` v1, v11 |
| M92 (prior art) | E_A on s0 = 0 | E_A = E_T's trace on s = 0 (argument, K88) | `swarm/M92/PRIOR_ART.md` |
| `rounds/R10/STRATEGY_i.md` Sec. 3 | ledger | "U11 with I26, I27 is the only entry that could add a necessary condition not contained in the stages" | |

Nobody had run I27's test (R9 I27, R10 I27, R10 shortlist B.1). Nobody had separated frozen and total closure at a
singular fibre, nor stated the dimension count below.

## 2. The first test (run): ranks of the 56 raw rows at crossing jets of singular fibres

`prior/rank_test.py P h0 g0 s0 [--guard nr2]` runs M25's crossing engine (constant pivots) at (h0, g0, s0) mod P. It
finds the F_P-rational crossing jets with msolve (`-P 1`; degree with multiplicity against distinct points shows
non-reducedness) and, at each jet with the tops at 0, computes the rank of the 56 raw rows linearised in:
- r_fib: the 43 fibre columns (X40's test);
- r_fa: plus the a0 column with s0 frozen (the a1 chain by (E0));
- r_par: the 43 plus h0, g0, a1 (the total crossing slice a0 = 0);
- r_tot: all 47.
r_low is the Jacobian rank of the crossing conditions in the low coordinates (reduced at the jet iff it equals their
number). Control: at (3, 5, 7) mod 65521 the rational sheet is X40's ((k1, h1, k2, g1, g2) = (-5071, -14401, -19003,
-31682, -27849)), orbit degrees 1, 4, 10, 13, 81, 197, 230 (as X40 and M63), ranks 37 / 37 / 37 / 37.

| fibre (mod p) | what it is | fibre (M25's engine) | jets tested | r_fib | r_fa | r_par | r_tot |
|---|---|---|---|---|---|---|---|
| (632, 45, 269) mod 1009 | B (M68) | degree 536, 535 distinct: one double point, F_p-rational (r_low 4) | the double point | **36** | 37 | 37 | 37 |
| (1, 12, 17) mod 53 | B (M68 T3) | 536 / 535 | double point (r_low 4); two simple sheets | **36**; 37, 37 | 37 | 37 | 37 |
| (1, 3, 39) mod 53 | E_T's point (M40, M68 T3) | 536 reduced (M68 T3 confirmed by a second exporter) | rational sheet | 37 | 37 | 37 | 37 |
| (3, 5, 0) mod 65521, nr2 != 0 | (ii-a) chart AN | 338 reduced, orbits [1, 6, 18, 86, 227] = M52's at (3, 5) (second engine) | rational jet | 37 | 37 | 37 | 37 |
| (5, 10, 0) mod 65521, nr2 != 0 | g0 = 2h0 (U31) | 332 reduced (= pcross, M61 ref_runs Sec. 4; second engine) | 3 rational jets | 37 | 37 | 37 | 37 |
| (12345, 6, 0) mod 65521, nr2 != 0 | (ii-a) | 338 reduced, orbits [64, 274] | none rational | - | - | - | - |
| (3, 5, 0) mod 65521, no guard | s0 = 0 whole | dimension 4 in the 7 low coordinates (+ 6 tops = 10), top-dimensional part inside nr2 = ni2 = 0 (L), a graph over (h3, g1, g2, g4) | 4 jets of L (`prior/s0_excess.py`) | **33** | 33 | 34 | **34** |
| (0, 5, 7), (0, 11, 13), (0, 1234, 4321) mod 65521; (0, 5, 7) mod 1009 | h0 = 0, generic | **no crossing jet** (msolve UNIT); the engine keeps 10 low coordinates and 7 free tops (5 and 6 elsewhere) | - | - | - | - | - |
| (0, 46, 1), (0, 49, 1), (0, 25, 2) mod 53 | h0 = 0 on M70's curve C0: the scan of the 8 lines s0 = 1..8 mod 53 (`prior/c0_scan.py`, `c0_scan_p53.txt`) found 8 points (about 1/p of them, a curve), one jet each (two at (0, 38, 8)) | one reduced jet each (r_low 10) x 7 free tops | the jet, at the first three | **36** | **37** | 37 | 37 |

All CLAIM (exact mod p, one engine (M25's), one solver for the fibres; second-engine agreement where marked).
Unfinished: `prior/c0_search.py` (C0 on s0 = 7 with g0 symbolic) was stopped after about 10 min. msolve was at
1.7 GB and rising, and the wrapper reported no time-out, so most likely it hit the 3 GB cap. With g0 a variable
almost no pivot is constant. The scan mod 53 (`c0_scan.py`) replaced it.

What the ranks say. X40's count: at most 37 local generators near a0 = 0. That bound needs only the syzygy, which
holds over Q[h0, g0, s0, 1/g0] at every line point with B0, W0 != 0 (d3987f71; X40 REVIEW verdict 1 and Errors 3).
So rank 37 in a set of columns means the scheme is smooth in those coordinates, of dimension (number of columns) - 37.
- **B (folds).** The frozen family (with a0) is smooth of dimension 7, but a0 has a critical point on it (r_fib 36 <
  r_fa 37). Frozen bounded arcs exist only like a0 = c x^2, with one sign of a0 on the real side.
  - The total family is smooth of dimension 10, and a0 is a submersion on it (r_par = r_tot = 37). So there are
    bounded analytic arcs with a0 as the parameter, the parameters moving.
  - The crossing slice is smooth of dimension 9. The cover X -> A^3 is smooth over the branch point and only its
    projection folds.
  - The proposed criterion "r_fib = 37" fails at a fold, and nothing is hidden there.
- **s0 = 0, the (ii-a) jets.** These are frozen-smooth points (X40's lemma applies). The total crossing slice is
  smooth of dimension 9 there, with a 6-dimensional fibre tangent (43 - 37). So the projection to (h0, g0, s0) has
  rank 3 (étale): exactly one sheet of the 536-sheet cover passes through each such jet and continues across
  s0 = 0. M52's 338 jets are the s0 -> 0 limits of 338 of the 536 sheets (CLAIM at 4 jets). This is the jet-side form
  of M92's "E_A is E_T's trace on s = 0" (K88).
- **s0 = 0, the symmetric family L.** L is excess: it is 10-dimensional in the frozen fibre (expected 6) and
  12-dimensional in the total crossing slice (expected 9).
  - Tangent dimensions at its jets are 11 (frozen with a0) and 13 (total), each one more than L, with a0 not constant
    on the tangent space (r_par = r_tot).
  - This is what a smooth 13-dimensional family with L as its a0 = 0 slice would give (the symmetric jets along the
    line). Rank 34 < 37 means the total family is singular there or excess, so the tangent space alone proves
    nothing. Lemma K does not apply here.
- **h0 = 0.** At generic (0, g0, s0) there is no stage-9 crossing jet, so **all 536 sheets escape to infinity as
  h0 -> 0**. The closure of X meets {h0 = 0} in pure dimension 8 or not at all, and only over C0 is there a jet.
  - Over the curve C0 (M70) there is one jet, with a seventh free top (k5, h5 free instead of g5). At its jets
    r_par = 37: the total crossing slice is smooth of dimension 9, which is more than its h0 = 0 part (8), so the C0
    jets lie on the closure of X.
  - The projection to (h0, g0, s0) has rank 2 there (9 - 7). Heuristic reading of three points: near C0, X's closure
    looks like an affine chart of the blow-up of the parameter space along C0. Its exceptional coordinate is like
    (s0 - c(g0))/h0, which sits in (k5, h5). One sheet blows down onto C0 near each of its points; the rest escape,
    with (k5, h5) growing like 1/h0.
  - That rate may be the 1/|h| factor of U28 (the stage-10 rows on E_T(R) scale like g^2/|h|): a lead for M94.
  - The frozen slice at a C0 point is smooth of dimension 7 and equals its own crossing fibre (r_fa = 37 with
    r_fib = 36: 44 - 37 = 43 - 36). **In the frozen slice the C0 jets are not limits of regular jets.**
  - The total family is smooth with a0 a submersion (r_par = r_tot = 37): they are limits once (h, g, s) move.
  - This is the clearest instance of X40's warning that frozen closure is the wrong closure.
  - B and C0 give the same four ranks but opposite frozen conclusions; r_low tells them apart.
    - At B the low point is a double point (r_low 4 of 5), so the frozen crossing fibre is 6-dimensional and a0 has a
      critical point on the smooth frozen 7-fold.
    - At C0 the low point is reduced (r_low 10 of 10) with 7 free tops, so the crossing fibre is the whole frozen
      7-fold.

## 3. Lemma K (the dimension count; hand argument, unrefereed)

**Lemma K.** Let q be a stage-9 crossing jet (a0 = 0, k0 = 1, g0 != 0) of M25's line system and Σ ⊂ A^47 the total
stage-9 family near q (the 43 fibre coordinates, h0, g0, a0, a1). Suppose the crossing locus C = Σ ∩ {a0 = 0} has
local dimension <= 9 at q. Then q lies in the closure of Σ ∩ {a0 != 0} (Zariski, hence also in the classical
topology over C). The same holds in a frozen slice ((h0, g0, s0) fixed, A^44) if the crossing fibre has local
dimension <= 6 at q.

*Proof.* Near a0 = 0 the ideal of the 56 raw rows is generated in the local ring at q by 37 elements: the 28 T rows
and 9 D rows, by the syzygy (d3987f71), valid as a polynomial identity in all jet coordinates with B0, W0, g0 units
(X40 REVIEW v1, Errors 3). By Krull's height theorem every minimal prime has height <= 37, so every irreducible
component Y of Σ through q has dimension >= 47 - 37 = 10 (frozen: 44 - 37 = 7). Since dim_q C <= 9 (frozen: 6),
Y is not contained in {a0 = 0}, so Y ∩ {a0 != 0} is dense in Y, which contains q. QED.

- **Scope.**
  - Every point over which the crossing fibre is finite (times the 6 free tops): all of B and of the escape cone D
    with h0 g0 s0 != 0 (finite vdim, by upper semicontinuity of fibre dimension), the generic fibres, and the (ii-a)
    jets on s0 = 0 (isolated in their frozen fibre).
  - At C0 (h0 = 0) the hypothesis holds by the measured r_par = 37 at the three jets tested.
  - It fails on L (dimension 12).
- **Over R** one needs more: if r_tot = 37 at a real q, Σ is a real-analytic 10-manifold near q and a0 is not
  identically zero on it, so q is a limit of real regular jets; if also r_par = 37, a0 is a submersion and there are
  bounded real-analytic arcs with a0 as the parameter. At every non-symmetric jet tested both hold.
- **What it adds to e6dbe69f.** Closure needs no smoothness, only the dimension; non-reduced fibres are covered; and
  frozen closure differs from total closure (folds; h0 = 0).
- **Versatility.** The same count works wherever a syzygy bounds the generators near the special fibre (the (AX0),
  (AX_p) and general (AXG) line systems), and it answers the closure question by the dimension of the special
  fibre alone.

## 4. Stage >= 10: why Lemma K is silent there, and why that does not matter now

M25's engine at (3, 5, 7), stage 10 keeps the 5 low coordinates and again 6 free tops (g6, k7, h7, g7, k8, h8): the
tops "move upward" (X40 Sec. 5).
- **Krull bounds at stage 10.** X40's counting method at stage 10 gives 24 harmonic and 28 line generators (levels
  1, 3, 5 at X-orders up to 5, 3, 1; the syzygy holds at every stage, d3987f71) in 53 + 4 coordinates. So the total
  family has components of dimension >= 5. Heuristic: by the persistent-plus-transient count 5 + 6 + 4 - 10 = 5 the
  regular family has about that dimension.
- **Why Lemma K is silent.** A nonempty stage-10 crossing locus has dimension >= 6 (the tops alone). A total component
  can lie in a0 = 0, and closure can cut the crossing locus.
  - At least it constrains the free tops, which higher stages at the crossing also fix.
  - Whether it constrains the low data beyond every finite stage is open (formal against convergent: no Artin
    approximation for differential equations; X40 Sec. 5-6).
- **Why it does not matter now.** The only stage-10 crossing jets known are symmetric: (i) holds at every point
  computed, and the (ii-a) first target as well (CLAIM mod p); M88/W11ALL is a stage-11 unit on all of h0 g0 s0 != 0
  mod 65521 (CLAIM, unrefereed). So stage >= 10 closure could matter only at a point of Z, of which there is none.
  This is the honest "reopen if".

## 5. What this says about U2 and about "why the stages capture what a field must satisfy" (heuristic)

Three conditions hold on the jets of an analytic solution at the crossing:
- (a) every stage at the crossing (the Taylor coefficients of T, D at x0);
- (b) closure (the crossing jet is a limit of regular jets);
- (c) contact (those regular jets are the prolongation of one solution).

The stages already contain (c) infinitesimally: stage L + 1 is the X-derivative of stage L, and for the level-5
functions e(X), stage 9 is e(0) = 0 and stage 10 is e'(0) = 0. (b) without (c) is weak. At stage 9 the system is a
local complete intersection (the syzygy), so (b) is automatic wherever the crossing locus has its expected dimension
(Lemma K). Hence the U2 pattern:
- stage 9 is square: five level-5 equations in five low unknowns, a finite cover;
- it "fails" on exceptional curves (E_T), and those curves lie over reduced fibres (M68 T3; E_T's point mod 53
  again here), where Lemma K leaves closure nothing to add;
- stage 10 repairs it with five contact conditions: the first excess.

The repair is contact, not closure. I27 cannot explain why stage 10 is empty. That question stays with U2's count
and the five functions (K63, K71).

## 6. Expected failure mode (of a lane on I27 as posed)

It would re-run frozen rank tests, find rank < 37 at folds and on h0 = 0, and need deformation analyses that Lemma
K and the total ranks already give. It would then face the symmetric L, where closure is a real question that no
part of (AX) depends on, and stage >= 10, where no non-symmetric crossing jet exists to test. Payoff for (i): none.

## 7. Required reading (for any follow-up)

- Facts e6dbe69f, d3987f71, 841e645a, dd5bb762, 5b284e96.
- `swarm/X40/result.md` Sec. 1, 5-7; `closure_audit.md`; `REVIEW.md` verdicts 1-2, 11, 13, Errors 3.
- `swarm/M68/PRIOR_ART.md` T2-T3.
- `swarm/M70/REVIEW.md` verdict 5.
- `swarm/M92/PRIOR_ART.md`.
- K72, K78, K88.
- `rounds/R11/IDEAS.md` I27, U2, U31; `rounds/R10/STRATEGY_i.md` Sec. 3.
- This file and `prior/`.

## 8. Recommendation

**Do not launch I27 as posed.** At stage 9 it is answered by the first test and Lemma K: no hidden condition at B,
at the (ii-a) jets or on h0 = 0. At stage >= 10 it is vacuous for (AX) until a non-symmetric crossing jet survives
the computed stages. What the brief had to give up: the frozen criterion "rank 37 = continues" (replaced by the total
ranks and the dimension count), and the hope that closure explains U2 (it does not; contact does).

Proposed instead (the orchestrator decides):
1. A short referee reading (Opus, about an hour) of Lemma K, the rank table and the three readings: B = folds;
   (ii-a) jets = limits of 338 of the 536 sheets; h0 = 0 = total escape with C0 on the closure. Then:
   - e6dbe69f gets a companion fact ("no stage-9 closure condition at quasi-finite crossing fibres; frozen and total
     closure differ at folds and on h0 = 0");
   - K72's scope line is rewritten;
   - I27 is closed with a "reopen if" (a non-symmetric jet that every computed stage admits, or a stage-10
     generator count that makes the crossing locus expected-dimensional).
2. The observation "all 536 sheets escape as h0 -> 0, the C0 jets are their limits" is new as a statement about the
   cover (M70 has the h = 0 side). It may help M88's T2 (ET0) to know that (i) on h0 = 0 is a question on the
   closure of X over C0. Note for M88, not a lane.
3. If the user wants an explanatory lane on this theme anyway: `MISSION.md`, a re-posed exploration brief.

Overlap with running checks: M94 (I56/U28, edges of E_T(R)) shares the s0 -> 0 edge. The 338-of-536 reading here
is the jet side of that edge: pass it to M94's brief. M93 (lifting (i)'s mod-p unit): no overlap.
