Last updated 2026-11-26 18:07 by the referee of M88 (Claude Opus 5.5)

# Review of M88: (AX)(i) by weighted F4 on the cluster (T1 plane h0 = 3, T3 all three parameters, T2 ET0)

Referee: Claude Opus 5.5, fresh context, 26 Nov 17:06-18:08, cores 4-7, every computation through `swarm/sw run M88`;
local compute about 75 min of wall time (two runs at a time at most), peak 4.1 GB.
This review is also the cluster-result check of M88's answered jobs (W11H3L, W11H3, W11H3U, W11H3T, W11GEN3, W11S2,
W11ALL, ET0GEN, ET0L, ET0P2's main2B; `rounds/R11/JOBS.md` rows M88/*, logs `rounds/R11/cluster_out/M88_*`).
Read: `MISSION.md` (with "Scope added 25 Nov"), `PRIOR_ART.md`, `result.md`, `NOTES.md`, `cluster/README.md`,
`cluster/gen.sh`, `gen3.sh`, `gen_et0.sh`, `gate_inputs.sh`, `et0.py`, `swarm/M60/core60.py`, `ms60.py`, `spec60.py`,
`exp60.py`, `cmp_exp.py`, `swarm/M84/cluster/msolve_ckpt.sbatch` (answer printout), every copied log; facts 73f54d5f,
f785685f, 97c10cc1, 344bb284, 71997388, 8da8c3b8, 7ec0b7a5, 13abce5a, cf2727dc; `qslib/msolve_passes.jsonl`; K18,
K63, K67, K70, K82; R11 I39, I67, I75, I93, I94, U5, U32. Evidence files of this review: `swarm/M88/review/`
(`pointcheck.py`, `et0pts.py`, `msrun.py`, `runsh.py`, `h0test.sh`, `h0plane.sh`, `h0st.sh`, `ref_runs.txt`).

## Summary

- **T3 is sound as a CLAIM at two primes.** Both inputs are what `gen3.sh` writes (regenerated here byte for byte at
  both primes), the builds are admitted, the flags and the reading are right, and the `[1]` covers exactly
  h0 g0 s0 != 0 over the closure of F_p: the 22 pivots of the core are monomials in (h0, g0, s0) with non-zero
  constants (printed from the regenerated cores at both primes), the export reduces mod p without loss at both primes,
  and the Kummer substitution keeps a `[1]`. A new fact records it (0ff527cf).
