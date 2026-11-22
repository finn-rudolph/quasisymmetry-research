Last updated 2026-11-22 16:16 by the referee of M73 (batch short referee of M68, M69, M73; Claude Opus 5.5)

# Review of M73: stage 10 along the E_T branches (R10 IDEAS I41; prior-art check, no lane)

M73 is no lane. Its prior-art check (`PRIOR_ART.md`, `prior/`, `MISSION.md` with a contingent brief) answered I41 with
its first test and recommended no launch. This is the short referee that `rules/ORCH.md` ("A lane's life", step 2)
asks for before its findings enter the graph or the knowledge base, batched with M68 and M69 (the user's approval of
22 Nov; the orchestrator added M73). The referee's scripts and logs are in `review/`.

**What I read:** `PRIOR_ART.md`, `MISSION.md`, every script and log in `prior/`; `swarm/M63/e4_functions.py`,
`e5_core10_match.py`, `result.md` Sec. 5-7; `swarm/M70/result.md` Sec. 2.2, 3, 6 and `REVIEW.md` verdicts 3, 6, 8;
`swarm/M67/REVIEW.md` verdicts 5, 8, `review/ref_census_logs.txt`, the census logs `swarm/M67/prior/census_p43.txt`
and `rounds/R10/cluster_out/M67_CENQ/M67_30083361.txt`; facts f306189d, c6e4bc52, dd5bb762, 29d8475f, 13aaadad,
09dced9c, c9108d5f; R10 IDEAS I28, I41, U14, U19; K63, K71, K73.

**How I ran things:** a `git archive` copy of HEAD 5cced4a (the scripts' directories; their code is unchanged since
M73's base 08401087) with `swarm/M73/prior` copied in (M73 is untracked at that commit), one core (`taskset -c 9`),
`ulimit -v` 3 GB, the repository's `.venv`; commands in `review/rerun.sh`, about 25 min on one core in all.
- T0 (`regen_branches.sh`, 8.5 min on one core): Q-model 88ab5152..., EC9 a9099964..., composed N 88922cc7..., both
  branch pickles byte-identical to M73's (sha256 29a34dd7..., fa2604e9...); Jacobian rank 11 of 11, residual 0 mod
  t^8192 at both points (`review/ref_t0_regen.txt`).
- T1, T2, T3 rerun: every block of M73's logs reproduced line for line up to times (`review/ref_t1_t2.txt`,
  `review/ref_t3.txt`).
- Own legs: a control at the second prime (M67's pair hit (1, 20, 22) mod 53) in T1 and T2; three perturbed jets in
  T2; M63's two-engine identification (`e4_functions.py --save`, `e5_core10_match.py`, unchanged) at both E_T slices,
  read at the E_T jets (`review/ref_e4_e5.txt`, `review/ref_f_from_core10.py`, `.txt`); the two jet-count mismatches
  of T3 (`review/ref_mismatch.py`, `.txt`); whether a triple jet is a double point of its fibre
  (`review/ref_double_point.py`, `ref_double_control.py`, log `ref_double_point.txt`).

## Verdicts

1. **T0: the two E_T branches from git.** M70's pipeline regenerates both Newton branches to t^8192 from git, with
   M70's recorded hashes. **ACCEPTED (exact mod 43, 53; a rerun of M70's ACCEPTED pipeline, fact 29d8475f).** Nothing
   new: it only makes M73's inputs reproducible.

