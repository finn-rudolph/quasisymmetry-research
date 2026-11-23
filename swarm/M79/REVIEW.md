Last updated 2026-11-23 12:59 by the referee of M79 (Claude Opus 5.5)

**INTERIM (handed back at 12:59 before my runs finished).** Still running: the 5200-point certification
(`review/ref_cert_many.py`, cores 9-11; 1748 of 1748 done so far certified; ETA about 14:07; summary at the end of
`review/ref_cert5200.txt`) and the edge re-tracking (`review/ref_track.py edges`, core 8; 4 of 40 done). Every "TBD"
below waits for them; verdict 2 and fact 902f1626 stay CLAIM until the certification summary shows at least 4950
certified non-real points (with their conjugates more than 10^4).

# M79 review (round 10): the fibre of E_T over h = 1 by numerical monodromy

**What I read:** `MISSION.md`, `PRIOR_ART.md`, `result.md`, `NOTES.md`; the scripts `bfs.py`, `trk.py`, `etfast.py`,
`merge.py`, `verify_all.py`, `satfit.py`, `stats.py`, `crosscheck_point.py`, `final.sh`, `cluster/README.md`,
`cluster/bfs_node.sh`; the logs `final_merge.txt`, `verify_union_final.txt`, `final_satfit.txt`, `final_realpts.txt`,
`check_moves_*.txt`, `crosscheck_*.txt`, `test_trk.txt`, `probe_*.txt`; the run directories in `scratch/` (local runs,
the cluster copies of 11:55 in `scratch/cl/`). Sources: `swarm/M70/REVIEW.md` (verdicts 1-7, Errors 7),
`swarm/M70/et_newton.py`, `swarm/M65/m65_et.py`, `swarm/M65/s9_et_cert.py` and its log; facts dd5bb762, 45dd7b17,
29d8475f, e5f61417, 176699ef, bcdabf6c; K46, K54, K63, K73; `rounds/R10/IDEAS.md` I40, I44, U20;
`rounds/R10/panel/SHORTLIST.md` #3; the ET_PLANES and ORBIT rows of `rounds/R10/JOBS.md`.

**How I checked:** cores 8-11, `ulimit -v` 3 GB per process; the lane's data as it is in `swarm/M79/scratch/`
(`union_final.npy` has the sha256 of `union_final.sha256`). My code is in `review/` and shares nothing with M79's
evaluator, tracker or merge; from M70 it uses only the back-substitution of the 23 eliminated even coordinates
(`evencore_q.pkl`), to build starting points that Newton in another system then corrects.
- `review/ref_et56.py`: M65's 56 x 56 system 'ET' on M56's raw Q-model (`swarm/M56/runs/qmodel.pkl`; the 28 raw even
  conditions and the full 28 x 32 odd matrix, unknowns (y, w, g, s), w on 26 columns I of C chosen per point), over C:
  a float64 evaluator (two forms, equal to 2e-15) and a complex-ball (acb) evaluator. Checks: against M65's real
  `sys_ET` at M65's certified point with M56's I, residuals and Jacobians agree to 4e-88 relative at 300 bits
  (`review/ref_vs_m65.txt`); the float64 Jacobian against finite differences (error linear in the step); Newton
  converges quadratically at every point below.
- `review/ref_sample.py` (`ref_sample.txt`): 40 random points of the union (my seed 7919) and 24 edge cases; per point
  float64 Newton, acb Newton at 256 and 700 bits, complex Krawczyk on a box of relative radius 2^-200 (2-3 s a point).
- `review/ref_cert_many.py` (`ref_cert5200.txt`): the same for 5200 random points (seed 2611) at 400 bits, box 2^-120
  (3 workers, about TBD min).
- `review/ref_merge.py`, `review/ref_multi.py` (`ref_merge.txt`, `ref_multi.txt`): an independent recount of the union
  from the same input sets, and for each point the number of runs that reached it.