- **T1 is sound** at both primes; the 65519 run's v3 build is admitted (M91's suite, PASS 25 Nov 13:15, the same
  binary). I reproduced the 65519 plane on the workstation build: `[1]`, identical F4 counts. 97c10cc1 gets a second
  solver (F4 against X38's certificates; same exporter and core, K57).
- **What remains of (i) mod p: only the guard plane h0 = 0.** g0 = 0 and s0 = 0 are outside (i) (Errors 1).
- **T2's split is exact** (code read; its pivot assertions run at both primes); e24 and e32 are `[1]` at both primes,
  main2B at 65521; the rest is running.
- **New (a referee's first test, not the lane's):** M60's pipeline also works on h0 = 0 at stage 11. The core on
  (0, g0, s0) has monomial pivots (guards g0 s0), 70 rows in 14 unknowns, and **the whole plane h0 = 0 is `[1]` at
  stage 11 mod 65521 and mod 65519 in 2.5-3 min at 1.8 GB on the workstation** (level weights; DRL dies at 3 GB on a
  line). If an independent rerun confirms it, (i) at finite stages holds mod p on all of g0 s0 != 0 (section "The
  guard plane h0 = 0", Open ends 2; R11 I95).

## Verdicts

1. **T3: (AX)(i) at nominal stage 11 on all (h0, g0, s0) with h0 g0 s0 != 0, mod 65521 and mod 65519** (`result.md`
   Sec. 1, row 1). **CLAIM (two primes), cluster-result checked.**
   - Inputs: `w11all_65521.ms` 2e0d72b8..., `w11all_65519.ms` 99d7d4b0... in the driver logs; `gen3.sh` regenerated
     here from an empty directory writes them byte for byte, with the raw export 5ea8f2d2... and the other four
     inputs per prime (65521: 318 s; 65519 reusing the export: 212 s). The generator's own hash check passed on the
     cluster too (W11GEN3 logs).
   - Code that ran: msolve only, one segment each (Restarts 0), binaries master-znver4 079957cf7dd9 (65521, EPYC
     9474F) and master-spr 128034541113 (65519, Xeon 8580), both in `qslib/msolve_passes.jsonl` with PASS.
   - Flags `-g 2 -l 44 -m 300 -t 32`, characteristic in the input header; `-l 44` at a prime in (2^15, 2^16) is sound
     for a `[1]`. Answer: the driver prints the answer file's body `[1]:`, and both logs end "Grobner basis has a
     single element / No solution" (f4prof). Lint: one exact duplicate row (harmless).
   - F4 at both primes: 330470 pairs reduced, 3.3e10 GM checks, largest matrix 297090 x 740972 at degree 27, maximal
     degree 28 (identical counts at the two primes up to one row).
   - Missing for more: a second exporter (K57); a second engine at this size (not feasible; at samples see 2); over Q
     (I67).
2. **The region and the derivation over Z_(p)** (`result.md` Sec. 1: "all 22 pivots are monomials ... the only
   guards are h0 g0 s0"). **ACCEPTED (exact, code read and pivots printed at both primes).** The chain:
   - qexp's raw conditions equal all conditions of nominal stage <= 11 for g0 != 0 (8da8c3b8, Fact E, ACCEPTED for
     every call); their coefficients reduce mod p (core60's `red` fails on a p in a denominator) and the exact export
     reduced mod p equals the mod-p exporter's on all 87 conditions, at 65521 (M60, `cmp_exp.py`) and at 65519 (here:
     "compared 87 conditions: 0 differ"), so no pivot constant of the exporter vanishes mod p;
   - core60 eliminates 22 unknowns with pivots c h0^a g0^b s0^c, c != 0 mod p (listed in `review/ref_runs.txt`
     Sec. 4, 9 from `core3_65521.pkl` and `core3_65519.pkl`: guards exactly [s0, h0, g0] at both), divides out only
     guard factors, and drops only the pivot rows: an equivalence of solution sets over the closure of F_p off
     h0 g0 s0 = 0;
   - ms60 multiplies the guard h0 g0 s0 (from the core's expressions) by the pivot guards (the same factors): the
     Rabinowitsch row is zg0 (h0 g0 s0)^2 - 1, the same locus;
   - the Kummer substitution x -> x^w on the five unknowns keeps a `[1]` (7ec0b7a5).
   So T3's `[1]` says: no invariant stage-11 jet over any (h0, g0, s0) in the closure of F_p with h0 g0 s0 != 0. Sample
   checks (independent of core60, ms60 and the weights): at three random points mod 65521 and two mod 65519 the raw
   conditions themselves (87 rows in 28 unknowns, no elimination) are `[1]` by msolve and by Singular `std`, as are
   the core and the weighted core there. Positive control: core60 on the stage <= 9 rows (same code path) at a random
   point has vdim 536 by msolve and by Singular, the degree of the stage-9 cover counted from CORE10 (13abce5a): the
   elimination keeps points.
3. **T1: the plane h0 = 3 at stage 11, g0 s0 != 0, `[1]` mod 65521 and 65519; a second solver for 97c10cc1**
   (`result.md` row 2). **CLAIM (two primes), cluster-result checked.**
   - Inputs 83fe8365 (65521) and f85dbd2e (65519) as `gen.sh` writes them (the generator's check on the cluster;
     `gen.sh 65519` regenerated here byte for byte, raw e29f59d1). The plane core's 22 pivots are monomials in
     (g0, s0) (one numeric), its guards g0, s0, the guard row zg0 g0^2 s0^2 - 1 (`review/ref_runs.txt` Sec. 9): the
     domain is exactly 97c10cc1's.
   - 65521: master-spr (admitted), 334 s, 4.8 GB. 65519: master-v3 2cdbb960cef0 on a Xeon Gold 6338, 190 s, 4.9 GB.
     **The v3 build is admitted**: M91's v3 suite run passed on 25 Nov 13:15 (registry entry msolve-master-v3, sha256
     2cdbb960cef0323f..., the prefix the driver logged at 11:31); the run predates the pass, the binary is the same,
     so the answer counts. I reran the 65519 plane on the workstation's admitted build: `[1]` in 517 s at 4.1 GB
     (4 threads), with the cluster's F4 counts exactly (46172 pairs, 726068752 GM checks, largest matrix
     22304 x 69555).
   - Same answer as X38's certificates at two 31-bit primes, by another algorithm (F4 against line certificates,
     resultants and a residual closure): a second solver. Not a second exporter or core (both use qexp and core60's
     plane core, K57). The plane is inside T3's region (h0 = 3 != 0).