2. **T1: F1..F5 at both E_T jets, M40's engine (M63's formulas).** At (23, 26, 11) mod 43 and (1, 3, 39) mod 53 the
   E_T jet is the only F_p-rational orbit of the 536 jets, and F = (35, 8, 40, 33, 6) mod 43, (31, 10, 5, 6, 11) mod 53:
   each F_i is non-zero there; no F_i vanishes at any of the 536 jets of either slice; rank [A|b] = 8 > 7 = rank A at
   every orbit. **ACCEPTED (exact mod 43 and mod 53, relative to M40's engine), rerun identical.**
   - The formulas in `t1_points.py` are M63's (`e4_functions.py`) unchanged (read side by side); M63's own run at the
     two slices (`review/ref_e4_e5.txt`) gives the same zero pattern and checks at every orbit that the F_i do not
     depend on the free and level-9 coordinates and that "all F_i = 0" agrees with the rank test.
   - Matching: the branch's t = 0 jet gives (nr2, ni2) = (23, 7) and (49, 4) through nr2 = -e3_3 - 2hs, ni2 = -e3_1
     (M70 REVIEW v3); recomputed by hand from the start jets in `review/ref_t0_regen.txt`. Unique, since each slice has
     one degree-1 orbit; and a real test of the dictionary, since a wrong one would miss that orbit's (nr2, ni2)
     (chance about 1/p^2). T3's ET rows confirm it from the other side (CORE10's jet with these (nr2, ni2) exists and
     M40's orbit with them has dim Pi = 1, v in Pi).
   - Controls: M73's two are census hits (`swarm/M67/prior/census_p43.txt`: pair (2, 26, 17), tripB (12, 2, 2), both
     mod 43); there exactly one jet has F1 = F2 = 0, resp. F1 = F2 = F3 = 0. Mine at the second prime: M67's pair hit
     (1, 20, 22) mod 53 (`rounds/R10/cluster_out/M67_CENQ/M67_30083361.txt`): exactly one jet with F1 = F2 = 0, (nr2,
     ni2) = (19, 14), and CORE10 puts core[5] = core[8] = 0 at the same jet (T2). The evaluator sees zeros where the
     census puts them, at both primes.

3. **T2 and the second engine.** CORE10's stage-9 core with (nr2, ni2) fixed has exactly one point at each E_T slice,
   and core[5], core[6], core[8], core[9], core[17] are non-zero there: (29, 28, 18, 24, 41) mod 43, (26, 30, 7, 1, 32)
   mod 53. With M63's identification rerun at the two slices (minimal polynomials of nr2 + 7 ni2 equal in both engines,
   degree 536; F1..F4 = explicit constant combinations of core[5, 6, 8, 9] as functions on all 536 points, verified on
   every point), CORE10's row values give F1..F4 = (35, 8, 40, 33) mod 43 and (31, 10, 5, 6) mod 53, equal to M40's
   (`review/ref_f_from_core10.txt`). **CLAIM (exact mod 43 and mod 53 at two points, two engines for F1..F4; F5 in one
   engine).** As a statement about E_T: two points, one prime each.
   - What T2 alone shows: F1 and F2 (constant multiples of core[8], core[5], fact c6e4bc52) non-zero in a second
     engine, and the five-row vector non-zero; F3, F4 lie in span(core[8], core[9]) and span(core[5, 6, 8, 9]), so
     non-zero rows alone do not show them non-zero. My e5 leg closes that for F3, F4. F5 has no CORE10 counterpart
     alone (core[17] is F5 plus a multiple of Omega F3, M63 Sec. 6; again "F5 not in span CORE10" at both slices), so
     F5 != 0 rests on M40's engine only (Errors 1).
   - Perturbed controls (mine): nr2 -> 24 or ni2 -> 8 at (23, 26, 11) mod 43, nr2 -> 50 at (1, 3, 39) mod 53: CORE10
     has no point. Rows 5, 8 vanish at both pair jets, rows 5, 8, 9 at the tripB jet, as the census says.
   - Side observation of M73 (rows 7, 10, 11, 13, 14, 16, 18 zero and rows 12, 15 equal to rows 5, 6 at all four
     points): consistent with M63's "non-zero normal forms [5, 6, 8, 9, 12, 15, 17], rank 5" (`review/ref_e4_e5.txt`).

