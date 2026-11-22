Last updated 2026-11-21 20:02 by the brief writer of X40 (Claude Opus 5.5)

# X40 prior-art check: transport of the stage-10 obstruction on the actual stage-9 cover, off the crossing (I20, U11, U10, U9)

Read: `rules/REFEREE.md` ("Prior-art check and brief"), `rules/COMMON.md`, `rules/LANE.md`, `knowledge/INDEX.md` (K7,
K9, K27, K28, K45, K57, K63, K71, tool pitfalls), `knowledge/attempts.md` ((AX)(i)), `swarm/sw facts render --index`
and facts eaaacfba, 7ba570a5, 97381efd, 584ee5f0, f306189d, d23b8cb5, 892a2711, d3987f71, 73f54d5f, fc3ae9bc,
322e3b60, 7a77245e, 80cae07b; `rounds/R9/IDEAS.md` (I3, I20, I24, U2, U9-U12), `rounds/R10/IDEAS.md`;
`swarm/X39/` (`result.md`, `structure.md` Sec. 6-9, `allstage_work.md`, `moving_audit.md` in full, `NOTES.md`,
`REVIEW.md` verdicts 8-15); `swarm/M64/result.md` (Sec. 0, 1, 6, 8-10) and `REVIEW.md`; `swarm/M63/result.md`
(Sec. 5); `swarm/M25/theorem.md` (Sec. 0, 3-6) and `NOTES.md` (its a0-symbolic runs); `swarm/M27/theorem.md`
(Sec. 1-4); `swarm/M37/theorem.md` (Lemma C, Prop. T, Prop. F); `swarm/M46/theorem.md` (Prop. 5);
`swarm/ORCH/WORKING_MEM.md` (M65 is briefed in parallel). Searched `swarm/*/result.md`, `REVIEW.md`, `NOTES.md` and
`swarm/ORCH/` for a0-symbolic runs, "closure of the regular", "a -> 0", "transport", "Fuchsian".

## What is wrong with the question as posed

Judged by substance, three parts of the agreed question are answered or empty, and one object in it is undefined.

1. **Stage 10 at the crossing has no new level.** Every invariant stage-10 row is the x-derivative of a stage-9 row
   (X39 `structure.md` Sec. 6). In the line frame (M64 `result.md` Sec. 6.1) stage L holds the t rows of transverse
   level t at X-order L - 4 - t; levels 1 and 3 determine the four line functions (a, Re m, Im m, s) and leave five
   free low data; the five stage-10 functions are the first X-derivatives of the five level-5 functions. So "a
   solution of the stage-9 line system through the crossing" (levels <= 5 imposed along the line) has the five
   functions vanishing automatically, and "extends consistently" is a question about stages >= 11, where level 7
   enters. M64 Sec. 6.3 already states (AX)(i) as a transport statement: no common zero of the five level-5 functions
   and their first X-derivatives on the 3 + 5 dimensional space of parameters and free data with s0 != 0.
2. **The zero set is (expected) empty.** For s != 0 the five functions have no common zero off a non-explicit proper
   closed Z (fact fc3ae9bc), and the count leaves margin 2 (K9). "Does the vanishing force more conditions along the
   line?" asks about an (expected) empty set. It can be studied only on the obstruction as a function (a section over
   the cover and its neighbourhood off the crossing), on s = 0, or over exceptional parameters.