4. **W11S2: the plane s0 = 2, h0 g0 != 0, `[1]`** (`result.md` row 3, "one prime"). **CLAIM (two primes),
   cluster-result checked**: 65519 (znver4, 271 s, 5.0 GB) and 65521, whose OUT row arrived after `result.md` (job
   30482555, master-spr, 438 s, 5.0 GB, `[1]`; JOBS 11-26 17:06). Inputs aa262267 / 83ffb0cd regenerated here. Implied
   by verdict 1 (s0 = 2 != 0).
5. **Calibrations** (`result.md` row 4): w11allp `[1]` (65521 znver4 124 s / 3.4 GB; 65519 v3 98 s / 3.5 GB), the lines
   w11alll and w11s2l `[1]` in 2-4 s (W11GEN3), T1's line `[1]` (W11H3L), the uncapped plane `[1]` (W11H3U, 157 s,
   17.3 GB). **CLAIM, checked; nothing new** (all inside verdict 1's region).
6. **T2's split of ET0 by e3_3** (`result.md` row 5, Sec. 4). **ACCEPTED (exact, by construction; code read line by
   line).** In `et0.py` `build()`: 'main' eliminates w8, w7, w6, w5, w3 with rows 10, 8, 5, 3, 1 by
   c rows[k] - d rows[r], asserting at each step that every factor of the current pivot c lies in
   {g, s, e3_3 - 1/24, e3_3 - 1/32} and that w_j has left every other row; the guard becomes
   z g s (e3_3 - 1/24)(e3_3 - 1/32) - 1; main2 also divides by those factors (non-zero in the chart); main2A eliminates
   w0 with row 0 (pivot c s P0, P0 asserted to be the one other factor, linear in e3_3) and guards P0; main2B
   substitutes the root of P0 in every row and in the guard; e24, e32 substitute e3_3 into the full ET0. So ET0's
   solutions with g s != 0 are the disjoint union of those of e24, e32, main2A and main2B, and ET0 is empty iff all
   four are. The assertions ran at both primes (the generator on the cluster, `gen_et0.sh 65521` here: 15 targets'
   hashes OK, among them M70's ET0 13ec0f87 and the four charts). At two random points of h0 = 0 mod 65521 the full
   ET0 and the four charts are all `[1]` (consistency only; the control is `[1]` there too).
7. **ET0's charts e3_3 = 1/24 and 1/32 are `[1]` on the whole plane h0 = 0, g s != 0, mod 65521 and 65519** (rows
   6-7). **CLAIM (two primes; one writer, one engine), cluster-result checked**: ET0GEN 30476302/03 (master-spr), hashes
   82f9b4f5 / 108851e4 (65521) and 6c947357 / 180a0d62 (65519) checked by the generator, UNIT in 47-145 s; the same on
   the workstation (M88's runs). Their positive controls (the even core with e3_3 fixed, `-l 2`) are non-unit (1859 and
   2004 elements): C0 meets both values, so the charts are not empty by accident.
8. **ET0's chart main2B is `[1]` mod 65521** (row 8). **CLAIM (one prime), cluster-result checked**: job 30478082,
   input e1a5ad8a (generator check, and regenerated here), master-znver4, 29 min, 15.9 GB, `[1]:`.
9. **ET0 on lines and the controls** (rows 9-11): `[1]` on the generic line for the full ET0 (340 s) and the main
   chart (58 min, 23.6 GB), the line s = 2 locally; DRL on the generic line OOM at 190 GB after 10 h 52 (unfinished,
   not a result); the controls non-unit with exact linear algebra. **CLAIM (65521) / measured, checked.**
