Last updated 2026-11-26 14:50 by the prior-art check of M104 (Claude Opus 5.5)

# M104: weights for plane-sized weighted F4 runs: the scale lambda* and the guard weight (R11 U32, I75)

You are lane M104 (Claude Opus, effort xhigh). Rules: `rules/COMMON.md`, `rules/LANE.md`. Cores 12-15 (reassigned by the orchestrator at launch, 26 Nov)
(`swarm/.state/M104.cores`), 3 GB per process, `SW_MEM_GB` up to 6 for one run at a time when `free -g` allows; at most
two heavy processes at once (the workstation is shared). Kind: **target lane** (proposed by the prior-art check; the
user chooses). No time limit; the stop criterion is below.

Read `PRIOR_ART.md` first. Its first test (table there, `runs/results104.jsonl`) changed the question: do not redo it.

## Working style

- Create `NOTES.md` at once with a status line; record results (file, evidence word) and dead ends as they come; a
  successor must be able to continue from `MISSION.md` and `NOTES.md`. `swarm/sw sync M104 <TAG> "<one line>"` after
  each notable result. Inputs and logs go to `scratch/` (git-ignored); commit generators, sha256 and the small
  profiles (`runs/`).
- Every run through `swarm/sw run M104` (msolve through `run104.py` or `qslib.msolve.run_msolve`); record CPU time,
  peak memory, closing degree, zero reductions and the msolve mode (`-g`, `-m`, threads) of each run: rankings change
  with the pair cap (`PRIOR_ART.md`, ET0 rows; K60). Wall times on the workstation are noisy: compare CPU times.
- Do not edit other lanes' files; read-only use of their generators is fine (as `gen104.py` uses M97's `z0lib.py`).
  If you change shared code (qslib, drivers), work in your own worktree (K87).

## The question