3. **"The actual stage-9 cover off the crossing" was not defined.** X39's moving families were arbitrary compatible
   4-jets parameterised by a (REVIEW verdict 13), and I20 records that no stage-9 family through the crossing was at
   hand. The natural object is the pointwise invariant stage-L variety of M25's line system at a point of the symmetry
   line with a = a0 != 0 (M25's engine takes a0 as a parameter, `swarm/M25/par_pt.py`), and its degeneration as
   a0 -> 0. Along an actual analytic line solution through the crossing the re-centred jets at x0 + X lie in these
   regular varieties (a(X) = a1 X + ..., 2 a1 = g - 4h + 4s, M27 (E0)) and converge to the crossing jet.
4. **What Theorem 1 needs (reading of this check, to be confirmed by the lane).** M27 Theorem A applies (AX) only to
   the 10-jet of a real-analytic solution (`swarm/M27/theorem.md` Sec. 3, proof). So an analytic version suffices for
   Theorem 1: no real-analytic invariant solution germ at a crossing with g != 0 and s0 != 0. It is weaker than the
   finite (AX)(i) of fact 73f54d5f (X39 REVIEW verdict 10: finite implies formal; the converse needs an extension
   theorem). X39 `moving_audit.md` Sec. 7 calls the finite statement the one "needed for Theorem A"; the proof of
   Theorem A uses less. A transport argument can aim at most at the analytic version; it must say so.

## Closest earlier attempts

- **X39 (round 9; `swarm/X39/`, REVIEW).** Frozen obstruction tower at invariant crossing jets: explicit image at
  every stage (eaaacfba), line and axis lifts (7ba570a5: four of M63's five functionals are d_x-lifts, the fifth only
  on (5h+4s)(g-4h+4s) = 0), finite generation off h = s and its failure on h = s (97381efd). The moving part
  (`moving_audit.md`): the intrinsic first prolongation [Vb + (VA) t] of an affine class, a Schur-chart connection,
  the regular symbol frame through a = 0 and the first mixing (accepted in outline, verdicts 11-12), and on three
  rational families of arbitrary compatible 4-jets the jump of the image at a = 0 whose saturated limit is the
  zero-strain image (CLAIM, verdict 13; U11). Stopped: frozen lifts omit the affine source and the motion of the
  image; (T) and (F) restate the common-zero problem (verdict 10); next tests listed in `moving_audit.md` Sec. 8
  (items 2-6: pool levels with the lower block, affine source, an actual stage-9 solution) were not run.
- **M64 (round 9; `swarm/M64/`).** The line model is the jet model in the gauge u = N/W with one first-order T-D
  syzygy (d3987f71); a parameter-free dictionary between line unknowns and M63's fibre columns (892a2711); the count
  model (levels 1, 3 determined; five free low data; stage 9 square, stage 10 = the first X-derivatives of the five
  level-5 functions). The dependent direction F = (2h+s) G - s SH is "the remnant of the free function a(X) of the
  symmetric family", caught one stage later with pivot h s. Stopped: the count says which stage has excess, not why
  it is empty.
- **M25 (rounds 4-5; fact 7a77245e).** The regular chart a s h g k != 0: a vector field on a 12-dimensional phase
  space (k, k', k'', k''', h, h', h'', g, g', g'', a, s), pivots s a, h a, h a^2, level 5 = five constraints;
  (P_G) at a generic line point (four parameters, seven unknowns) stated at stage 11; slice runs and cluster
  decision runs with a0 symbolic (`NOTES.md` lines 100-135, job G1). Never: the degeneration of the regular varieties
  as a0 -> 0.
- **M27 (round 5).** (L13) is Fuchsian at a = 0; Lemma F: unique continuation of the symmetric family from
  s = s' = U = U' = 0, induction j >= 2, universal indicial factors; Remark 3: at a != 0 the same computation gives
  nothing at leading order. The Fuchsian structure off the symmetric family (s0 != 0) is not written anywhere.
- **The axis (M32 Lemma 5, M37 Lemma C, Prop. T, Prop. F, M40 Theorem 2, M63 d23b8cb5).** Stage 10 at the crossing
  is the axis re-centring condition M(y) xi(y) = 0; the axis motion keeps a = 0 but leaves the invariant sector
  (X39 verdict 10). Nothing new is expected along the axis beyond M40/M63.
- **M42, M43, M46, M49 (round 8).** Generic validity by properness: the closure of the stage-9 cover at infinity in
  the jet coordinates, leading systems and embedded lengths (M46 Lemma E, Prop. 5: on h0 = s0 a sheet escapes to the
  cusp z5). This is the closest earlier work in method: a degeneration of the cover analysed by leading-order systems.
  The degeneration a0 -> 0 is the same kind of analysis in another direction.
- **M65 (being briefed in parallel, cores 12-15).** (AX)(i) over R from the five functionals, U4, R10 I10, and I24
  (the census of triples and quadruples). X40 must not do I24 or real-sign questions.

## What is new

- The pointwise invariant stage-L varieties at regular line points near the crossing, and how they degenerate onto
  the crossing cover (first test below): never computed.
- The stage-10 obstruction as a function on these actual varieties, and its limit at a0 = 0 compared with M63's
  F1..F5 (with the affine source): X39 had only arbitrary 4-jets and no source.
- A line-frame reading of U11 (whether X39's jump is an artefact of the jet frame's filtration by frozen levels, or a
  property of the actual varieties) and of U9, U10 through the degeneration.
- Not new: closure of the unknowns along the line (M25), stage 10 as the x-derivative of stage 9 (X39, M64), the forms
  (T) and (F) (X39), the regular-chart finite closure (X39 verdict 8), the axis re-centring (M40, M63).

## Expected failure mode

- **Restating K71.** If the regular stage-9 varieties degenerate onto every sheet of the cover, the transported
  stage-10 condition at a0 = 0 is again "five functions vanish on the cover", perhaps with F5 read as the a-derivative
  (residue) of a regular-side function. Likely; still a structural explanation of U11 if it comes out cleanly.
- **The zero-strain limit.** If U11 holds on actual jets, the regular side sees at leading order only F1..F4 and a
  coordinate functional; the strain information (Omega) sits one order higher in a0, and the transport reproduces M63.
- **Cost.** Global saturations with a0 symbolic did not finish in 3 GB already at stage 9 (below). The lane must work
  by leading-order systems and successive division by a0 (the Fuchsian division), one parameter point and one sheet
  at a time, not by global eliminations.
- **Over-reading samples.** One parameter point mod p is a CLAIM; isolated exceptional parameters are invisible (K20).

## Cheapest decisive first test

The question behind I20 that decides whether the lane has an object to work on: **how do the actual regular
stage-9 varieties degenerate onto the crossing cover as a0 -> 0?** If they did not reach the cover, or reached it
continuously, the transport question would be empty or trivial. Run at stage 9, p = 65521, k0 = 1, (h0, g0, s0) fixed,
a0 symbolic, with M25's pointwise engine (the same `pjet2.Eng2` with automatic parameter guards as
`swarm/M25/par_pt.py`; outputs redirected into this directory). All numbers are exact mod p at single parameter points:
**CLAIM** (one prime, no second engine). Scripts and logs in `prior/`.

