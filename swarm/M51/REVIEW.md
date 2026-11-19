Last updated 2026-11-19 09:31 by the referee of M51 (Claude Opus 5.5)

# M51 review (round 8): (AX)(i) at stage 10 for all (h0, g0, s0) mod p from CORE10 (gate failed)

**What I read:** `MISSION.md`, `PRIOR_ART.md`, `result.md`, `NOTES.md`, `ms51.py`, `h0core.py`, `h0lin.py`,
`h0nr2.py`, `rank10.py`, `queue1.sh`, all of `runs/`, `core10.log`, the (AX)(i) row and Q2 of `rounds/R8/STATUS.md`,
`KNOWLEDGE.md` K18-K62, and `swarm/M48/REVIEW.md`.

**How I ran things:**
- On scratch copies, in `.../scratchpad/ref_M51/`. Nothing was written to the repository except this file.
- Cores 8-11, at most 2.9 GB per process.
- msolve 0.11 `-g 2 -l 44` (with `-m 300` where the lane used it).
- My own scripts read CORE10 directly from `coresym_L10.json.gz` and M50's core from `elim_sym.core.out`. They use
  neither `m46lib` nor `qslib`. Their msolve inputs were then checked with `qslib.msolve.lint_file`; all pass.
- All my processes have ended.

## Verdicts