Weighted F4 (Kummer substitution, K70) decides plane-sized runs that DRL cannot (M61's (ii-a) plane, M88's W11ALL,
M97's Z_0 plane today). Two knobs were found to matter on lines (`PRIOR_ART.md` items 1-5):
- the scale of the unknown weights against the parameters: a U-shape; the row statistic **lambda*** (the least
  scale at which every row's top form contains the row's highest-unknown-degree terms; `prof104.py`) was the best
  scale or tied with it on every system profiled (Z_0, (i) at stage 11, W11ALL's core, ET0); never below 1, never a
  parameter weight other than 1;
- the weight of the **Rabinowitsch (guard) variables**, weight 1 in every run so far: weight 2-4 cut CPU about 3x and
  memory 2-6x on two systems' lines (Z_0, (i)) and closed Z_0's generic line, unfinished at 2.6 GB without it; on
  ET0's line it hurt (1.4x slower, and unfinished at x2 z2). No rule for it yet.
Do they carry to planes, and is there a short calibration that picks both for any new plane or multi-parameter run?
As a side question (not a deliverable): why the guard weight helps on two systems and hurts on ET0.

## What is known (pointers)

- Soundness: a Kummer substitution of any variable (unknown, guard or parameter) keeps `[1]` (fact 7ec0b7a5; K[z'] is
  free over K[z]); a `[1]` at a prime in (2^15, 2^16) with `-l 44` is sound (`rules/CLUSTER.md`). vdim is multiplied
  by the product of the weights (K70 controls).
- The scale data: `PRIOR_ART.md` table; M61's x1-x4 and their F4 profiles (`swarm/M61/runs/`, line 2 of each log);
  M88's line calibrations (`swarm/M88/prior/line_calibration.txt`, `swarm/M88/runs/f4_w11alll*`).
- Plane results to compare with (same input, other weights): Z_0 at x2, 65521: `[1]` 6932 s, 122.5 GiB (32 threads,
  JOBS OUT 11-26 13:42); (i)'s plane h0 = 3 (W11H3, input 83fe8365, x1 = (2,1,3,2,5)): 334 s / 4.79 GB at 16
  threads (-m 300, Xeon 8562Y+), 157 s / 17.3 GB uncapped (M88 NOTES 11:38); (ii-a)'s chart AN plane at x2: 6.2-7.4 h,
  183-185 GB (master, M88's price); W11ALL at W3: 14 h 08, 161 GiB.
- Not a predictor: M61's reading (pure parameter monomials in top forms; `PRIOR_ART.md` item 2); the fibre boundary
  dimension of M93's scan (W3 is "bad" there and closed).

## What is wanted (deliverables)

1. **Plane A/B on the cluster** (requests below, submit at once): P1 ((i)'s plane h0 = 3 in four weightings, minutes
   each) and P2 (Z_0's plane at x2 g2, 65521, against the x2 answer). Read the answers with the F4 profiles. Only if
   P1 or P2 shows a plane gain: P3, (ii-a)'s chart-AN plane at x2 with its guard weighted (regenerate with M61's
   `chart61.py`/`gen.sh`, read-only), against 6.2-7.4 h / 183-185 GB.
2. **Lines on two more systems** (local): (ii-a)'s chart AN on M61's generic line l1 (regenerate the input; lambda*
   at (2,4,1,1,2): does it predict x2, the measured best? then the guard weight at x2); ET0's generic line
   (5 + 3t, 2 + 7t) at WP and x2 with guard weights 1 and 2 (M88: the full ET0 weighted `[1]` in 340 s / 3.4 GB on the
   cluster, ET0L 30476310; locally above 3 GB: cluster if it does not fit), and one look at why the guard weight hurt
   on its line s = 2 (`PRIOR_ART.md` rows).
3. **A calibration tool** in `swarm/M104/`: given an msolve input, the names of its parameters and guard variables,
   and one or two generic in-plane lines, it prints lambda*, writes the variants (scale 1 and lambda*; guard weight
   1, 2, 4 and about the median unknown weight), runs them on the lines and prints the table. Tested on the five
   systems above (Z_0, (i) at stage 11, W11ALL's core, ET0, (ii-a)'s chart AN). Promotion
   into `qslib` is the orchestrator's decision.
4. **The rule with its scope** in `result.md`, written as a proposed rewrite of K70 (the referee edits `knowledge/`):
   which scale and guard weight to use, how to calibrate, where it was tested, and what it does not predict (the size
   of a plane's gain).
5. Application, after 1-4 and only if the guard weight carries to planes: M77's Q2PLANE (`swarm/M77/`, input
   `scratch/q2ms_sym_sym_p65521.ms`, DRL, about 50 variables, running unweighted on the cluster since 23 Nov; its line
   h0 = 1 died at 2.5 GB locally in DRL): a covering weight vector (M60's / M88's search), lambda*, the guard weight,
   on its line h0 = 1 (`scratch/q2ms_1_sym_p65521.ms`); if a weighted line closes, write a weighted Q2PLANE request.
   Also any pressure plane input the orchestrator names by then (do not build one; M100 owns the pressure count).

Stop when 1-4 are done (P1, P2 answered or unfinished with their profiles), or when P1 and P2 both show that the
guard weight does not help on planes (then write that, skip 5, stop).

## What we learn

- If it works: plane and multi-parameter runs (the pressure planes to come, Route-D-type runs, M97's twins, Q2PLANE)
  get their weights from a few minutes of line runs and a row statistic, and the guard weight may move runs that
  died at 128-380 GB inside the limits.
- If it fails (no plane gain from the guard weight, or lambda* wrong on (ii-a)): K70 keeps "measure x1 against x2 on
  a generic line", with the U-shape, the sharp bad side (lambda < 1, parameter weight > 1) and the negative result on
  row predictors; U32 is then closed as "system-dependent, measure".

## Standards

- Every `[1]` here is a CLAIM mod p and duplicates an existing statement in another formulation (same engine): it is
  calibration, not a new fact. Report an unexpected non-unit at once (it would contradict a decided statement):
  rerun with `-l 2` before believing it.
- Lint every input (`python -m qslib.msolve lint`); keep each input's sha256 with its run.
- A run stopped at a local limit is unfinished, never a result (and never "x is worse" without saying so).
- Rankings from single runs: repeat the decisive comparisons once (another line or the other prime).

## Cluster requests (write them into `cluster/README.md`, then ask: `rules/LANE.md`)

The scripts below must be committed first (`swarm/M104/prof104.py`). Commands from the root of the orchestrator's
checkout; msolve master; `OMP_WAIT_POLICY=PASSIVE` (the drivers set it).

- **P1** ((i)'s plane h0 = 3, stage 11, 65521; minutes each). One job: M88's generator (`swarm/M88/cluster/gen.sh
  65521 $OUT`, hash-checked, writes `w11h3_65521.ms`, sha256 83fe8365...), then `python -B swarm/M104/prof104.py
  $OUT/w11h3_65521.ms --par t,u --rekummer $OUT/<variant>.ms --w <weights>` for x1 g4 (`zg0=4`), x2
  (`s1v=2,nr2=2,nr3=2,ni2=2,ni3=2`) and x2 g4 (both), then `qslib/cluster/gen_solve.sh ... -G g2 -l 44 -m 300 -t 3000
  -j 16` on the four inputs (x1 g1 included, as the same-node baseline). 16 cores, 64G, 4 h, mit_preemptable.
  Answer: four `[1]` with times and peaks; the ranking against W11H3 (334 s / 4.79 GB).
- **P2** (Z_0's plane at x2 g2, 65521). Input: `python -B swarm/M104/prof104.py ../out/M97/in/z0_65521_Z0_w2.ms --par
  hh,ss --rekummer ../out/M104/in/z0_65521_Z0_w2g2.ms --w zg0=2,zg1=2` (source sha256 2644417c... as in
  `swarm/M97/cluster/z0_inputs.sha256`; output sha256 366b7bb9cd7a0e6b8669432414f9b96c6767ad68c31894aac563051f3f5dac8d,
  made and linted on the workstation 11-26 14:4x; check both, exit on a difference; if the source is gone, rebuild it
  with Z0GEN's second command of `swarm/M97/cluster/README.md` into `../out/M104/in`), then
  `swarm/M84/cluster/msolve_ckpt.sbatch ../out/M104/in/z0_65521_Z0_w2g2.ms ../out/M104/P2_65521 z0g 10800 -g 1 -l 44
  -m 2000`, 32 cores, 128G, 48 h, mit_preemptable. Answer: `[1]` expected; time and peak against Z0W's 6932 s /
  122.5 GiB (same prime, same flags). A 65519 twin only if P2 is clearly faster (then it may also beat M97's running
  x2 twin at 65519; the orchestrator decides).
- **P3** (only after P1/P2, see deliverable 1): (ii-a)'s chart-AN plane at x2 with the guard weighted, one prime, as
  M61/IIA10W otherwise.

## Required reading

`PRIOR_ART.md` (all) and its "Required reading": K70, K60, K63, K18, K19 in full; fact 7ec0b7a5; `swarm/M61/result.md`
Sec. 1 items 2-3, 8, 10, Sec. 4 and `swarm/M61/REVIEW.md` verdicts 3, 4, 9, 14; `swarm/M88/prior/line_calibration.txt`,
`swarm/M88/NOTES.md` (T1-T3), `swarm/M88/cluster/README.md` (W11H3, T3); `swarm/M97/cluster/README.md`;
`rounds/R11/JOBS.md` OUT rows of M88/W11ALL, M97/Z0P and M97/Z0W; `rules/CLUSTER.md`; `qslib/README.md` "Reading the
answer" and "msolve format pitfalls".

## Overlaps (running now; do not work on their questions, do not edit their files)

M100 (the pressure count), the short referee of M101/M102, check M103 (the Cramer rule at g = 0), M97 (paused; its
65519 twins Z0_w2 and F1F2_w2 are running: do not touch them; P2 is at 65521, an A/B against its finished run).