1. **Crossing cover reproduced** (`t1_export.py 9 3 5 7 65521`, `t1_sing.py ... plain`; log
   `t1_crossing_count_L9_3_5_7.txt`, 4 s). At a0 = 0 the engine leaves 7 conditions in M25's line-derivative
   coordinates (k1, h1, k2, g1, g2): dim 0, vdim 536, M31's and M43's degree, in a different set of variables.
2. **The regular chart** (`t1_export.py`, 77 s, about 0.8 GB). With a0 symbolic the only parameter pivots met are a0
   and a0^2 + 1 (M25 Prop. 5's pivots s a, h a, h a^2 and 1 + a^2 at fixed h, s). The stage-9 system is 8 conditions
   of 2864-4381 terms in the 7 regular free coordinates (k1, h1, k2, h2, k3, g1, g2) = M25's (k', h', k'', h'', k''',
   g', g''), of rank 5 (M25: a 2-dimensional fibre over each regular point).
3. **Exchange of coordinates** (`t5_crossing_vals.py`; log `t5_crossing_vals_L9_3_5_7.txt`). At the crossing the
   regular free coordinates h2 = h'' and k3 = k''' are determined: polynomials in (k1, h1, k2, g1, g2) with 14 and 24
   terms (eliminated at stage 7; also h3, a2, a3). In exchange two more top coordinates stay free: at stage 9 the free
   top coordinates are (g5, k6, h6, g6, k7, h7) at the crossing against (h6, g6, k7, h7) on the regular chart. Fibre
   dimensions agree (0 + 6 = 2 + 4): two low directions of the regular fibre become two top directions at the
   crossing.
4. **Leading-order collapse** (`t6_degeneration.py 9 65521 <points>`; log `t6_degeneration_L9.txt`, about 80 s per
   point). At a0 = 0 all eight regular stage-9 conditions reduce to scalar multiples of ONE polynomial, and that
   polynomial is exactly the crossing's h2-relation h2 - h2_cross(k1, h1, k2, g1, g2) (identity mod p). Same at
   (3, 5, 7), (2, -3, 5), and on the special planes h = s (3, 5, 3), 5h + 4s = 0 (4, 3, -5) and g - 4h + 4s = 0
   (a1 = 0; (3, -16, 7)). So the crossing system is not the a0 = 0 specialisation of the regular one (rank 1 there)
   but its a0-adic limit.
5. **Fuchsian division** (`t7_division.py`, log `t7_division_L9_3_5_7.txt`; `t8_division_loop.py`, log
   `t8_division_L9_3_5_7.txt`). Dividing out the order-0 relation (f_i' = (c_1 f_i - c_i f_1)/a0, exact), the next
   leading forms are all multiples of the crossing's k3-relation modulo the h2-relation. Iterating (S-pairs between
   pivots not processed, so only an upper bound for the limit): conditions 1-5 give new leads at a0-orders 0, 2, 1, 3,
   3, every one in the crossing ideal (stage-9 conditions plus the h2- and k3-relations). The iteration was stopped
   after 43 min before conditions 6-8 and the final dimension test.
6. **What did not fit**: the global closure (`t1_sing.py ... sat`: Singular `sat` by a0 (a0^2 + 1), killed after
   12 min to free the cores; `t2_slice_curve.py`, the same on a curve cut by two random slices, killed; `t4_local.py`,
   a standard basis in the ordering (ds(1), dp(7)): out of memory at 3 GB after 6 min). `t3_initial.py` (leading forms
   of the generators only) gives a hypersurface: uninformative, superseded by item 4.

What this says. The "actual stage-9 cover off the crossing" exists and is computable at a point in minutes, and its
degeneration onto the crossing is a Fuchsian division: the crossing's relations appear order by order in a0 (the
h''-relation at order 0, the k'''-relation at order 1, further crossing relations at orders 2-3), while the regular
fibre trades two low directions for two top directions. This is the nonlinear, actual-jet counterpart of X39's
frozen observations (rank changes of the fibre block at a = 0, the jump of the image): an explicit mechanism, and the
place where the transport of the stage-10 obstruction has to be computed. Caveat for the lane: the closure of the
low-coordinate projection at a0 = 0 has dimension >= 2 wherever it is non-empty (principal ideal theorem), while the
crossing cover is finite in these coordinates; limits with diverging top coordinates exist, and the jet closure must
keep the top coordinates (the engine eliminates them with pivots a0, a0^2 + 1).