- `review/ref_track.py` (`ref_track_edges.txt`, `ref_track_chains.txt`): my own tracker in the 56 x 56 raw system (RK4
  predictor, Newton corrector, predictor tolerance 1e-6 above the float64 noise floor against M79's 1e-4 target and
  1e-3 cap; 2000-5000 steps a loop against M79's 85-500); TBD random discovery edges (seed 5077) and TBD complete
  chains from M65's jet; `review/ref_track_diag.txt`: the edges where my endpoint differs, with M79's own tracker and
  its detour variants.

## Verdicts

1. **(a) "D_h >= 183889 (numerical)"** (`result.md` Sec. 0 item 1, Sec. 2, 3.6). Statement: the union of the runs holds
   183952 distinct points of the fibre over h = 1 of M70's kernel form, closed under conjugation, closest pair at
   scaled distance 2.9e-3; 183889 pass the lane's float64 re-verification (residual <= 1e-14 relative to the term
   scale, scaled condition < 1e13, last Newton update at the noise floor). **ACCEPTED (numerical) as a lower bound on
   the number of points of E_T over h = 1; for the component through M65's jet accepted in outline (numerical)**
   (verdict 3).
   - The count reproduces in independent code (`ref_merge.txt`): the same 13 input sets and the prior's 23 points, the
     746 zero rows of the s13 copy dropped (one contiguous block, rows 99606-100351, two of them half written; nothing
     else in the copy is damaged: all 71907 conjugate entries of s13's meta match their rows), conjugates added: 505846
     rows give 183952 distinct points at identification thresholds 1e-6, 1e-4 and 1e-3 alike (189346 at 1e-9, where
     separately polished copies of one point still differ by their float64 noise), the same set as `union_final.npy`
     point for point; closest pair TBD; closed under conjugation; TBD pairs of points share (g, s). merge.py's
     candidate window (Re g rounded to 1e-4, +-2e-4) is safe because |g| < 55 throughout.
   - Membership in E_T (question 1 of the brief). (i) No spurious component off h g s = 0: on h g s != 0, EC9 = 0 holds
     iff the jet is an invariant stage-9 jet (176699ef), and N [w; v] = 0 has a solution w iff v is in Pi (e5f61417);
     so every point of the kernel form with h g s != 0 is a point of E_T, regular or not, and the chart's pivots
     (integers times h^a g^b s^c) vanish only on h g s = 0. (ii) The w-components of M70 REVIEW Errors 7 (rank C' < 4)
     consist of singular points: the w-columns of the Jacobian are [0; N[:, :4]], so a regular point has rank C' = 4 and
     a unique w, and the lane's condition bound excludes the others. (iii) Certificates: every one of the 40 random
     points and 24 edge cases of `ref_sample.txt`, and TBD of the 5200 random points of `ref_cert5200.txt`, is an exact
     point of E_T: one zero of 'ET' (h = 1) in its box, g and s bounded away from 0 on the box, rank C = 26 on the box
     (a 26 x 26 minor of C whose enclosed determinant excludes 0; rank C <= 26 is bcdabf6c), the zero regular (Krawczyk
     makes J invertible on the box: E_T is a smooth curve transversal to h = const there), its (e3_1, e3_2, e3_3, e4_2,
     e4_4, g, s) within TBD (scaled) of M79's point. The edge cases: the smallest |s| (1.7e-6, scaled condition 1e21 in
     the raw system, where float64 Newton fails) and |g| (2.1e-4), the three largest |X| (raw jet coordinates up to
     1.3e20, started in acb because float64 overflows), the three closest pairs, three of the 63 points that failed
     only the lane's last-update test (14, 201, 44528: genuine points, so that exclusion was conservative), three real
     points in D_ell. No sampled point failed: at 95 % confidence fewer than 3/TBD = TBD of the union are not points of
     E_T (binomial; the sample is uniform over the union).
   - Distinctness (question 2): the certified boxes (radius 2^-120 to 2^-200 relative) are disjoint because their
     midpoints are at least 2.9e-3 apart; the three closest pairs certify as six distinct points; at regular points
     distinct kernel-form points are distinct jets (w is a function of the jet and (g, s)).
   - What the numerical grade rests on: the lane's float64 verification of every point (internally checked, rerun by
     me: TBD) and my certificates of a uniform 2.9 % sample. Not shown: that every one of the 183889 points is a point
     (only the sample is exact; verdict 2 states what is exact).