4. **The reading of the valuations (Answer 2-3).** "For a regular function on a curve the valuation at a smooth point
   is 0 iff it is non-zero there, infinite iff it vanishes on the component; so none of F1..F5 vanishes identically on
   the two components of E_T through the known points." **ACCEPTED (proved; elementary), relative to verdicts 2-3.**
   - It needs less than stated: F_i(P) != 0 at a point P of a component already excludes F_i = 0 on it; the branch,
     its smoothness and the series are not needed (M73 says "no series arithmetic is needed"). F_i is a regular function
     on E_T near P: a polynomial in the stage-9 jet and (h, g, s) (F5 in the form 2240 h s l5o - Omega R3), independent
     of the free coordinates (M63, checked at every orbit in `review/ref_e4_e5.txt`), and EC9's pivots are monomials,
     units at these points. Smoothness (fact 29d8475f) only makes "the component through P" unique.
   - "Each functional alone excludes the branch" is correctly limited to a formal neighbourhood of P; it is the generic
     case and names no subsystem. Right.
   - Answer 3: Z_i = E_T ∩ {F_i = 0} is finite on these components (a non-zero function on an irreducible curve), and a
     stage-10 jet over them lies in Z_i with the other four vanishing too (container dd5bb762 with f306189d, h g s != 0).
     Right. "A pair excludes E_T iff E_T ∩ {F_i = F_j = 0} is empty, expected (two conditions on a curve)":
     **heuristic**, correctly labelled as an expectation.
   - The cost estimate for Z_1 ("EC9, N [w; v] = 0, F1, guard: 13 equations in 13 unknowns"): **heuristic, plausible.**
     M70's square system is 11 equations in 11 unknowns over h (Jacobian rank 11 of 11 at both points, T0); F1 and the
     guard with h and the guard variable as unknowns give 13 in 13. Zero-dimensionality also needs the chart rank C' = 4
     (M70 REVIEW Errors 7: the kernel form keeps positive-dimensional fibres where rank C' < 4), which M73 names. F1 in
     M70's core coordinates (stage-10 rows composed with EC9) was never built: checked, M70's Q-model stops at stage 9.

5. **T3: M67's 17 triple-hit jets are transversally rigid.** At every triple hit of M67's census (7 tripA, 10 tripB,
   11 primes 31-113) the triple jet is F_p-rational, unique, and has rank C = 26, rank M = 28, dim Pi = 0 in M40's
   engine; no jet over any of the 17 points is on H; the two E_T controls give dim Pi = 1, v in Pi. **CLAIM (exact mod
   p at 17 points, relative to M40's engine and CORE10), rerun identical (4 min).**
   - The 17 points and their kinds are exactly the census's (`swarm/M67/review/ref_census_logs.txt`, compared point by
     point); the extra rows are core[5, 8, 6] for tripA and core[5, 8, 9] for tripB, as in the census.
   - M73's statistical reading checked: under independence the chance that a given F_p-rational jet lies on H is about
     1/p, and the sum of 1/p over the 17 points is 0.30; so 0 of 17 on H carries no signal, as M73 says.
   - "At least two conditions (H and E_T) away from a counterexample" is a reading (codimensions), not a measured
     distance; the triple jets are not counterexamples anyway (the fourth functional is non-zero there: the census's
     quadruple is unit at all 17).

6. **The two jet-count mismatches of T3** (census stage-9 vdim 536 / 534 against M40's 535 / 533 jets at (29, 33, 50)
   mod 71 and (45, 52, 8) mod 107; "presumably a double point, not examined"). **Confirmed: a double F_p-rational point
   in both engines (exact mod p).**
   - CORE10 (`review/ref_mismatch.txt`): vdim 536 and 534; the characteristic polynomial of multiplication by a random
     linear form has one repeated linear factor, squared, for two forms: 535 and 533 distinct points. M40's model: msolve
     `-g 1` vdim 536 and 534 too, and 535 and 533 distinct points in msolve's parametrisation, which is squarefree, so
     T3's "with multiplicity" count is a distinct count (Errors 2). Control (13, 28, 6) mod 31: 536 everywhere.
   - Which jet: at (45, 52, 8) mod 107 (tripA; also in M68's escape locus D, vdim 534) the double point is the triple
     jet itself (Jacobian of core[0..4] of rank 4 there; the double root of the characteristic polynomial lies at the
     same jet); at (29, 33, 50) mod 71 (tripB) the triple jet is a simple point (rank 5) and the double point is another
     rational jet, (nr2, ni2) = (8, 7), rank 4 (`review/ref_double_point.txt`; the control locates both double points
     from the characteristic polynomial alone). The E_T jets are simple points (rank 5 at both).
   - So 2 of the 17 parameter points lie in M68's branch locus B (non-reduced fibres); at M68's rate of about 0.8/p
     (`swarm/M68/PRIOR_ART.md` T2) about 0.24 are expected (Poisson tail of 2 or more: 0.024; post hoc, small numbers).
     New; a data point for U19, not graded further.

7. **Recommendation: do not launch; the remainder belongs to M70's ET_PLANES step.** Agreed. Higher precision or more
   branches through points where no F_i vanishes cannot add information (verdict 4); a local census for more E_T
   points costs hours per point (M70's census rates, not rerun); the contingent brief in `MISSION.md` is M70 Sec. 3's
   stage-10 step with F1..F5 recorded per orbit and CORE10 as second engine (verdict 3 shows how at F_p-rational
   points; over extension fields M63's `e5_core10_match.py` identifies whole fibres). Not a lane.

## Errors and overstatements

1. `MISSION.md` l. 6-7 ("all valuations are 0 at both points, the same pattern at both, in two engines") and
   `PRIOR_ART.md` "What is new" ("the per-functional values at both branch points in two engines"): T2 shows CORE10's
   rows non-zero, which makes F1, F2 two-engine and the obstruction vector non-zero, not each of F3, F4, F5. Correct
   statement: F1..F4 in two engines (with M63's identification, verdict 3), F5 in M40's engine only. The `PRIOR_ART.md`
   Answer 1 wording ("CORE10's five informative rows ... are non-zero at the same jets") is accurate.
2. `prior/t3_triples.py` prints "N jets with multiplicity (M without)" with the multiplicities of the factors of
   msolve's eliminating polynomial, which is squarefree: both numbers count distinct jets. `PRIOR_ART.md` T3's reading
   of the two mismatches ("M40 counts the points of msolve's parametrisation, the census counts vdim with multiplicity:
   presumably a double point") is right (verdict 6); the label is not.
3. `PRIOR_ART.md` Answer 2: "the valuation at a smooth point is 0 iff the function is non-zero there" frames as a
   branch property what the value at the point already decides (verdict 4); no consequence.

## Graph changes

One evidence entry, no new fact (the rest is evidence about two points and serves U19 and I41, not a decision in the
graph):
- c9108d5f "(R) fails at exceptional parameters": new CLAIM entry (verdicts 2-3): at both E_T jets stage 10 excludes
  the jet in two engines (each F_i non-zero in M40's engine; F1..F4 also from CORE10's rows). `updated` set.
`swarm/sw facts check` after applying: 0 errors (the old warning on 0e3b3ff8 only).

## Knowledge changes

- K73 (`methods.md`) Scope rewritten (one sentence added) and Evidence trail: a branch says nothing about another
  function at its start point beyond that function's value there (verdict 4). Index line unchanged.
- `attempts.md`, (AX)(i): M73's line.
- `review_log.md`: rows for K73 and `attempts.md` (section of the batch review of M68, M69, M73).

## Ideas and unexplained observations

- I41 (R10 IDEAS): state set to tried by M73's prior-art check, answered, no lane (verdicts 2-4, 7).
- U19 (R10 IDEAS): M73's T3 data point (17 triple jets rigid, none on H; no signal) and the referee's (2 of 17 points
  in the branch locus B; at (45, 52, 8) mod 107 the triple jet is the double point) added to its state; still
  unexplained.
- Nothing else new: the subsystem question Z_1 (verdict 4) is I17's and M70's ET_LINES' matter, already on record.

## Open ends

- M70/ET_LINES, ET_PLANES (cluster, pending): at every E_T point they return, record F1..F5 per orbit and use CORE10's
  rows as the second engine (M73 `MISSION.md`, contingent; verdict 3 for the F_p-rational case).
- Z_1 = E_T ∩ {F1 = 0} as one cluster request, only if ET_LINES' L43 finishes with room (M73 Recommendation); it needs
  F1 written in M70's core coordinates first (never built).
- U19: whether triple jets sit on the branch locus B more than by chance needs more census primes (each adds about one
  triple hit); at each new hit test the fibre's reducedness at the triple jet (`review/ref_double_point.py`, seconds).