1. **The line (h0, g0) = (1, -2), every s0 != 0, stage 10, mod 65521 and 65519. CLAIM (two primes, two cores, two
   writers): the strongest grade a mod-p statement can get.**
   - **The statement.** CORE10 + guard h0 g0 s0 is `[1]` on this line, so no stage-10 jet of the M31 model has
     (h0, g0) = (1, -2) and s0 != 0 over the closure of F_p.
   - **Rerun of the lane's run.** `ms51.py --at h0=1,g0=-2,s0=t --chart core --pairs 300`: `[1]` in 90 s, 672 MB. The
     F4 profile is identical to the lane's (degree 14, top matrix 45407 x 49979).
   - **Independent leg.** M50's core, my own parser and writer, msolve called directly, at 65519 (the lane ran M50's
     core only at 65521): `[1]` in 92 s, 0.69 GB.
   - **Chart split and guard: correct.**
     - The decided run is the unsplit core, so no chart is involved. Chart B = core with core[2] -> r0, plus Q.
       Chart AN = core with guard Q. Since core[2] = 32 h0 g0 s0 Q s2v + r0, the two charts cover V(core) exactly. I
       recomputed Q by factorisation; it equals `QSTR` in `ms51.py`.
     - On the line the guard is -2t. The 18 pivots are constants (primes 2, 3, 5, 7 only) times h0^a g0^b s0^c
       (`core10.log`), so they are all non-zero for t != 0. M50's extra factor 8h0 - g0 equals 10 here.
     - So "unsplit `[1]`" covers h0 g0 s0 != 0 on the line, including s0 = -2h0.
   - **Controls.** I ran them on the same line with the same options. Both come back non-unit and finite, while stage
     10 is `[1]`:
     - chart B of the stage-9 core: 0-dimensional, vdim 1837, 17 s;
     - the unsplit stage-9 core + core[5]: 0-dimensional, vdim 6024, 214 s, 1.1 GB.
   - **The lane's planted control is weak.** It checks the pipeline only.
     - It was run on chart B with exact linear algebra, not with the decided run's options (unsplit, `-l 44 -m 300`).
     - Shifting the constants makes the system trivial. My planted point in the unsplit core is found in 0.05 s.
     - My planted point with t = 0 gives `[1]`, so the guard does act.
   - **What is still missing.** A non-msolve solver on the unsplit system. Singular `std` gave no answer. Under a 3 GB
     address-space cap it stopped with "no more memory" after 252 s at only 0.29 GB RSS (the same Singular failure
     as in M48's review). Under an RSS watchdog it ran 13 min without an answer (0.45 GB when killed).
2. **Chart B (Q = 0 only) `[1]` on the lines (t, -7, 2), (3, t, 2), (3, -7, t) and (3+5t, -7+2t, 2+11t). CLAIM.**
   - (3, t, 2) and (t, -7, 2) were run at both primes with both cores; (3, -7, t) and the random line at 65521 only.
   - **These lines are NOT decided.** The part Q != 0 was not run on them; on (t, -7, 2) the unsplit core crashes.
     Read the orchestrator's "chart B `[1]` on two more lines" as "half of two lines".
3. **The gate measurements. Accepted as measurements.**
   - Chart B on h0 = 3: degree-14 wall, with and without `-m 300`.
   - Unsplit core on the h-line: degree-16 wall.
   - h0 = 0 core: degree-12 wall.
   - The `results.jsonl` entries agree with `result.md`. Scope: msolve 0.11, 3 GB address space, 4 threads, 65521.
   - The decision was right (Errors 1 below; brief and K18). Re-running one wall myself would add nothing (see item
     8).
4. **Exact identities over Z. ACCEPTED** (re-derived with my own loader and flint, in 3 s).
   - core[14] = (2h0 - g0) core[2].
   - core[0] - core[13] = -4 s0 (2 nr2 - h0^2 + h0 g0 + 4 h0 s0) core[2].
   - core[18] = core[4] + 16 h0^2 g0 s0 core[3]. lc(core[4]) = lc(core[18]), so the lane's form simplifies.
   - Also checked: stage10[0..4] = the stage-9 core, and all 19 polynomials are primitive.
   - So 13, 14 and 18 lie in I_9 over Z[h0, g0, s0] without localisation.
5. **Rank modulo I_9. CLAIM, reproduced.**
   - The claim: 7, 10, 11, 13, 14, 16, 18 lie in I_9 at random parameter points; the other 7 have rank 5 together;
     {5, 6, 8, 9, 17} has rank 5; {5, 6, 8, 9, 12, 15} has rank 4.
   - I reran `rank10.py` at 65519 with a new seed: vdim 536, ranks 5 / 5 / 0 / 4, 4 s.
   - The total of 5 agrees with M50. "Generically in I_9" is a statement at random points: for 7, 10, 11 and 16 it is
     not exact.
6. **The subset {0-4, 5, 6, 8, 9}, chart B `[1]` on the random line. CLAIM** (one prime, half of one line). The
   measured point stands: dropping redundant polynomials does not lower the F4 degree.
7. **h0 = 0: nr3..nr6 and ni4..ni6 are linear with coefficients (nr2 + c) g0^a s0^b, c in {1/24, 1/32, 1/28, 1/36,
   3/104}. CLAIM, two primes.**
   - My rerun of `h0lin.py` at 65519 and 65521 reconstructs the same five rationals at both primes.
   - "exact mod 65521" is the wrong word (Errors 3).
8. **My own reformulation test, offered as the one concrete lead.**
   - **What it is.** A monomial rescaling of the unknowns: s1v = g0 s0 y1, s2v = h0^3 s0 y2, nr2 = s0 y3,
     nr3 = h0^2 s0 y4, ni2 = s0^2 y5. Each polynomial's parameter-monomial content is then removed. This is an
     automorphism of the torus h0 g0 s0 != 0, which is CORE10's domain of validity.
   - **How I found it.** By an LP on the Newton polytopes (`rescale_lp.py`).
   - **Degrees.** The maximal total degree falls from 27 to 21, and the sum of the degrees from 323 to 246.
   - **Random line, chart B.** `[1]` in 49 s, 0.67 GB, F4 degree 16 (3 threads). The lane's run took 140 s, 1.5 GB,
     F4 degree 21 (4 threads).
   - **Coordinate plane h0 = 3, chart B.** Killed at 2.9 GB after 341 s, at F4 degree 12. The LP restricted to
     (g0, s0) predicts almost no gain there (22 -> 21).
   - **Coordinate h-line.** The line degrees are unchanged.
   - **Verdict.** It costs nothing to apply in a future input, but it does not change the gate.

## Errors and overstatements

1. `result.md` Sec. 1, "Controls": "The heavier controls of the brief ... only calibrate a plane or h0 = 0 run, and
   none of those fit."
   - **This is wrong for lines.** PRIOR_ART control (a) was meant for lines, and it is cheap: chart B 17 s, unsplit
     214 s (item 1).
   - **The planted point** (`queue1.txt`, sl_B_plant1) is a pipeline check, not a calibration (item 1).
   - **For PRIOR_ART.** Its own control "stage-9 core + core[14] on the s-line" was ill-posed: core[14] is in I_9
     exactly (item 4). That system is the stage-9 curve, which is why it hit 2 GB.
2. `result.md` Table #3 and the bulletin of 08:56: "CORE10 and M50's core agree" holds at 65521 only (now 65519 too,
   item 1).
   - Row 3a and the summary of Sec. 1 should say that chart B decides only Q = 0 on those lines (item 2).
   - The Singular leg covers chart B only.