2. **Exact part (from my certificates of M79's points): E_T has at least TBD points over h = 1** (`ref_cert5200.txt`,
   `ref_sample.txt`). TBD of the 5200 random points and the 64 of the first sample are certified, distinct, and
   TBD of them are not real; their conjugates are zeros in the conjugate boxes (h = 1 and the coefficients are
   real), distinct from them and from the certified set: TBD distinct exact points of E_T over h = 1, all regular, with
   g s != 0 and rank C = 26. **CLAIM until the run completes; then ACCEPTED (exact, computer-assisted, on M56's Q-model)**, relative to M40's engine through
   M56's lift (the base of 45dd7b17), cross-checked point by point by the second formulation (M79's kernel form on
   M70's cores found every one of these points; distance <= TBD). Scope: points of E_T, any component; that they lie on
   one component is not certified (verdict 3).
3. **The component through M65's jet** (`result.md` Sec. 2, "Scope of the bound"; question 2 of the brief). The lane's
   argument: every point is the end of a recorded chain of continuations from M65's jet; a jump into another
   component is bounded by 32/32 reversed loops and half-step reruns and by no collision of a loop's permutation.
   **Accepted in outline (numerical)**: the argument is right in principle, its tests are thin for the cluster runs
   (95 % of the points: their edges and detours were not copied, so the injectivity test covers only the local runs),
   and my checks support it:
   - Re-tracking in the raw system with my tracker (`ref_track_edges.txt`): TBD of TBD random discovery edges land on
     the recorded child (scaled distance <= TBD), TBD fail in my tracker (where M79's tracker fails too, locally), TBD
     land elsewhere. The one edge that lands elsewhere, s13 7426 -(loop 3)-> 92466, is explained: M79's own tracker
     today, on the straight polygon, lands on my endpoint (to 9e-11; a fibre point not in the union), and the child is
     reached exactly when the third edge of the loop is replaced by its first detour (`ref_track_diag.txt`): on the
     cluster that edge failed and the task took the detour, which the cluster runs do not record. A meta entry
     "loop l" of a cluster run therefore names the loop class only up to M79's detours; the endpoint is still in the
     orbit (a detour is another loop of the h-plane minus the bad points).
   - Chains (`ref_track_chains.txt`): TBD.
   - Two independent chains: 54193 points of the union were reached by two or more runs (`ref_multi.txt`; 50688 by two
     of the four cluster seeds, other loop sets and nodes); for those a jump into another component would have to occur
     in both runs. So even under a pessimistic jump rate the component has tens of thousands of points over h = 1.
   - Missing for "ACCEPTED": the cluster runs' `edges.jsonl` (stats.py's collision test on 95 % of the tasks), or more
     re-tracked edges; an exact statement would need a certified path (interval tracking), not available.
4. **(c) "Route 1 of the round-10 panel is priced out"** (`result.md` Sec. 0 item 1). Route 1 lifts every E_T point of
   one section h = c along h (`rounds/R10/panel/SHORTLIST.md` R1, #3); its kill line is D_T > ~5000; D_T >= D_h (a
   plane meets a curve in at most its degree). **ACCEPTED (exact)** by verdict 2: the section h = 1 has more than 5000
   points of E_T (TBD certified), whatever the components; the cost figure (1.8e5 x 7-30 core-min = 2e4-9e4 core-h)
   rests on the numerical bound (verdict 1).
5. **(b) "D_h ~ 2.3e5-2.5e5 (heuristic; likely range 2e5-3e5)"** (`result.md` Sec. 3.3-3.4; `merge.py`, `satfit.py`).
   **Heuristic, accepted in outline as an order of magnitude (a few 1e5); the range's upper end is not supported.**
   - The models are stated: pooled Lincoln-Petersen sum |A||B| / sum |A & B| over pairs of runs (independent uniform
     samples), and for seed 13 the share of moved landings on known points f = b + (1 - b) K / D_h (a constant
     structural share b, the rest uniform). The arithmetic reproduces from the logs (1.984e10 / 85951 = 2.31e5; the fit
     2.48e5).
   - The biases the lane names (common start, local growth, unequal catchability, intransitive subgroups) all lower
     the estimates, and the data show it: every estimate rose with the sample (pooled LP 1.4e5 at 10:31, 2.08e5 at
     11:17, 2.31e5 at 11:55; the s13 fit 2.19e5 at K = 99k, 2.48e5 at K = 145k), so neither has converged and the
     upper end "3e5" has no basis. A bias upward (loop sets that reach different parts of the fibre, negatively
     correlated catchability) is possible in principle and not discussed; nothing in the data points to it.
   - The two estimators are not independent (s13 is in both, and its pairs carry most of the pooled sum), and the
     "Poisson 95 % 2.29e5 .. 2.32e5" is the statistical error of a biased estimator, not an interval for D_h.
   - There is no upper bound on D_h; the within-run and probe estimators (650 .. 1.6e5, Sec. 3.3) are rightly set aside.
6. **(d) "1130 real points over h = 1, 434 in D_ell"** (`result.md` Sec. 0 item 4, `final_realpts.txt`). My recount
   gives TBD real points and TBD in D_ell (`ref_merge.txt`). TBD certification of the real points.
7. **(e) The reliability checks** (`result.md` Sec. 2): reversed loops 32/32, half-step reruns 32/32, no collision in
   the local runs, 15 points in M56's raw model with rank C = 26. **Accepted as internal checks** (the lane's own code;
   `crosscheck_point.py` reads M56's raw model in float64 but builds the jet by M70's back-substitution and does no
   Newton in the raw model). They agree with my independent checks (verdicts 1-3), which replace them as evidence.
   Their scope is the local runs (5 % of the union).