10. **The OpenMP wait-policy pathology** (row 12). **Measured, checked** (W11H3T logs); already K89.
11. **The price table** (Sec. 3). Graded item by item:
    - line -> plane, 60-90x in time and 20-40x in memory: **measured**, one run per formulation (T1's: 3.8 s -> 334 s,
      0.22 -> 4.8 GB on spr; the three-parameter core's: 2.0 s -> 124 s, 0.09 -> 3.4 GB on znver4). The s0 = 2 plane
      (271-438 s, 5.0 GB) agrees.
    - plane -> three parameters, about 410x in time and 50x in memory: **measured** for the pair at 65521 (same build
      and CPU family, 16 against 32 threads). At 65519 the pair crosses builds (v3 plane 98 s, spr volume 99201 s:
      about 1000x), and the identical F4 run took 1.95x longer on the Xeon 8580 than on the EPYC 9474F: say 400-1000x,
      node-dependent (Errors 4).
    - (i) at stage 11 mod p for 104-186 CPU core-h, 14-28 h, msolve peak 161 GiB per prime: **measured**. Under DMTCP
      Slurm's batch peak was 380 GiB (= the request) at both primes (Errors 3): a checkpointed run needs a 380 GB node.
    - the earlier guess of 200 days at 600 GB (`rounds/R10/STRATEGY_i.md` l. 145, 201): quoted correctly.
    - a fourth parameter at 230-460 days and about 9 TB: **heuristic**, labelled so. Constant factors are an
      assumption the data contradict mildly (the third direction cost 5x the second): read it as a lower estimate.
      (i) has no fourth parameter; the candidate is (AX_p), another system.
    - `-m 0` against `-m 300` on the plane (2.1x faster, 3.6x memory) and "uncapped volume about 600 GB": measured /
      heuristic, as labelled.
12. **The structure statements** (Sec. 7). "DRL's top forms contain no unknown" and the e3_3-pivots: **exact** (top
    forms and assertions). "msolve's DRL is the wrong order for (i), a covering weighted order the right one":
    **measured**, not exact (Errors 5). "Each new direction multiplies the cost x60-90, then x400": measured, two
    systems. "Systems with points cost more than the inconsistent ones near them": measured, three controls.
13. **The reading of the pending T2 answers** (Sec. 4) is right: a full-ET0 `[1]` at both primes, or main2A plus
    main2B at both primes with e24 and e32, gives 344bb284 at CLAIM by dd5bb762 and 841e645a; a non-unit under
    `-l 44` must be rerun with `-l 2`. **ACCEPTED (as a plan).**
14. **Tools** (Sec. 6): the three generators are fail-closed and reproduce their tables (verdicts 1, 3, 6);
    `f4prof.py` loses rounds at a checkpoint (Errors 6). **Checked as used.**

## The guard plane h0 = 0 at stage 11 (the referee's first test; R11 I95; not a verdict on the lane)

Question 2 of my brief asked what remains of (i) mod p after T3: only h0 = 0 (Errors 1). M88 attacked it at stage 10
through ET0 (Theorem 2). Theorem 1 needs only some finite stage (f785685f; X40 verdict 13), so I tried M88's own
pipeline at stage 11 on that plane (records in `review/ref_runs.txt` Sec. 8):
- `exp60.py 11 0 sym sym` (27 s; raw f33e0798...), then `core60.py RAW p - t u --order lin`: 12 pivots a2v-a8v,
  s3v-s7v, all monomials c g0^a s0^b (c != 0 mod p; guards exactly g0, s0); 70 rows in the 14 unknowns s1v, s2v,
  nr2-nr7, ni2-ni7 (the nr/ni chain keeps no pivot at h0 = 0: in T3's core those pivots carry h0).
- Level weights s1v 3, s2v 5, nr_k 2k - 2, ni_k 2k - 1 (a guess in the spirit of M60's vectors), `ms60.py --wsub`,
  `-g 2 -l 44 -m 300`, 4 threads, the workstation's admitted master build:
  - the line (0, 2t - 7, 2 + 11t): `[1]` in 6.2 s at 0.09 GB; the same line in DRL was killed at the 3 GB cap;
  - **the plane h0 = 0, all g0 s0 != 0: `[1]` mod 65521 in 149 s at 1.8 GB and mod 65519 in 170 s at 1.8 GB**
    (inputs f508553a..., 03f24313...; 38714 pairs at both primes, F4 degree 21, largest matrix 34068 x 61364);
  - at two random points (0, g0, s0) mod 65521 the raw conditions (85 rows, 28 unknowns, no elimination) and the
    core are `[1]` by msolve and Singular (weak: a generic point of h0 = 0 carries no stage-9 jet at all, M64, M70);
  - stage <= 10 alone on the same plane (core60 `--stages 5,...,10`, 40 rows in 12 unknowns): no answer at 900 s and
    3.5 GB locally (unfinished, not a result): the stage-11 rows are what makes the plane cheap;
  - positive control (stage <= 9 on the line, where C0 has points; `-l 2`): stopped at 3 GB after 14 min at F4
    degree 28 (unfinished), as M88's controls were expensive too. So on h0 = 0 no control has shown yet that this core
    sees points; T3's core passed one (verdict 2: vdim 536).
- Reading: if confirmed, (i) holds at stage 11 on h0 = 0, g0 s0 != 0, mod both primes (CLAIM), and with 0ff527cf
  (AX)(i) at finite stages holds mod p on all of its domain g0 s0 != 0, at the single stage 11. It is my own
  computation, so I did not enter it in the graph: it needs an independent rerun (Open ends 2).

## Errors and overstatements

1. **g0 = 0 is not part of (i).** `result.md` Sec. 1 (T3: "with T2 ... except s0 = 0 (outside (i)) and g0 = 0"),
   Sec. 4 (last bullet: "leaves only g0 = 0 open"), Sec. 8 (idea "the g0 = 0 plane of (i) (the last guard plane
   inside (i) besides h0 = 0)") and Sec. 9 item 3; the brief says the same. (i) is stated for g0 != 0 (73f54d5f; the
   normal form of (AX), 71997388), its finite-stage form and Theorem 1's scope D_ell need g0 s0 != 0 (f785685f,
   6394de0d), and s0 = 0 is the conclusion, not a region. Correct: with T3, only the guard plane h0 = 0 remains of
   (i) mod p (stage 10 by ET0, 344bb284, or stage 11 by the core on h0 = 0, Open ends 2). The edge g0 -> 0 matters
   for real-analytic arguments (I56, I82) and belongs to (AX0), not to (i).
2. **W11S2 is decided at both primes** (`result.md` row 3 and Sec. 5 say one prime and "no OUT row"): the OUT row came
   at 17:06 (verdict 4).
3. **Memory of the three-parameter run.** "161 GiB" is msolve's own peak (GNU time). Slurm's batch-step peak was
   398458780 KiB = 380 GiB, the request, at both primes (JOBS rows 11-26 03:34 and 17:00; K82: the image writes count).
   A planner reading only "161 GiB" would request too little for a checkpointed run.
4. **"Plane to all three parameters: about 410x"** holds for the 65521 pair only; at 65519 the pair gives about 1000x
   (other builds and CPUs). Node speed differs by 2x on the identical F4 run (verdict 11).
5. **Sec. 7, first bullet, "(exact)":** the top-form facts are exact; "DRL is the wrong order, a covering weighted order
   the right one" is a measured judgement on the forms tried.
6. **The 65521 F4 profile** (`rounds/R11/cluster_out/M88_W11ALL/T3_65521_w11all.f4prof.txt`): its totals (2761 rounds,
   330081 pairs) miss 3 rounds / 389 pairs against msolve's own count (330470 pairs reduced; the 65519 profile agrees
   with msolve). `f4prof.py` drops a few lines of a log written across checkpoint images. Profile only; no answer
   depends on it.