3. `result.md` Table #7: "exact mod 65521 (rational reconstruction)". Correct wording: "CLAIM: rational reconstruction,
   consistent at 65521 and 65519".
   - In Table #4, state (c) as core[18] = core[4] + 16 h0^2 g0 s0 core[3].
   - In (b), m L = -s0 (2 nr2 - h0^2 + h0 g0 + 4 h0 s0).
4. `result.md` Sec. 3: "Sign-symmetry charts" and "nr2 charts on h0 = 0" are listed as failures but were never run.
   - They were rejected on degree and size alone, so they are heuristic DEADs, not measured ones.
   - "Rescalings raise degrees" is not general. The LP rescaling of item 8 lowers them.
5. `result.md` Sec. 5: "the total parameter degree, not the number of parameters, drives the cost".
   - This is supported by lines, and by the fact that every CORE10 polynomial's total degree equals its parameter
     degree.
   - Item 8, however, shows that degree is not the whole story on a coordinate plane. Grade: heuristic.
6. `swarm/M31/runs/i3_L10.json` (11.7 MB), used by `h0core.py`, `h0lin.py` and `h0nr2.py`, is not in git and cannot
   be. Its sha256 is recorded only in `h0core.py`'s docstring. Harmless, but the h0 = 0 runs are reproducible only on
   this workstation (as with M41).

## STATUS changes (`rounds/R8/STATUS.md`, row (AX)(i))

- **mod p column**, append: "; line (h0, g0) = (1, -2), all s0 != 0, stage 10 (unsplit CORE10 + guard): `[1]` at 65521
  and 65519, M50's core at both primes (second writer: referee); calibrated controls on that line (stage-9 chart B:
  1837 points; stage 9 + core[5]: 6024 points) (`swarm/M51/REVIEW.md`)".