8. **Tracker, rates, the HC.jl attempt, the structural readings** (`result.md` Sec. 1, 3.5, 4, 7). The speed and rate
   figures are measurements from the logs, accepted as such (not rerun: the cluster rates are in the copied
   `progress.txt`). HomotopyContinuation.jl: the memory deaths are plausible (a symbolic build of 130727 terms), but the
   logs cited (`scratch/hc_test2.log`, `scratch/hc_watch.log`) are not in git (Errors 4). The readings of Sec. 7 are
   graded right (numerical, heuristic): "branch points concentrate around h = 0 and in Re h < 0" is inferred from
   per-loop move rates, not located.

New in this lane (not on record before): the first count of an E_T fibre over C (three orders above M70's 126 mod p),
the first complex points of E_T beyond M65's real arc, 1130 real points of E_T over h = 1 (434 in D_ell), and a
monodromy tracker for square systems given as integer term lists (0.15-2 s a loop). New in this review: exact E_T
points by the thousand (2 s each in the raw model), which turn the decisive part of (a) and (c) exact.

## Errors and overstatements

1. `result.md` Sec. 0 item 2 and Sec. 3.4 ("Two independent estimators agree", "likely range 2e5-3e5", "Both are biased
   low if anything"): the estimators share seed 13; the range's upper end is not supported by either; the named
   biases are downward, an upward one is not excluded (verdict 5). Correct: "D_h is of order a few 1e5; under the
   uniform-sampling models the estimates are 2.3e5 (pooled overlaps) and 2.5e5 (seed 13's saturation), both still
   rising with the sample; no upper bound."
2. `result.md` Sec. 2, "Scope of the bound" ("the reversal and half-step tests (32/32) and the injectivity test bound
   that"): those tests ran on local runs only (5 % of the union); the cluster runs' tasks, their detours and
   collisions are not recorded locally, and a cluster meta entry "loop l" may stand for a detoured loop (verdict 3).
3. `result.md` Sec. 3.4 and `final_merge.txt`: "Poisson 95 %: 2.29e5 .. 2.32e5" reads like an interval for D_h; it is
   the counting error of a biased estimator (verdict 5).
4. `result.md` Sec. 1 and 4 cite `scratch/diag2.py`, `scratch/hc_test2.log`, `scratch/plane_test.py` (and NOTES
   `scratch/hc_watch.log`) as evidence: git-ignored (`rules/COMMON.md`, Git). They support side remarks only (the s -> 0
   failure near h = 0.08 + 0.70i, the HC.jl memory death, the plane loops); move them to `.txt` in git or drop the
   citations.
5. `result.md` Sec. 7 ("E_T is a curve of degree about 2e5 or more in (h, g, s)"): the degree of E_T's image in
   (h, g, s) is at least the number of distinct (g, s) among the points over h = 1; TBD. "About 2e5 or more" is
   heuristic (verdict 5); ">= 183889" is the numerical statement.

## Graph changes

New facts (group Q2, after 29d8475f in `layout.toml`):
- FACTA "E_T has more than 10^4 points over h = 1 (M79)" (side result): proved, exact | ACCEPTED (verdict 2); depends
  on M40's engine (388e24d8) and python-flint (e6534b44).
- FACTB "E_T's component through M65's jet meets h = 1 in >= 183889 points (M79)" (side result): open, numerical |
  accepted in outline (verdicts 1, 3); the estimate (verdict 5) and the route-1 consequence in its notes.
- FACTC TBD (real points).
Changed facts (notes only, pointers to the new facts): dd5bb762 (E_T's size), 29d8475f (a general plane and h = 1),
45dd7b17 (E_T(R) over h = 1). `swarm/sw facts check`: TBD.

## Knowledge changes

- K79 (new, `methods.md` Numerics, index line): numerical monodromy sizes a fibre where F4 and censuses cannot; points
  certified afterwards in an independent model; within-run recaptures are structural; record detours.
- K63 (`mathematics.md`, index line): rewritten: E_T is not small: more than 10^4 points over h = 1 (exact), the
  component through M65's jet at least 183889 (numerical); no plane section of E_T is in reach.
- K54 (`methods.md`): scope: a census cannot size a plane section (E_T: O(1) points per plane in the censuses against
  more than 1e5 over C).
- K73 (`methods.md`): scope: E_T's degree over h is at least 183889 (M79), far past the relation finder; "Reopen if"
  no longer for E_T.
- K46 (`methods.md`, index line): scope: over C float64 suffices in M70's kernel form and, with column scaling, at
  most points of M56's raw system; complex Krawczyk at 400 bits certifies a point of the raw system in 2 s.
- `attempts.md`, (AX)(i): an M79 line; I44 moved to "tried in round 10"; I56 added to the open leads.
- `review_log.md`: a section "Review of M79".

## Ideas and unexplained observations

Set in `rounds/R10/IDEAS.md`:
- I44 (tried by M79): did not work as a route: the section is far beyond the kill line; P31 should be cancelled.
- I40: for E_T itself moot (its degree over h is at least 183889); open for the other loci; K79 is the alternative
  probe over C where a regular point is known.
- U20: the size measured for one component over C; still unexplained.
- New I56: stage 10 at the real points of E_T over h = 1 in D_ell (M79's next step 2), then their real arcs (route 2's
  atlas). First test: seconds per certified point.
- New U26: the monodromy of E_T over the h-line is local (structural returns at any orbit size, the start sheet fixed
  by every loop that avoids Re h < 0 and h = 0, move rates by region, seeds with the same loop distribution but
  structural shares 0.12 and 0.26).
Not taken up: the lane's "orbit closure as a tool" (it is K79); "E_T(R) in D_ell has many seeds but many arcs" (in I56).

## Open ends

- ORBIT (30203976-79) is still running; when it ends the orchestrator copies the known sets (`final.sh` merges and
  `verify_all.py` re-verifies them; 1 + 9 min). Please copy `edges.jsonl` of each seed too (about 40 MB each; scratch
  only): `stats.py` then tests every cluster task for collisions and records which tasks took detours (verdict 3's
  missing piece). Nothing in the graph waits for it; a larger count would change only FACTB's number.
- P31 (M70/ET_PLANES, 30083790; F4 on h = 1 mod 2^31 - 1, all E_T points): cancel. Its answer would be a zero-dimensional
  ideal of degree at least 10^4 (exact, verdict 2) and likely a few 1e5 (verdict 1, 5): P43 died at 398 GB in F4 degree
  36 on the same kind of plane; even if P31 finished, route 1 would then need 2e4-9e4 core-h of lifting (verdict 4),
  and the count alone (vdim mod p, one prime) adds nothing that decides (i). Keep it only if a mod-p count of all
  components is wanted for its own sake (U20).
- Smallest next steps: I56 (stage 10 at the certified real D_ell points: seconds each); an exact D_h would need a
  closed orbit (about 3e6 tasks, 25 h on 62 cores, `result.md` Sec. 6 item 1) and a trace test: not needed for any
  decision.
