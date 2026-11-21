Last updated 2026-11-21 10:16 by the cluster-result checker of CEN3c, CEN3q (Claude Opus 5.5)

# M52 review: (AX)(ii-a) first target by the split symbolic core, with the checks of IIA10, M41 CEN3 and M27 AXP2b

Joint referee (R9 `LANES.md` A1) of the three pieces of the first target of (ii-a) at stage 10 (s0 = 0, no jet with
nr2 != 0, all (h0, g0) with g0 != 0): M52 (region h0 g0 (8h0 + g0) != 0, charts B and AN), M41's CEN3 (h0 = 0) and
M27's AXP2b (8h0 + g0 = 0). Referee and cluster-result check in one.

Read in full: M52 `MISSION.md`, `PRIOR_ART.md`, `NOTES.md`, `result.md` (final, 20 Nov 20:50), `core.py`,
`core_check.py`, `chart.py`, `ptest.py`, `engine.py`, `engine_ctrl.py`, `elim_sing.py`, `cluster/gen.sh`,
`cluster/README.md`; the IIA10 rows of `rounds/R8/JOBS.md` and `rounds/R9/JOBS.md` and the three logs; M41
`result.md`, `REVIEW.md`, `even_line.py`, the CEN3 logs and rows, the CEN4 summary; M27 `ax9_post.py`,
`cluster/README.md`, the AXP2/AXP2b rows of `rounds/R1-R7/JOBS.md`, the round-7 driver `m27_axp_job2.sh` (git 8268fa0,
deleted in e088a78); `rounds/R8/RESULTS_REVIEW.md` ("Unrefereed inputs"); X37 `generate.py`, `result.md` (diagonal);
facts f55883cb, 80ed3538, 621bd608, dc3541db, c4655d1a, b99154b5; K7, K18, K19, K20, K43, K60, K63, K70;
`knowledge/attempts.md` ((ii-a)); `knowledge/review_log.md` ("Pending M52 referee").

Reruns, on a scratch copy (qslib, swarm/M52, M41, M27, M25, `swarm/M31/*.py`, X37 `generate.py`, and M31's export
`iia_L10.json`, sha256 589e1d85 as in M41's NOTES), cores 16-19; msolve under a 4 GB address-space limit (the X37 run
under 6 GB), every process below 3.2 GB RSS (the X37 runs; all others below 1 GB). My helper scripts were scratch files outside the repository. Each check is
described below precisely enough to redo in a few lines: the exact identities on the core JSON with flint's
`fmpq_mpoly`, the eliminants with msolve `-P 1` and `nmod_poly.factor`, pcross with `qslib.engines.axis.axis_system`
as in `swarm/M52/engine_ctrl.py`.
- `core.py 10 nr2`: 42 s, 0.49 GB; JSON sha256 f45b0a4a... byte-identical.
- `cluster/gen.sh 65521` and `65519`: all six IIA10 inputs byte-identical to the logged sha256 (all 64 hex digits).
- `core_check.py 10 nr2`: 39 s, "CHECK prim calls 488 bad []".
- Exact checks over Q on the core JSON (verdicts 1-2).
- Chart B on lines, exact linear algebra (`msolve -g 2 -l 2`): h0 = 1 `[1]` at 65521 (13.9 s, 0.15 GB) and 65519
  (22.8 s); g0 = 6 `[1]` at 65521 (42 s, 0.53 GB).
- Control at 113 with msolve's RUR instead of Singular; chart B's stage-9 curve at 65521 and pcross there (verdicts 4-5).
- pcross on 8h0 + g0 = 0 and on h0 = 1; X37's first chart on 8h0 + g0 = 0 at stage 10 (verdicts 7, 13).
- CEN3: the logged eliminants refactored; census at their F_p-roots (verdict 12). AXP2b regenerated at both primes
  (verdict 13).
Tool note: msolve 0.11 dies with SIGSEGV within 0.2 s under `ulimit -v` 3 GB when `OMP_NUM_THREADS` is unset, even
with `-t 1` (apparently OpenMP reserves per-core thread stacks first); with `OMP_NUM_THREADS=1` the same run takes 24 s
and 0.15 GB. `swarm/sw run` and `qslib.msolve.run_msolve` set the variable; a direct call must too. Such a crash is not
a memory result.

## Verdicts

### M52

1. **Core over Q (`core.py`) and its reduction mod p (`core_check.py`).** M31's exporter with s0 = 0, top-down linear
   elimination over Q, pivots constant x h0^a g0^b (8h0 + g0)^c (15 pivots; guards exactly g0, h0, 8h0 + g0); 27 rows
   c0..c26 in a2v..a6v, s1v, nr2, nr3 (c0..c11 = stage 9). **ACCEPTED (exact), as a construction relative to qexp.**
   Rebuilt byte-identical (above). Each fraction-free substitution gives cf^d f2 modulo the pivot row, so every core row
   is a combination of the raw conditions, divided by a rational content and by guard factors. Its reduction mod p is
   therefore a consequence of the raw conditions mod p on the region as soon as no content is divisible by p:
   `core_check.py` shows none of the 488 contents divisible by 65521, 65519, 101-131 (rerun). The pivot constants
   matter only for the converse (the core is equivalent, not just necessary); a `[1]` does not need it. Trust base:
   qexp (fact 8da8c3b8).