- **Missing column.**
  - After "reruns cancelled 18 Nov)", insert: "; CORE10 by direct F4 (M51): chart Q = 0 decides lines, but no plane
    in 3 GB (h0 = 3: F4 degree-14 wall, also after the referee's rescaling); the unsplit core (chart Q != 0) fails on
    a coordinate line; no cluster job (K18)".
  - Replace "guard loci h0 = 0 (AXh0), s0 = -2 h0 (AXm2h: no answer in 22 h)" with: "guard locus h0 = 0 (AXh0; M51's
    h0 = 0 core, 41 equations in 12 unknowns: degree-12 wall at 3 GB); s0 = -2h0, 8h0 = g0 and 16h0 + g0 = 0 are not
    guards of CORE10 (pivots constant x h0^a g0^b s0^c) and need no separate run once CORE10 is decided (AXm2h: no
    answer in 22 h in M25's form)".
- **Q2:** no change.

## KNOWLEDGE entries

### K63. (AX)(i) for all parameters by direct F4 on CORE10: the Q != 0 part is the wall
- Lesson: with Q the non-monomial factor of core[2]'s s2v-coefficient, chart Q = 0 decides coordinate lines in seconds
  and generic lines in minutes. But no plane fits in 3 GB, and the unsplit core (Q = 0 plus Q != 0) fails already on a
  coordinate line where Q = 0 takes 7 s. None of these lowered the F4 degree: equation subsets (stage 10 has rank 5
  modulo I_9), partial eliminations, substituting s1v, sign charts. A monomial rescaling of the unknowns, found by an
  LP on the Newton polytopes (x = m(h0, g0, s0) y on the torus), lowers the total degree from 27 to 21 and speeds a
  generic line 3x, but not the plane h0 = 3. Do not brief a cluster run of the full system or of a plane calibration;
  a successor needs a structural reduction of the Q != 0 part.
- Scope: msolve 0.11, 3 GB, 65521; the cluster was not tried. Same pattern as M48 (chart AN still running there, chart
  B 46 min) and M47 (plane 71 GB, no answer).
- Evidence: measured. Source: M51 `result.md`, `runs/results.jsonl`; `swarm/M51/REVIEW.md` item 8; added 2026-11-19
  by the referee of M51
- Reopen if: M48's chart AN (29629338) finishes and gives an AN/B cost ratio, or a formulation decides a plane of the
  Q != 0 part locally.

### K64. Positive controls for a unit test on a line: stage L-1, or stage L-1 plus one polynomial outside I_(L-1)
- Lesson: the finite control for a stage-L `[1]` on a line is the stage-(L-1) core in the same chart, or that core plus
  ONE stage-L polynomial whose normal form modulo I_(L-1) is non-zero. Check membership first: CORE10's core[14] is
  (2h0 - g0) core[2], so "stage 9 + core[14]" is a curve, and it blew 2 GB. Run the control with the decided run's
  options. On (1, -2, t) both controls are finite and non-unit (1837 and 6024 points, 17 s and 214 s), where stage 10
  is `[1]`. A planted point (constants shifted) is solved in 0.05 s; it checks only the writer, the guard and the
  parser.
- Evidence: measured. Source: `swarm/M51/REVIEW.md` item 1; added 2026-11-19 by the referee of M51

**Update to K40** (append): a leg written off the library still needs `qslib.msolve.lint_file` (K39). The referee of
M51 wrote `zg*(guard)-1` by hand. msolve 0.11 read it silently and wrongly: `zg*(x+y)-1` with x = 2, y = 3 gave
zg = 1. That gave one wrong `[1]` and one wrong non-unit before the lint caught it.

## Open ends and recommendation

- **Cluster: no request, and I advise against the calibration of `result.md` Sec. 5.**
  - Chart B on the plane h0 = 3 would decide one half of one plane. Even a full chart B would leave the Q != 0 part,
    which fails locally on a coordinate line.
  - M47's plane (71 GB, no answer) and M48's chart AN (3 unknowns; running since 05:07 at the last JOBS entry) say the expected return is
    low.
  - The free calibration is M48's AN (29629338). If it times out, record "chart Q != 0 of a 3-parameter
    monomial-pivot core by F4" as DEAD and close the direct route for (AX)(i). If it is `[1]`, record its AN/B cost
    ratio. Only then consider one job: full chart B of CORE10 in the rescaled form (item 8) at 65521, as a measurement
    and not as a decision.
- **Leads in `result.md` Sec. 5.**
  - The rank-5 structure on the degree-536 cover is M50's finding with a better basis ({5, 6, 8, 9, 17}). Turned into
    an elimination (norms of combinations on a 536-sheeted cover) it gives degrees in the thousands. It is a counting
    heuristic (5 conditions against 3 parameters), not a route.
  - The s2v-linear part is fully explained by item 4. Eliminating s2v in chart Q != 0 means a pivot Q with s2v
    quadratic elsewhere, so the degree grows by about 2 deg(r0) (K19 (2)). It is untested, and I do not expect a gain.
  - The h0 = 0 special values are real structure at two primes, but the nr2 chart built on them is 14 MB at degree 47.
    The five charts nr2 = -c alone are untested and cheap to write; they decide only those five slices.
- **What follows for (i) at all parameters.** No new lane on direct F4.
  - (AX)(i) at all parameters stays an explicit open hypothesis of Theorem 1. Generic validity is proved, and the
    census and this line are CLAIM.
  - A future lane is worth briefing only with a structural idea for the Q != 0 part. An example would be a stage-9
    criterion whose failure set is explicit and small, so that stage 10 needs checking only over that set (the K7
    pattern). M40's (R_A) failed for this once (mod 53).
  - Smallest next local step, if wanted: a Singular leg of the unsplit line with more time (it exceeded 13 min here).
    It would complete K40 for the one decided line; it is not decisive for anything else.