## Graph changes (`swarm/sw facts check` passes)

- **New: 0ff527cf "(AX)(i) at stage 11 on h0 g0 s0 != 0 (M88)"** (finite statement, group (AX)(i), part of
  f785685f, status open): one CLAIM entry (verdicts 1-2; primes 65521, 65519; engines M60's core, weighted F4, msolve
  master; checked_by Singular at samples); missing: over Q, a second exporter. Placed in `layout.toml`. The
  referee's own stage-11 plane h0 = 0 (section above) is not entered: it needs an independent rerun first.
- **97c10cc1** "(AX)(i) at stage 11 on the plane h0 = 3 (X38)": now a part of 0ff527cf (its plane lies in that
  region); a second CLAIM entry, F4 at 65521 and 65519 (verdict 3); `missing` no longer lists a second solver.
- **344bb284** "(AX)(i) on the guard locus h0 = 0": a CLAIM entry with `covers` (the charts e24, e32 at both primes,
  main2B at 65521 of M88's split; verdicts 6-8); `missing` rewritten (main2A or the full ET0 pending; 65519).
- **f785685f** "(AX)(i) at finite stages": note (parts at stage 11) and `missing` (mod p only h0 = 0 lacks a part).
- **73f54d5f** "(AX)(i)": the note on planes updated (stage 11 decided mod p off h0 g0 s0 = 0).

## Knowledge changes

- **K63** rewritten (title and lesson): the 3 GB / DRL wall stands, but weighted F4 with master on the cluster decides
  (i) at stage 11: planes in minutes at 5 GB, all three parameters in 14-28 h at 161 GiB (CLAIM mod p); h0 = 0's own
  core; index line.
- **K18**: M88's run added to the decided list in Scope; index line unchanged in substance.
- **K67**: "three parameters: no method yet" now reads: over Q none; mod p weighted F4 (M88), one run.
- **K82**: master under DMTCP at volume size (two 14-28 h runs, images written, no restore needed); Slurm's peak 380 GiB
  against msolve's 161 GiB.
- **attempts.md**: M88 lines under (AX)(i) (stage 11 all parameters; T1) and under the guard locus h0 = 0 (ET0 split).
- **review_log.md**: a section for this review.

## Ideas and unexplained observations (`rounds/R11/IDEAS.md`)

- I39 (ET0): state set to "partly worked" with the charts decided and what runs.
- I75 (the scale of the unknown weights against the parameters): M104's referee had set it to "did not work alone;
  not to be carried over"; I added M88's own tests (x1 fastest on (i)'s lines; every (i) plane and the volume closed
  at x1). Settled.