2. **The charts (`chart.py --ratio 1`) and their coverage.** **ACCEPTED as a construction mod p: sound for a `[1]`,
   not for a non-unit.** Checked (exact over Q on the core where stated):
   - Coverage. Chart B adds L' = 0 and eliminates s1v through it (s1v-coefficient -h0 g0, a unit); chart AN puts L'
     into the inverse. The inverses in the regenerated inputs are zt nr2 h0 g0 (8h0 + g0) - 1 (B) and
     zt nr2 h0 g0 (8h0 + g0) L' - 1 (AN), as read from the files. B and AN cover {nr2 h0 g0 (8h0 + g0) != 0} whatever
     L is.
   - c17 dropped: a6v occurs only in c17, linearly (exact), so the remaining rows are a necessary subsystem. Its
     a6v-coefficient is -94371840 g0^4 (8h0 + g0)^5 h0^7 N17, N17 = 96h0^2 nr2 + 2h0 g0 nr2 - 4h0 s1v - g0 s1v
     - 16nr2^2 - 2nr2 (exact; result.md's "- ..." is "- 2nr2").
   - a4v, a5v: the pivots of c2 and c12 are 6144 nr2 g0^2 h0^3 (8h0 + g0)^3 and -491520 nr2 g0^3 (8h0 + g0)^4 h0^5
     (exact), units on the region. c12's a5v-coefficient contains no a4v, so the order of the two steps is immaterial.
   - Ratio s1v -> nr2 s1v, nr3 -> nr2 nr3: a bijection on nr2 != 0; dividing out nr2 is a localisation.
   - L: d(c4)/d(a3v) + 192 g0 h0 (8h0 + g0)^2 L = 0 exactly, with the lane's L.
   - c7 (the finishing agent's flag): c7 = c2 + 24 h0^2 g0 c0 exactly (the two rows have the same a4v-coefficient).
     Eliminating a4v through c2 turns c7 into a constant times c0, which `dedupe` removes (at p = 113 `chart.py` takes
     c7 as the a4v pivot and c2 goes instead). The ideal is unchanged.
   - Pitfall, not used by the lane's results: `chart.py --spec h0=a,g0=b` (both parameters fixed) picks E0 = c0 and
     splits on c0's factor, i.e. another chart. Point tests of a symbolic chart must specialise it with `--at`, as
     `ptest.py` does. At (3747, 5) mod 65521 the stage-9 rows of chart B are `[1]` with `--spec` and have one point
     with `--at` (verdict 5).

3. **IIA10 solved the generator's inputs.** **ACCEPTED (exact; hash identity).** My regeneration equals the logged
   sha256 of all six inputs: chart B 2de6f2d2c236abf8... (65521) and 2a7cb10061a79eee... (65519), chart AN
   fbc9658e2de35788... and 0fd2ba0dea0b918b..., chart AN on h0 = 1 4bf14a952ed566f2... and 9202d84db0e660e8...; the
   core sha f45b0a4a in all three logs; gen_solve's lint OK and 24 polynomials (23 rows and the inverse) per target.

4. **Control (result.md Sec. 4): the planted set = chart B of the stage-9 rows on g0 = 6.** **Accepted as calibration
   (per prime).** Reproduced at p = 113 with another solver: msolve `-P 1` (RUR, h0 last; 82 s, 0.59 GB) gives degree
   1123, factor degrees [1, 1, 1, 1, 6, 7, 20, 34, 84, 968], roots h0 = 32, 43, 52, 92, as the lane's Singular
   eliminant and M41's census. New, at 65521: degree 1124, factor degrees [1, 2, 41, 132, 138, 224, 586], one root
   h0 = 15369.

5. **Second engine (Sec. 5), and chart B where it is informative.** **CLAIM at points, checked and extended.** The
   lane's comparison at three points (`runs/engine_pts.txt`) was not rerun. Chart B is blind at generic points: V9
   meets L' = 0 only over a curve C_B, so a `[1]` there says nothing about the stage-10 rows. I therefore tested
   F_65521-points of C_B. The RUR of chart B's stage-9 rows has degree 1124 on g0 = 6 (84 s), 1124 on g0 = 5 (91 s)
   and 837 on h0 = 2 (27 s). Its roots are h0 = 15369 on g0 = 6 and h0 = 3747, 30948, 59906 on g0 = 5; h0 = 2 has
   none. At these four points:
   - M52's chart (the line chart with `--at`): the stage-9 rows have exactly one solution, all 23 rows give `[1]`.
   - pcross (`qslib.engines.axis`: its own exporter and elimination; L translated through s1 = num/pivot as in
     `engine_ctrl.py`), target nr2 h0 g0 (8h0 + g0) inverted:
     - stage 9 with L appended: NON-UNIT, vdim 1, at all four points;
     - stage 10 with L appended: unit at all four;
     - stage 10 without L: unit at (15369, 6) and (3747, 5).
     - Controls (1, 6) and (1, 5): stage 9 with L unit (21-36 s per stage-9 point, 49-82 s per stage-10 point).
   So where only the stage-10 rows of chart B exclude jets, the independent engine agrees: stage-9 jets with L = 0
   exist and no stage-10 jet does. The three points on g0 = 5 lie off both locally decided lines, where only the plane
   run speaks.

6. **Plane chart B: no stage-10 jet with s0 = 0, nr2 != 0 and L = 0 over any (h0, g0) with h0 g0 (8h0 + g0) != 0,
   over the closure of F_p, for p = 65521 and 65519.** Jobs 29648036 (19448 s, 84.3 GB) and 29682733 (29060 s,
   84.2 GB). **CLAIM (two primes), checked.**
   - Inputs: verdict 3.
   - Answers read in both logs: "UNIT (1 elements, mode g2)", head "[1]:"; the 65519 log also has "Grobner basis has a
     single element / No solution".
   - Solver mode: `-l 44` is probabilistic linear algebra, so a `[1]` is sound and a non-unit would not be (K60).
   - Construction: verdicts 1-2.
   - Cross-checks: the restrictions to h0 = 1 and g0 = 6 are decided locally (rerun here with exact linear algebra),
     and the independent engine agrees at four points of C_B (verdict 5).
   - Weakest link: one engine (qexp and the split core) and one solver on the plane.
   Missing for more: over Q only (K67).

7. **Line h0 = 1 with g0 (g0 + 8) != 0: the first target mod 65521 and 65519.** Chart AN `[1]` on the cluster
   (629 s / 8.6 GB and 796 s / 8.6 GB; inputs regenerated byte-identical, verdict 3); chart B `[1]` locally (my rerun
   with `-l 2` at both primes, 14-23 s; the lane's Singular `std` unit at 65521). **CLAIM (two primes), checked.**
   - The two charts split on the same L' at each prime: E0 = c4 and the same printed L' in the cluster log (chart AN)
     and in my local chart B. So together they cover the line.
   - pcross on the line, stage 10, target nr2: unit at (1, 7), (1, 40000) mod 65521 and (1, 7) mod 65519. At (1, 7)
     stage 9 has 338 solutions, so the stage-10 rows decide there.
   - The point (1, -8) lies on 8h0 + g0 = 0: decided by AXP2b at 65521 and 32009, and at 65519 only by X37's chart
     run here (verdict 13).
   Missing for more: over Q.

8. **Local lines and points.** Chart B on g0 = 6 `[1]` at 65521 and 65519 (rerun at 65521 with `-l 2`, 42 s); chart
   AN on g0 = 6 not decided (3 GB cap; never sent to the cluster). Points mod 65521 (`ptest.py`, with `--at`): B and
   AN `[1]` at (3, 5), (1234, 40000), (-7, 3); AN at (3, 6), (12345, 6), (777, 6). **CLAIM** (lines: two primes;
   points: one prime). The point results were not rerun.

9. **Plane chart AN: NO ANSWER at 65521; the 65519 run cancelled.** Read correctly: rc -9 at 84004.9 s, maxrss
   74.9 GB, `timed_out=1`, empty answer file. My parse of the 60-line tail agrees with result.md Sec. 6: 59 complete
   rounds, 16 176 pairs selected, 92.3 % zero reductions, 1 247 new elements, 20 rounds with none; pair list
   71 081 -> 63 062; 3.27 h elapsed, CPU/elapsed 1.33; largest matrix 170 475 x 588 647. A no answer is no evidence
   either way. The two extrapolations of Sec. 6 are heuristic, as the lane says.

10. **Structure (result.md Sec. 2 and 7).** Observations; none enters a fact.
    - V9's fibre degree 338: CLAIM at points (two exporters agree, lane).
    - "V9 irreducible over F_p(h0, g0) (likely)": heuristic, and the right reading. The subset sums of
      [1, 6, 18, 86, 227] and [10, 32, 296] meet only in 0 and 338, so V9 has no factor over F_p(h0, g0) unless one of
      the two specialisations is degenerate. Not shown: that they are not (e.g. the eliminants squarefree);
      `work/fac9.py` is not in git.
    - Rows c19, c20, c21, c22, c25, c26 vanish on V9: CLAIM at two points (c22 also at every point of g0 = 6 mod 101).
    - No weighted homogeneity (rank 9 of 10; `work/wh.py`) and the shape of the a3v-coefficients
      (`work/a3coef.py`): exact computations whose scripts are not in git; not rerun.
    - C_B (Sec. 7.2, O3): degree >= 1124 (1124 points on g0 = 5 and on g0 = 6, 837 on h0 = 2 at 65521, my RURs;
      1123-1124 at 101-113). F_p-points at 103, 109, 113, 127, 131 (lane) and 65521 (four, here). CLAIM.
    - Sec. 7.2-7.3: cost follows the dimension of what stage 10 must remove, and the second parameter is the wall.
      Heuristic, consistent with every run. Measured AN/B ratios: 37x elapsed on the line h0 = 1 (different
      hardware), more than 4.3x on the plane.
    - Sec. 7.5 (F4 traces do not predict answers): measured; second instance after M48.

11. **Failures (result.md Sec. 9).** Reported with their scope; nothing to grade.

### CEN3 (M41, round 8; h0 = 0)

12. **The first target on h0 = 0 (g0 != 0) at stage 10, mod 65521 and 32003.** **CLAIM (two primes). The stage-10
    step is checked by two engines, and the eliminant's F_65521-roots against the census; the eliminant's completeness
    is unchecked.**
    - Logic. Chart u = g0^2: odd unknowns x = g0 y, a bijection on g0 != 0.
      - Step 1: RUR of the stage-9 system with nr2 inverted. u separates (the script checks the linear form
        [0, ..., 0, 1]). This gives e(u) of degree 1316 = the RUR degree at both primes, so e is the whole
        characteristic polynomial of u on the stage-9 variety, provided msolve's basis is right (exact linear algebra,
        qslib's default).
      - Step 2: the stage-10 system with e appended is unit at both primes (64 s, 108 s).
      - Step 3: `qslib.engines.axis` (pcross: independent exporter and elimination) with e(g0^2) (degree 2632)
        appended is unit at both (47 min, 34 min).
      - A stage-10 jet truncates to a stage-9 jet, so every g0 carrying a stage-10 jet with nr2 != 0 is a root of e,
        if e is complete. The logs show no guard besides u.
    - My checks.
      - (a) Both logged coefficient lists refactored (flint): degree 1316, squarefree, e(0) != 0. Factor degrees
        [1, 6, 6, 9, 12, 33, 133, 183, 933] at 65521 and [4, 8, 35, 99, 1170] at 32003. The only root is
        u = 13728 -> g0 = +-26364 at 65521; none at 32003. As logged.
      - (b) M41's `census.py` at 65521 (routes sub0 and raw, M31's export):
        - g0 = 26364 and 39157 (= -26364) are stage-9 hits (nr2 NOT, vdim 1, both routes, 14 s each);
        - g0 = 1 and 12345 are unit;
        - (0, 26364) at stage 10 is unit (4 s).
      So the F_p-roots of e are genuine stage-9 exceptional points, and a third route agrees at stage 10 there.
    - Not checked: that e is complete (every stage-9 exceptional g0 a root). This needs step 1 at a census prime with
      hits (M41 REVIEW, Open ends): 8.6 GB and 18-30 min on 8 cluster cores. Locally M41's step 1 died at 2.7 GB after
      71 min (p = 101), beyond my limits (6 GB, 20 min). Job specification: Open ends 2. e is a common input of steps 2
      and 3, and step 1 rests on M31's export alone.

### AXP2b (M27, round 7; 8h0 + g0 = 0)

13. **The first target on 8h0 + g0 = 0 (g0 != 0) at stage 10, mod 65521 and 32009 (AXP2b), and mod 65521 and 65519
    (X37's chart, run here).** **CLAIM (two primes each), checked.** M27's engine decides the whole line at 65521 and
    32009, known from job rows only. A second exporter (M31's, in X37's first chart) decides the whole line at 65521
    and 65519. pcross agrees at five points.
    - Generator. `ax9_post.py` and what it imports (`m27lib.py`, M25's `pjet.py`, `pjet2.py`) are unchanged in git
      since 16 Nov 15:47, before both submissions (15:48 and the v2 at 19:50). Regenerated at 65521 and 32009 (65 s,
      0.3 GB each):
      - 55 conditions -> 29, s1v eliminated at stage 5, unknowns left nr2, nr3, ni2, `GUARDS: ['h0']`;
      - 10 variables (h0, a2v..a6v, nr2, nr3, ni2, gd);
      - the nr2 target file is the 29 rows plus h0 gd - 1 and nr2 tt - 1; lint clean;
      - sha256 of the nr2 target: f1ee7879361df211... (65521), b93889ada5447d56... (32009). Round 7 logged no hash,
        so the cluster inputs cannot be byte-compared; the generator is deterministic and unchanged.
    - Driver (`m27_axp_job2.sh`): `msolve -g 2 -t 32 -m 2000`, exact linear algebra by default; the answer is the head
      of the output file. The `[1]` for nr2 (65521: 7 h 42 min, 172 GB; 32009: 5 h 58 min) is the orchestrator's
      reading in `rounds/R1-R7/JOBS.md` l. 144; the outputs are not in git. With h0 inverted, it covers the whole line
      with g0 != 0.
    - Independent legs.
      - pcross at stage 10 (target nr2, h0 g0 inverted): unit at (1, -8), (3, -24), (1234, -9872) mod 65521 and at
        (1, -8), (5, -40) mod 32009 (61-89 s each). At (1, -8) mod 65521 stage 9 is NON-UNIT with vdim 338, so the
        stage-10 rows decide there.
      - X37's first chart (M31's exporter and X37's own elimination, independent of M27's engine), stage 10, on the
        whole line (`generate.py --line diag --level 10 --form chart`, target nr2 h0 inverted; input sha256
        f595bac5..., identical to X37's recorded `runs/diag_chart.ms.meta.json`): `[1]` at 65521 with msolve
        `-t 2 -g 2 -l 44 -m 300`, 771 s (936 s CPU), 3.15 GB, 48 471 pairs, largest matrix 410 395 x 412 258. X37's own
        stage-10 run had stopped at its 180 s cap. At 65519 (input sha256 7ffd352f...): `[1]` in 662 s (811 s CPU),
        3.15 GB, the same 48 471 pairs and largest matrix.
      - M41's census CEN1 covers every F_p-point of the line at the 25 primes 37-157 (CLAIM).
    - Missing for more: the round-7 outputs in git, if they still exist on the cluster (Open ends 3); over Q.

### Coverage of the first target

14. **The first target at stage 10 as it stands (20 Nov, 21:45).** The domain g0 != 0 is the union of
    R = {h0 g0 (8h0 + g0) != 0}, {h0 = 0} and {8h0 + g0 = 0}; the two lines meet only at g0 = 0, which is excluded.

    | Piece | Decided | Primes | Evidence (verdict) |
    |---|---|---|---|
    | R, chart L = 0 | all of R | 65521, 65519 | CLAIM, checked (6) |
    | R, chart L != 0 | the line h0 = 1; six points | 65521, 65519 (line); 65521 (points) | CLAIM (7, 8) |
    | h0 = 0 | whole line | 65521, 32003 | CLAIM; e's completeness unchecked (12) |
    | 8h0 + g0 = 0 | whole line | 65521, 32009 (M27's engine); 65521, 65519 (X37's chart) | CLAIM, checked (13) |
    | every F_p-point (both charts, all lines) | F_p^2 | 25 primes 37-157 | census, CLAIM (M41 REVIEW verdict 2) |

    - Mod 65521, everything is decided except chart L != 0 on R off the line h0 = 1, i.e. a two-parameter family of
      (h0, g0).
    - Mod 65519 the same holds (the diagonal by X37's chart), except that h0 = 0 is decided only at 32003 (CEN3).
    - Over Q: M31's 79 rational slices (CLAIM) and nothing else.
    - What remains: the plane chart AN mod two primes, which needs a reformulation (Open ends 1). Also: CEN3's
      completeness check, AXP2b's outputs, and optionally CEN3 at 65519 for one common second prime.

## Errors and overstatements

1. `swarm/M52/result.md` l. 67-69 and l. 298 (c7 "which case was not recorded"): resolved (verdict 2). Replace with
   "c7 = c2 + 24 h0^2 g0 c0 over Q; after a4v is eliminated through c2 it is a constant times c0 and is removed".
2. `result.md` l. 78, 80, 88-93, 314 and `NOTES.md` cite `work/wh.py`, `work/fac9.py`, `work/a3coef.py`,
   `work/resc.py`, `work/uchart2.py` for structural claims (no weighted homogeneity, V9's factor patterns, the
   a3v-coefficients, rescaling). These files are not in git (`rules/COMMON.md`, Files). Either add them with `git add
   -f` (they are small) or treat the claims as unverifiable. No fact depends on them.
3. `result.md` l. 19 and 102, "a `[1]` is sound at p > 2^15": a `[1]` from `-l 44` is sound at every p (below 2^15
   msolve silently uses `-l 2`, K60). The bound matters for speed, not soundness. Harmless.
4. `result.md` l. 26 and fact 621bd608 ("the first target holds on h0 = 1 mod 65521 and 65519"): the charts cover
   only g0 (g0 + 8) != 0, and the point (1, -8), on 8h0 + g0 = 0, was decided at 65519 by no piece (AXP2b ran at
   65521 and 32009). Correct: "on h0 = 1 with g0 (g0 + 8) != 0 at both primes". After this review the point is
   covered at 65519 as well, by X37's chart on the diagonal (verdict 13).
5. `result.md` l. 84-85: N17's "- ..." is "- 2nr2" (verdict 2).
6. `result.md` l. 11, 17, 22, 30 ("unrefereed"): superseded by this review.
No error found in the IIA10, CEN3 and AXP2b job rows or in `rounds/R8/RESULTS_REVIEW.md`'s readings of them.

## Graph changes (made; `swarm/sw facts check`: 122 facts, 0 errors, 0 warnings)

New facts (ids from `swarm/sw facts id` on the statement):
- **80e146af "M52's split core"** (tool, group "Exporters and engines", status proved): evidence exact | ACCEPTED,
  verdicts 1-2; depends_on qexp, python-flint. Body: the referee's rebuild, the exact identities, the `--spec` pitfall.
- **ae723db4 "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L = 0"** (part of 80ed3538, open): evidence
  CLAIM | CLAIM, verdict 6, primes 65521 and 65519, request M52/IIA10; depends_on qexp, M52's split core, msolve;
  checked_by pcross. The statement gives L explicitly.
- **b9112a7a "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0"** (part of 80ed3538, open): evidence
  CLAIM | CLAIM at six points mod 65521 (covers), verdict 8; missing: the plane mod two primes (no answer at 65521,
  cancelled at 65519; needs a reformulation), over Q.

Changed facts (each with a new `updated`):
- **80ed3538 "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0"**: its chart-B evidence entry moved to ae723db4;
  missing -> the chart L != 0 (b9112a7a), over Q; body points to the two chart facts and to verdict 14.
- **621bd608 "(AX)(ii-a) first target on h0 = 1"**: evidence unrefereed -> CLAIM | CLAIM, verdict 7, covers
  g0 (g0 + 8) != 0, depends_on adds M52's split core, checked_by pcross and Singular; missing -> over Q.
- **dc3541db "(AX)(ii-a) first target on h0 = 0"**: evidence unrefereed -> CLAIM | CLAIM, verdict 12 and the M41
  REVIEW addendum; checked_by pcross; missing -> completeness of the stage-9 eliminant (Open ends 2), over Q.
- **c4655d1a "(AX)(ii-a) first target on 8h0 + g0 = 0"**: AXP2b's entry unrefereed -> CLAIM | CLAIM, verdict 13,
  checked_by pcross; a second entry CLAIM | CLAIM for X37's first chart at 65521 and 65519 (verdict 13; depends_on
  qexp, msolve); missing -> AXP2b's outputs in git, over Q.
- **b99154b5 "(AX)(ii-a) on h0 = 0 fails at stage 9 at finitely many g0"**: new entry CLAIM | CLAIM, verdict 12
  (finiteness over the closure, degree 1316 in u = g0^2, at 65521 and 32003).
- **f55883cb "(AX)(ii-a) first target"**: missing -> the chart L != 0 off h0 = 1 (b9112a7a) mod p, over Q beyond
  M31's slices; notes: coverage (verdict 14) and second primes (65519 for every piece except h0 = 0).
- `knowledge/graph/layout.toml`: ae723db4, b9112a7a after 80ed3538; 80e146af after M48's core.

`swarm/sw facts revoke 80e146af --dry-run`: ae723db4, b9112a7a and 621bd608 would lose their status or level (through
depends_on); f55883cb and 80ed3538 would lose an entry or a part and keep their status. As intended. No job IDs are
in the fact files.

## Knowledge changes (made; rows in `knowledge/review_log.md`, "Review of M52 (20 Nov)")

- **Held-back M52 lesson** (`review_log.md`, "Pending M52 referee"): admitted, as **K19** item (5) with its caveat:
  the dimension count is right, but the one measurement says the k-robust subset is not the cheaper input, so send the
  full chart (heuristic count, one measurement). The "Pending M52 referee" section and the candidate-entry bullet
  under "For the orchestrator" are removed; the decision is in the new review_log section.
- **K18** (methods): Scope rewritten: M52's plane chart B refereed; the generic chart of both split cores (M48, M52)
  gave no answer at 84000 s; do not resubmit it as is. This settles R9 `LANES.md` C's candidate entry (no new number).
- **K43** (methods): Scope: the first chart decides 8h0 + g0 = 0 at stage 10 in 662-771 s (X37's 180 s "no answer"
  was a time cap), against 7.7 h / 172 GB native; use the chart on such lines.
- **K59** (methods): bullet added: specialise split charts, never rebuild them at a point; charts cover only if they
  split on the same factor (`chart.py --spec` pitfall).
- **K31** (methods): bullet added: msolve under `ulimit -v` without `OMP_NUM_THREADS` dies at start; not a memory
  result.
- **K7** (mathematics): Scope: "cost only" bullet rewritten (AXP2b and X37's chart refereed; the gain is mostly the
  chart, stage 11 a further factor of about 6); curve instance added (M52's chart L = 0 at stage 9); CEN3's degree
  added to the h0 = 0 finite set. Index line unchanged (still accurate).
- **K63** (mathematics): "Reopen if": (ii-a)'s split core closed chart B, not chart AN (K18).
- `knowledge/INDEX.md`: lines K18, K19, K31, K43, K59, K63 changed with their entries; in "Tool pitfalls", the
  "Controls and guards" bullet now has the split-factor pitfall (it can silently break a coverage argument) and the
  "Workstation" bullet the msolve start-up crash (it can be misread as a memory wall).
- `knowledge/attempts.md`, (ii-a): M27 AXP2b (CLAIM, verdict 13), M41 CEN3 (CLAIM, verdict 12, completeness owed),
  X37 (the diagonal at stage 10), M52 (rewritten: outcome, where it stopped, scope, ideas I11, I12), "Over Q" (second
  primes).

## Ideas and unexplained observations (made in `rounds/R9/IDEAS.md`)

- **I11** Chart AN of (ii-a) over the function field F_p(h0, g0) (M52's N1), with the referee's expectation of a large
  degree (C_B alone has degree >= 1124) and the first test (the t-degree on one random line).
- **I12** Weighted F4 on chart AN (M52's N2): one local line as a measurement; K70's prior is against planes.
- **I13** (new here) X37's first chart on more lines at stage 10 with time: its 180 s "no answer" on the diagonal was
  a time cap, so g0 = 6 (chart AN still open there) may also decide in about 20 min.
- **U1** rewritten with M52's O1 (6 of 13 stage-10 rows vanish on V9; three informative rows suffice at points; the
  exact relation c7 = c2 + 24 h0^2 g0 c0), and the lead K28.
- **U2** rewritten with M52's O3 (chart L = 0: a stage-9 curve of degree >= 1124, nothing at stage 10), CEN3's finite
  set on h0 = 0, and the observation that off these sets stage 9 fails everywhere, also on 8h0 + g0 = 0, so only
  h0 = 0 is special.
- **U3** rewritten with M52's O2 (every non-unit coefficient factor of the (ii-a) core is affine in s1), with X37's
  b1 = s1 + y2 as a candidate source.
- Not entered (a tool pitfall, now in K59): `chart.py --spec` at a point picks another split row.

## Open ends

1. **The plane chart AN (L != 0) mod two primes**, the one missing piece of the first target mod p. Not a resubmission
   (verdict 9; K18). Smallest next steps, both local: the first test of `rounds/R9/IDEAS.md` I11 (the t-degree on one
   random line) and I12 (weighted F4 on chart AN, h0 = 1, 3 GB).
2. **CEN3 completeness (one cluster job, about 2 h).**
   - Export: `swarm/M41/mkexport.py iia` -> `swarm/M31/runs/iia_L10.json` (sha256 589e1d85...).
   - Then, for P = 229 and 251: `python swarm/M41/even_line.py --p P --L 9 --target nr2 --rur 1 --export
     swarm/M31/runs/iia_L10.json --threads 8 --timeout 7200 --work $TMPDIR --json out/M41/cen3/even_h0e9_nr2_pP.json`
     (8 cores, 32G, 2 h).
   - Pass: degree 1316 (a lower degree only with an explained bad reduction), and `roots_g0` exactly CEN4's hits:
     {13, 46, 65, 164, 183, 216} at 229 and {86, 107, 144, 165} at 251. Optional control without hits: 223,
     `roots_g0` = [].
   - Fail (a hit missing from the roots, or a root that is no hit): e is incomplete or wrong, and CEN3's `[1]` at 65521
     and 32003 proves nothing. The script's root extraction is the fixed one (`int(-q[0] / q[1])`, M41 REVIEW Error 1).
3. **AXP2b outputs.** If `out/M27/AXP2bv2_p65521/` and `..._p32009/` still exist on the cluster: copy `gen.log`, the
   msolve lines and the nr2 answer head (stripped) into `rounds/R9/cluster_out/M27_AXP2b/`. Compare `gen.log` with the
   regeneration here (55 -> 29 conditions, `GUARDS: ['h0']`, unknowns nr2, nr3, ni2).
4. Optional, cheap: chart AN on g0 = 6 at 65521 and 65519 (`chart.py --spec g0=6 --chart AN --ratio 1` after
   `cluster/gen.sh`'s core build; about 10-15 min and 9 GB each by analogy with h0 = 1). It decides the first target on
   g0 = 6 at two primes.
5. Optional: one common second prime for all pieces. Only CEN3 at 65519 is missing: the same three steps as at
   65521 (8 cores, about 1 h); the diagonal at 65519 is done (verdict 13).
6. M52 housekeeping: the `work/` scripts cited in result.md into git (Errors 2); result.md's c7 bullet (Errors 1).

## Addendum 2026-11-21: cluster-result check of CEN3c and CEN3q (h0 = 0)

By the cluster-result checker (Claude Opus 5.5), 21 Nov, fresh context, no cluster access. Read: rows M41/CEN3c and
M41/CEN3q of `rounds/R9/JOBS.md`; the records and logs in `rounds/R9/cluster_out/M41_CEN3c/` and `M41_CEN3q/`; the
CEN3u, CEN3ax rows of `rounds/R8/JOBS.md` and `rounds/R8/cluster_out/M41_CEN3/`;
`rounds/R8/cluster_out/M41_CEN4_summary.txt`; `swarm/M41/even_line.py`, `axis_line_test.py`, `mkexport.py`; verdicts
12 and 14 and Open ends 2 and 5 above; facts dc3541db, b99154b5, f55883cb. Local runs on cores 16-19 under
`ulimit -v` 3 GB; helper scripts in scratch.

A1. **Input.** `mkexport.py iia` regenerated the export in 21 s / 0.16 GB: sha256 589e1d85a7eee1da...b7b1f65,
    byte-identical to `swarm/M31/runs/iia_L10.json`. The logs strip paths, so that the cluster used this file is the
    orchestrator's record (JOBS row CEN3c). `even_line.py`, `axis_line_test.py`, `census.py`, `qexp.py`,
    `qslib/engines/axis.py` and `qslib/msolve.py` are unchanged in git since 19 Nov 04:16 (the root-extraction fix),
    before CEN3u. Each copied eliminant record equals the JSON line of its log.
A2. **Completeness test (Open ends 2): PASSED.**
    - Logged: degree 1316 = RUR degree at 229, 251 and 223; status "eliminant in u = g0^2" (the script checks that u
      separates); guards ["u"] only (no pivot in u).
    - Refactored here (flint): squarefree, e(0) != 0, factor degrees as logged (229: 1, 1, 1, 1, 2, 552, 758; 251: 1,
      1, 3, 17, 26, 106, 1162; 223: 15, 43, 115, 218, 360, 565); the u-roots by a scan of all of F_p equal the logged
      ones: 229: u = 55, 103, 169 (squares) and 189 (a non-square), g0 = 13, 46, 65, 164, 183, 216; 251: u = 117, 154,
      g0 = 86, 107, 144, 165; 223: none.
    - CEN4 (stage 9 on h0 = 0, every g0 in F_p^*, NOANS 0, errors 0): hits exactly {13, 46, 65, 164, 183, 216} at 229,
      {86, 107, 144, 165} at 251, none at 223. The sets agree in both directions (no hit missing, no root without a
      hit).
    - Scope: the census sees only the F_p-rational roots (6 and 4 of the 2632 values of g0 over the closure). With
      the degree 1316 at six primes (65521, 32003, 65519, 229, 251, 223) this is strong consistency evidence that e
      is the whole eliminant, not a proof: a missing factor without F_p-roots at 229 and 251 would pass. CLAIM.
A3. **CEN3 at 65519.**
    - Step 1 (logged record, refactored here): degree 1316 = RUR degree, squarefree, e(0) != 0, factors 5, 34, 43,
      609, 625, no F_p-root (scan), so no census comparison is possible at this prime.
    - Step 2 (`even_line.py --L 10 --unit 1`, e appended): unit in 91 s / 0.9 GB on the cluster. Rerun here from the
      regenerated export and the copied record (2 threads): `[1]` in 467 s, 0.91 GB (7 min 50 s wall), the same 45
      conditions in 17 variables as logged. Reproduced.
    - Step 3 (second engine `qslib.engines.axis`, g0 symbolic, e(g0^2) appended): UNIT in 3361 s / 9.0 GB, as
      logged ("28 raw -> 28 conditions", "appended a polynomial of degree 2632 in g0"). Not rerun (9 GB).
    - `u2g0.py`: not in git, and its text is in no log (the logs strip its arguments to "python ~ ~ ~") and in no JOBS
      row, so I could not read or judge it. Its only traces are its line "g0 polynomial of degree 2632 from u-degree
      1316" and the degree 2632 that `axis_line_test.py` reports. A wrong interleaving would append another polynomial
      of the same degree, and step 3 would then test other values of g0. Step 3 at all three primes is therefore a
      second-engine check as logged, conditional on that helper; step 2 does not use it.
A4. **Grade, h0 = 0 (dc3541db).** CLAIM (three primes): stage-9 eliminant appended, stage 10 `[1]` by two engines
    sharing it; its F_p-roots equal the census hits at 229 and 251, and its degree is 1316 at six primes (A2-A3).
A5. **Grade, the finite set (b99154b5).** CLAIM (three primes): on h0 = 0 the stage-9 exceptional g0 are the roots of
    the eliminant of degree 1316 in u = g0^2 (at most 2632 values), checked against the census at 229 and 251, and
    stage 10 is unit on all of them.
A6. **Coverage (verdict 14).** The h0 = 0 row now reads: whole line, 65521, 32003 and 65519, CLAIM, completeness
    checked (A2). So 65519 is a common second prime of every decided piece of the first target; mod p only chart
    L != 0 off h0 = 1 is missing. Over Q unchanged.
A7. **`u2g0.py` (follow-up, 21 Nov).** The orchestrator copied it to `rounds/R9/cluster_out/M41_CEN3q/u2g0.py.txt`
    (six lines; their sha256 5407358c... checked here; cluster mtime 19 Nov 05:24, before CEN3ax at 05:26, so all
    three primes used this text). It reads the last record of the step-1 JSON, sets g = [0] * (2 len(c) - 1),
    g[0::2] = c, i.e. g[2i] = c[i] and odd coefficients 0, and writes {p, coeffs: g}. `even_line.py` stores
    `nmod_poly.coeffs()`, which is low to high (the logged lists end in the leading 1), and `axis_line_test.py` reads
    the list as sum c_k g0^k, so the appended polynomial is e(g0^2) of degree 2632. Run here on the 65519 record: the
    same output line, and the result equals e(x^2) as a polynomial (flint). **Correct; step 3 (the second engine) is
    no longer conditional on an unread helper at any of the three primes.**

Graph changes (`swarm/sw facts check`: no error in these facts):
- dc3541db: the evidence entry now quotes A4, primes 65521, 32003, 65519, verdict_refs verdict 12 and this addendum,
  requests add CEN3c, CEN3q, files add the two R9 directories and the CEN4 summary, depends_on adds qexp (the export);
  missing -> over Q, and `u2g0.py` in git; after A7: missing -> over Q, files add `u2g0.py.txt`.
- b99154b5: the CEN3 entry now quotes A5, without `covers` (the whole statement mod those primes), primes 65521,
  32003, 65519; files add the R9 records; depends_on adds qexp.
- f55883cb: body, "Second primes" line: 65519 for every decided piece.
Knowledge: `knowledge/attempts.md` ((ii-a), the M41 line and "Over Q"); K7's finite-set bullet (CEN3 at three primes,
completeness checked; row in `knowledge/review_log.md`).

Open ends: (a) `u2g0.py` into git: done and judged (A7). (b) Over Q: K65 on h0 = 0 (`knowledge/attempts.md`,
"Over Q").