Reproduce (repository root, cores 4-7): `swarm/sw run X40 swarm/X40/prior/t1_export.py 9 3 5 7 65521` (writes the two
`.ms` files into `prior/` or `$X40_OUT`; the committed ones have sha256 prefixes 0e4d1507 (a0 symbolic) and b557d54f
(crossing)); then `X40_OUT=swarm/X40/prior swarm/sw run X40 swarm/X40/prior/t7_division.py
swarm/X40/prior/t1_asym_L9_3_5_7_p65521.ms 9 3 5 7 65521`; `X40_OUT=<scratch> swarm/sw run X40
swarm/X40/prior/t6_degeneration.py 9 65521 3,5,7 2,-3,5 3,5,3 4,3,-5 3,-16,7`.

## Required reading

- `knowledge/INDEX.md` and K71, K28, K45, K7, K9, K27, K57, K63 in full; `knowledge/attempts.md` (AX)(i).
- Facts: f306189d, d23b8cb5, 584ee5f0, eaaacfba, 7ba570a5, 97381efd, 892a2711, d3987f71, 7a77245e, 73f54d5f,
  fc3ae9bc, 322e3b60, 80cae07b.
- `swarm/X39/moving_audit.md` (in full), `structure.md` Sec. 6-9, `result.md`, `REVIEW.md` verdicts 8-15.
- `swarm/M64/result.md` Sec. 0, 1, 6, 8-10; `swarm/M63/result.md` Sec. 4-5.
- `swarm/M25/theorem.md` Sec. 2-6; `swarm/M27/theorem.md` Sec. 1-3; `swarm/M46/theorem.md` Lemma E, Prop. 5.
- `rounds/R9/IDEAS.md` I20, U9-U12, U2; this directory's `prior/`.

## Recommendation

**Launch**, re-scoped. The first test found an object (the regular stage-L varieties near the crossing) and a
mechanism (the Fuchsian division with an exchange of two low for two top directions) that no earlier lane had, and the
stage-10 transport can be computed on it with the same tools at one parameter point. It is the natural place to
explain U11 (and to look at U9, U10) on actual jets. The likely outcome for (AX)(i) is a restatement of K71, with
F5 located at a higher a0-order; that is acceptable for an exploration lane if it is said plainly.

What the brief gave up or changed against the question, and why:
- "Does a solution of the stage-9 line system with the five functions vanishing at a = 0 extend consistently?" is
  dropped as posed: stage 10 has no new level (the five vanish automatically along such a solution), and the set
  where they vanish with s0 != 0 is empty off a non-explicit closed set and expected empty everywhere. It is replaced
  by the obstruction as a function on the degenerating regular varieties, and by stages >= 11 along formal line
  solutions.
- "The actual stage-9 cover off the crossing" is defined (pointwise regular varieties V_L(a0)), with the first test's
  numbers.
- The target is split: what transport can reach is at most the analytic version (AX)(i)^an, which suffices for
  Theorem 1 by the proof of M27 Theorem A (to be confirmed by the lane), not the finite (AX)(i).
- I24 and real-sign questions are excluded (M65); the axis is optional (M40, M63 cover it).
- Global saturations are excluded (they did not fit in 3 GB at stage 9); the lane works by division and leading-order
  systems at one point.