- I67: its reason updated (a mod-p UNIT now exists on all of h0 g0 s0 != 0 at stage 11).
- U5: "mod 65521" updated to both primes, cluster-result checked.
- New: I95 (i) on h0 = 0 at stage 11 by M60's pipeline (the referee's plane runs above, `[1]` at both primes); I96
  Route D for (AX0)(i) (ea4faafd; M88 Sec. 8); U42 the third direction cost 5x the second; U43 why the e3_3-pivots are
  24 e3_3 - 1, 32 e3_3 - 1 (and 280 e3_3 - 11).
- Not entered: M88's "g0 = 0 plane of (i)" (Errors 1); its lift idea is I67.

## Open ends

1. **T2's running jobs**: the full ET0 (30476306 at 65521, 30476308 at 65519) and main2A (30478081, 65521). Each
   needs its cluster-result check; Sec. 4 of `result.md` says how to read them. At 65519 main2A and main2B were not
   requested (README ET0P2 with P = 65519 if the full ET0 there does not close).
2. **h0 = 0 at stage 11 (I95): an independent rerun, then a part fact under f785685f.** The plane is `[1]` at both
   primes in my local runs (section "The guard plane h0 = 0"). Recipe (`review/ref_runs.txt` Sec. 8): `exp60.py 11 0
   sym sym RAW`, `core60.py RAW P - t u CORE --order lin`, `ms60.py CORE TAG --wsub
   s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13 --write-only 1`, msolve
   master `-g 2 -l 44 -m 300`; expected hashes f508553a... (65521), 03f24313... (65519). A fresh agent (or the
   cluster, minutes at 16 cores) should regenerate and rerun it, with a positive control (the stage <= 9 rows of the
   same core on a line of h0 = 0, `-l 2`: non-unit expected over the points of C0; it needs more than 3 GB) and a
   second engine on a line (Singular), and then write the fact "(AX)(i) at stage 11 on the plane h0 = 0". 344bb284
   (stage 10) stays ET0's; Theorem 1 does not need it once the stage-11 fact stands.
3. A second engine for e24 / e32 (`result.md` Sec. 9 item 1): Singular on e24's generic line first.
4. M104's W11ALL twin at W3 g4 (I93): calibration only, as M88 says.
