Last updated 2026-11-26 19:43 by the prior-art check of M105 (Claude Opus 5.5)

# M105 prior art: guard weights by default for plane-sized and multi-parameter msolve runs

Question (the user and the orchestrator, 26 Nov): what should a short infrastructure lane do so that every
plane-sized or multi-parameter msolve request is weighted well by default? The candidates were: promote M104's tools
into qslib, a rule in `rules/CLUSTER.md`, a test of the median-unknown-weight heuristic, the segment-marker fix, and
the price on today's jobs.

## 0. In brief

- **The median heuristic fails in both directions** on the units of today's cluster jobs, so calibration cannot be
  skipped on its strength (Sec. 4, 5). On a line of M93's g0-edge gate unit (weighted unknowns, median 3), g = 1 was
  the fastest and g = 3 took 1.6x its CPU. On three of X43's PLANEBOUND units (unweighted unknowns, median 1), g = 4
  took 1.9-2.2x less CPU and 2.2-3.4x less memory than g = 1. The median matched the best weight tried on the five
  planes where it was tested, all of which had weighted unknowns except one.
- **What holds on the 19 objects where g = 4 was run:** it was never worse than 1.7x the best weight tried. g = 1 was
  out of memory or 1.9-20x slower on ten of them. A line check of g = 1 against g = 4 cost 1-7 minutes per unit
  here. It gave a clear sign on every unit whose line fits in 3 GB (four of the six units checked).
- **Launch a short target lane on Opus**, about one agent-day, with a narrower brief than the question. Its jobs:
  - promote and generalise the tools: any number of parameters, guard detection, exact modes, the F4 profile in
    qslib;
  - document what a weighted answer means;
  - run the line check on the units not yet checked;
  - draft the rule.
  The lane does not make calibration optional and does not touch the drivers.
- **The segment-marker fix needs no lane.** `prior/segment_marker.patch` is written and tested; the orchestrator can
  apply it now (Sec. 6).
- **Saving on today's jobs: small.** X43's wave and M93's twin are already weighted by hand, ET0's lines say g = 1,
  and Q2PLANE waits for Q2L. The lines here confirm X43's g = 4 wave for Bs, utT and vtT, so their held g = 1
  companions are not needed unless the g = 4 jobs fail. They predict that M93's g4 twin of the g0 edge loses in CPU
  by about 1.2x, but its largest matrix is 2.8x smaller. That plane is memory-bound, so the twin is the first plane
  test of a negative line sign (Sec. 7).

## 1. Closest earlier attempts

| lane | what it did | what came out | files |
|---|---|---|---|
| M60, M61, M97 | Kummer substitution of the unknowns (covering vector, scale) | DRL failures became `[1]` on lines and planes; soundness 7ec0b7a5; vdim x prod w | K70 |
| M104 | guard weight g and scale k: three plane A/B runs, lines on five systems; `cal104.py`, `prof104.py --rekummer` | g > 1 carried to 3 of 3 planes ((i) 1.8-2.0x CPU, Z_0 2.4x, (ii-a) 10-20x and 15x memory); ET0's lines prefer g = 1; lines give the sign, not the size or the best g; the median equalled the best g tried on the three planes | `swarm/M104/result.md`, `REVIEW.md`; K70; f254848b |
| X43 (check) | g = 1 against 4 (8) on unit families, lines g0 = 6, exact `-g 2` | decisive on two heavy corners (X2, utP: out of memory at 3 GB at g = 1, about a minute at g = 4), neutral on a3vwt, 1.5x worse on Bn, 1.2x worse on a3vwt's plane | `swarm/X43/PRIOR_ART.md` Sec. 4 |
| X42 (check) | E_T's line under seven weightings, guard weights 1-8 included | nothing closes within 2.6-4.5 GB | `swarm/X42/PRIOR_ART.md` Sec. 5 |
| M88 | W11ALL at W3 g = 1, ET0 at WP g = 1; declined the weighted twins | W11ALL 14 h / 161 GiB; ET0's planes running | `swarm/M88/result.md` Sec. 5 |
| M90, M91 | qslib promotions (provenance, fail-closed runner, master suite, driver defaults) | the standard: qslib changes left uncommitted for the referee, patch files for drivers that running jobs read, tests against independent code, fault injection | `swarm/M90/MISSION.md`, `REVIEW.md`; `swarm/M91/MISSION.md`, `REVIEW.md` |
| orchestrator, 26 Nov | weighted by hand: M93's g0-edge twin at zg^4 (30641769), X43's PLANEBOUND first wave at g = 4 (g = 1 companions held) | running | `rounds/R11/JOBS.md` 17:53-18:37 |

No lane has promoted the tools. Lanes use `prof104.py --rekummer` and `cal104.py` read-only from M104's directory (X42,
X43, the orchestrator's gen jobs), which `qslib/README.md` ("Adding to the library") counts as two or more users.

## 2. What is new

- **A test of the heuristic on the units that run today, in their own mode.** These are exact `-g 2 -l 2` bases for
  certificates (M93, X43), where M104 had calibrated in `-l 44` `[1]` mode. The test refutes the heuristic as a
  predictor (Sec. 5).
- **"g = 4 unless a line says otherwise" as the default.** It replaces K70's "g = the median unknown weight". Across
  all the data its worst case is 1.7x; g = 1's worst case is infeasibility.
- **The tool's gaps, seen on real inputs:**
  - `cal104.py` restricts only two parameters, so M93's three-parameter chart units cannot be calibrated.
  - It prints a false alarm ("!! NON-UNIT ... not sound under -l 44") under `-l 2`.
  - It picks by CPU only, while memory-bound planes need the largest-matrix column too.
  - It writes into `swarm/M104/scratch` and calls `swarm/M88/cluster/f4prof.py` by path, but qslib allows no lane
    paths.
- **The invariance table** (what a weighted run's answer means): `[1]`, ideal membership, colon ideals and
  contractions of polynomials free of the substituted variables are unchanged, because K[z'] is free over K[z],
  hence flat. Bases, leading ideals and points are those of the weighted ideal, and vdim is multiplied by prod w.
  Today's exact jobs (X43, M93) read memberships and contractions, which is sound. Nothing in qslib says this.

## 3. Expected failure mode

- **No rule predicts g, and lines miss planes.** Lines gave the sign on M104's three planes, but not the size or the
  best g. On (ii-a) the line pick g = 8 lost 3.2x to g = 4. On memory-bound planes the line's peak memory says
  nothing: on M93's g0-edge line it was 1.06 GB at every g, while the plane ran out of memory at 128 GB. So a
  promoted calibrator can only be as good as "line sign plus twins". The lane must not oversell it.
- **Lines that do not fit locally.** vtP and nr2wt (X43's check) and Z2 (here) ran out of memory at 3 GB on their
  lines at every weight tried, and a2vwt did not finish in 240 s at g = 1 or 4. The calibrator needs a cluster
  mode. ETL showed that `cal104.py` runs unchanged under `shell_job.sbatch`.
- **Scope creep into U41** (why g helps): low priority, no row statistic found (M104). Keep it out.
- **Library risk.** `qslib.msolve` is imported by about 180 scripts. New code goes into its own functions and keeps
  the public API backward compatible. The drivers stay untouched.

## 4. Cheapest decisive first test (run 18:41-19:40, cores 12-15, `swarm/sw run M105`, 4 threads, 65521)

Every run used M104's `cal104.py` (read-only) on one random generic line (seed 104: (P1, P2) = (62912 + 1281 t,
57139 + 12968 t)), in the units' own mode: exact `-g 2 -l 2`, no pair cap. The guard was substituted
zg -> zg^g, with each variant stopped at 3x the line's best wall time (unfinished then). Inputs:
- M93's gate unit "edge g0, k = 3", written by M93's `unitedge.py --write-only 1` from M88's `core3_65521.pkl`.
  Its sha256 cee6635e equals `swarm/M93/prior/runs/cluster_gate_inputs.txt` and the cluster job's input. Weights
  read off: s1v 3, nr2 2, nr3 4, ni2 3, ni3 5, u (= g0) 1, so the median is 3. Parameters t (h0), v (s0); guard row
  zg t v - 1.
- X43's PLANEBOUND inputs at g = 1 (`swarm/X43/scratch/phase1/<u>_cert_g1.ms`, copied, sha256 equal to
  `swarm/X43/cluster/hashes.txt`). Unknown weights all 1 (`prior/wmed105.py`, output `prior/wmed_x43.txt`);
  parameters h0, g0; guard row zg h0 g0 (8h0 + g0) - 1.

Logs: `prior/cal_<unit>.txt`; script `prior/lines105.sh` (the g0e command is in the first line of `cal_g0e.txt`).
CPU s / peak GB:

| unit (cluster job) | g = 1 | g = 2 | g = 3 | g = 4 | g = 8 | reading |
|---|---|---|---|---|---|---|
| M93 edge g0, k = 3 (plain 30636367 at 380G after an OOM at 128G; g4 twin 30641769 at 128G) | **408** / 1.06 | 529 / 1.06 | 647 / 1.06 | 491 / 1.06 | unf. (> 1150, 389 s) | g = 1 best; median 3 1.59x worse; g = 4 1.20x worse; largest matrix 386k x 397k at g = 1, 139k x 146k at g = 4 (2.8x fewer rows); closing degree 34 throughout; 1613 against 5017 rounds |
| X43 Bs (30641393, g4, 128G) | 119 / 1.33 | | | **62** / 0.49 | | g = 4 1.9x CPU, 2.7x memory |
| X43 utT (30641396, g4, 128G) | 84 / 1.09 | | | **38** / 0.32 | | g = 4 2.2x, 3.4x |
| X43 vtT (30641397, g4, 128G) | 67 / 0.73 | | | **32** / 0.33 | | g = 4 2.1x, 2.2x |
| X43 Z2 (30641389, g4, 128G) | unf. at 3 GB (deg 25, 211 s) | | | unf. at 3 GB (deg 30, 123 s) | | both above 3 GB on the line: cluster |
| X43 a2vwt (30641383, g4, 380G) | unf. at 240 s (deg 19, 2.09 GB) | | | unf. at 240 s (deg 19, 1.56 GB) | | undecided locally: cluster |

The workstation was suspended from 19:09 to 19:29, during Z2's g = 4 run. msolve's times come from the monotonic
clock, which stops during a suspend, so they are unaffected.

What it measured:
1. The median rule failed both ways (Sec. 5). Calibration cannot be dropped on its strength.
2. A g = 1 / g = 4 line check costs about 1 min per X43 unit that fits, and up to 8 min for a unit that does not
   (both variants stopped at the limit). M93's edge took 20 min for five weights; g = 1 and g = 4 alone would take
   about 7 min with the restriction. The check confirms X43's g = 4 wave on Bs, utT and vtT.
3. On M93's edge the line's CPU sign is negative, but the guard weight shrinks the largest matrix 2.8x. The line
   cannot say which matters on a memory-bound plane. The running twin answers it.
4. The segment-marker fix works on a synthetic two-segment log (Sec. 6, `prior/marker_test.txt`).

## 5. The median heuristic on every system measured

"Median" = the median (low) of the unknowns' weights at the chosen scale, cal104's `wmedian`. Factors are CPU against
the best weight tried on the same object.

| object (mode) | median | best g tried | median's factor | g = 4's factor | source |
|---|---|---|---|---|---|
| (i) plane h0 = 3, x2 (`-l 44`) | 4 | 4 (of 1, 2, 4) | 1.0 | 1.0 | M104 P1 |
| Z_0 plane, x2 | 2 | 2 (only one) | 1.0 | not run | M104 P2 |
| (ii-a) chart-AN plane, x2 | 4 | 4 (of 1, 4, 8) | 1.0 | 1.0 | M104 P3 |
| X43 n1 plane, k2 | 4 | 4 (of 4, 8) | 1.0 | 1.0 | X43 4.1 |
| X43 a3vwt plane (exact `-g 2`) | 1 | 1 (of 1, 4) | 1.0 | 1.2 | X43 4.3 |
| Z_0 generic line, x2 | 2 | 2 | 1.0 | 1.38 | M104 |
| (i) line and the plane's two lines, x2 | 4 | 8 | 1.44-1.6 | 1.44-1.6 | M104 |
| W11ALL core line, W3 | 3 | 4 (of 1, 2, 4, 8) | not run | 1.0 | M104 |
| (ii-a) lines l1, l2, x2 | 4 | 8 | 1.24 | 1.24 | M104 |
| ET0 line s = 2 (WL) and generic line (WP) | 3-4 | 1 | about 1.3-1.7 | 1.45-1.67 | M104, ETL |
| X43 lines a3vwt, Bn, rtP | 1 | ~tie, 1, 4 | 1.0, 1.0, 1.2 | 1.0, 1.5, 1.0 | X43 4.2 |
| X43 lines X2, utP | 1 | 4 | infeasible (g = 1 out of memory at 3 GB) | 1.0 | X43 4.2 |
| X43 lines Bs, utT, vtT | 1 | 4 | 1.9-2.2 | 1.0 | this check |
| M93 edge g0 line | 3 | 1 | 1.59 | 1.20 | this check |
| E_T line (X42), X43 vtP, nr2wt, Z2, a2vwt lines | | none finished locally | | | X42, X43, this check |

Reading (heuristic):
- The median matched on the planes with weighted unknowns (four of four, coarse grids) and on three DRL objects
  (a3vwt's line and plane, Bn). It was off by 1.2-1.7x on six line objects, and by 1.9x up to infeasibility on five
  DRL line objects.
- g = 4 was within 1.7x of the best on every object where it ran (19), and never infeasible where g = 1 was feasible.
- g = 1 was out of memory or 1.9-20x slower on ten objects: (i)'s and (ii-a)'s planes, Z_0's line, (i)'s line,
  W11ALL's core line, X2, utP, Bs, utT and vtT. It was best on ET0, Bn, a3vwt's plane and M93's edge, by 1.2-1.7x
  against g = 4.
- The cost asymmetry favours g = 4 as the default, with a line check that can overrule it. The median rule of K70
  and the user's "calibration optional" do not survive.

## 6. The segment marker (`swarm/M84/cluster/msolve_ckpt.sbatch`, `swarm/M88/cluster/f4prof.py`)

**Cause.** msolve's `-v 2` log is block-buffered (K60), so a preempted or killed segment leaves the log cut inside
a line. The driver's `echo "== segment N: ..." >> log` then glues the marker to that cut line. `f4prof.py` reads
markers only at a line start, so it merged P3's two segments (M104 REVIEW verdict 3).

**Fix** (`prior/segment_marker.patch`, `git apply --check` clean):
- The driver gets a `mark()` function that adds a newline first when the log does not end with one
  (`[ -n "$(tail -c1 log)" ]`). It replaces the two `echo` lines.
- `f4prof.py` also accepts a marker inside a line. This repairs the logs written by the old driver, P3's `an_g4.log`
  included.
- Test: `prior/marker_test.sh` builds a cut segment 0 plus a fresh segment 1 from a real local log. The old
  `f4prof.py` on the old driver's log finds 1 of 2 markers; the patched one finds 2 of 2. On the new driver's log
  both find 2 of 2. Output in `prior/marker_test.txt`.

**Deployment** (no lane needed):
- Slurm stores each job's batch script at submission and reuses it on requeue. Running and queued checkpoint jobs
  keep the old driver whatever the checkout holds: Q2PLANE, M93's gate units, P-type runs.
- The only files the driver reads from the checkout at run time are `qslib.msolve which` and
  `swarm/M84/cluster/ckpt_one.sh`, which the patch does not touch.
- `f4prof.py` runs on the login node and the workstation, and inside running Q2L: `cal104.py` starts it once per
  variant. A pull during Q2L is harmless, because each start reads the file anew and the patch changes only how
  markers are read.
- So: apply the patch, commit, push, `git pull` on the cluster checkout. Pinned worktrees keep the old version,
  which is harmless. New submissions get the fix. Old logs are fixed by the read side.
- Left as it is: `f4prof.py` sums every segment's rounds, so a fresh-start segment double-counts. Per-segment
  totals belong in the promoted profile parser, not in this patch.

## 7. Price on today's jobs

| jobs | memory now | weighting | what the line check says | saving |
|---|---|---|---|---|
| X43 PLANEBOUND, 12 jobs (5 x 380G, 7 x 128G), g = 4 except Bn | about 2.8 TB requested | g = 4, by hand | Bs, utT, vtT: g = 4 2-2.2x CPU, 2-3x memory; X43's own lines: utP, rtP g = 4, Bn g = 1; Z2, a2vwt, vtP, nr2wt not finished on lines | the held g = 1 companions of Bs, utT and vtT are not needed (3 x 128G, up to 48 h each). For Z2 (128G) and Z2P, vtP, nr2wt, nr3wt, a2vwt (380G each) a cluster line check (16 cores, 64G, about an hour) would decide whether their companions are ever worth it |
| M93 gate, edge g0 | 380G plain + 128G g4 twin | twin by hand | g = 1 best on CPU (g = 4 1.2x slower); g = 4's largest matrix 2.8x fewer rows | none expected in CPU. Keep the twin until the plain run answers: it is the first plane where the line's sign is negative, a direct test of the rule |
| Q2PLANE (65519 at 740G, the 65521 run on pool) | about 1.1 TB | DRL, guard tg at 1 | Q2L (30628081) is the line check, with M104's tool | open: if a weighted variant closes Q2's generic line, a weighted Q2PLANE could replace both runs (M104 `result.md` Sec. 1.5) |
| M88 ET0, three runs | 3 x 380G | WP, g = 1 | both lines g = 1 (g = 2, 4 1.1-1.7x slower) | none from weighting; I94's z^2 twin would cost another 380G and tests the exception only |

The direct saving today is the X43 companions not submitted, which the orchestrator already holds. The lane pays for
itself on later requests (I93's wall runs, the pressure planes, Q2PLANE's successor), through a weighted form chosen
in minutes instead of a twin at 128-380G per run.

## 8. What does not fit the default

- **Solve mode and anything that reads points, bases, leading ideals or vdim of the original ideal**: never weight
  without substituting back (K70: the point count is multiplied by prod w and FGLM grows).
- **ET0-type and M93-edge-type objects**: the line says g = 1. Whether the plane agrees is open: no negative-sign
  plane has been run, and M93's twin is the first.
- **Multi-guard inputs** (Z_0: zg0 parameter-only, zg1 with unknowns): one weight for all guards is the only form
  tested. Separate weights per guard are untested, and the grid doubles with each guard.
- **Three-parameter runs**: `cal104.py` cannot restrict them. Line to volume is a factor near 10^4 (R11 U42), so
  calibrating on planes (two-parameter restrictions) may be needed.
- **`-e` elimination runs**: the guard is usually eliminated, so the elimination ideal in unweighted variables is
  unchanged. Untested.
- **A Rabinowitsch variable that occurs in more than one row**: it is not a guard in the detector's sense, and the
  substitution is still sound for `[1]`.

## 9. Required reading (for the lane)

- K70, K60, K81, K82, K90 (`knowledge/methods.md`) in full; facts 7ec0b7a5 and f254848b (`swarm/sw facts show`).
- `swarm/M104/result.md` Sec. 1.3, 2, 3, 5; `swarm/M104/REVIEW.md` verdicts 3, 6, 8 and Open ends; `cal104.py`,
  `prof104.py`, `tooltest.sh`, `review/kcheck.py`, `review/lamcheck.py`.
- `swarm/M90/MISSION.md` and `REVIEW.md` (standards, patch files); `swarm/M91/MISSION.md` and `REVIEW.md` items 3-4
  (backward compatibility of drivers on the cluster).
- `qslib/README.md` (Policy, "Adding to the library", Tests); `qslib/msolve.py` (`parse_input`, `format_input`,
  `write_input`, `run_msolve`, `Run`); `swarm/M88/cluster/f4prof.py`.
- `swarm/X43/PRIOR_ART.md` Sec. 4; `swarm/X43/cluster/README.md`; `swarm/M93/PRIOR_ART.md` Sec. 7.
- R11 IDEAS I93, I94, U41; `rounds/R11/JOBS.md` rows of M104, M93/GATE, X43/PLANEBOUND, M77/Q2PLANE.
- This file's Sec. 4-8 and `prior/`.

## 10. Recommendation

**Launch M105**, kind target (library and measurement, like M90 and M91), Opus at xhigh, cores 12-15, about one
agent-day, with the brief in `MISSION.md`.

What the brief changed against the question:
1. **Median heuristic (item 3):** tested here and refuted as a reason to skip calibration (Sec. 5). The brief
   replaces "calibration optional" with "g = 4 by default, a two-weight line check before any run requested above
   128G, twins only where the check is negative or the line does not fit".
2. **Promotion (item 1):** generalised: any number of parameters, guard detection by row shape, exact and `-g 1/-g 2`
   modes without false alarms, a largest-matrix column next to CPU, the F4 profile parser in qslib with per-segment
   totals, a cluster mode. The pick rule stays "least CPU", but the default output is the two-weight check (g = 1,
   g = 4), and the full grid runs only on request.
3. **Rule (item 2):** drafted by the lane in `result.md` for the orchestrator. It does not say "every plane runs at
   the line's pick". It says: name the weights in every request; weighted form by default; the line check and when
   to twin.
4. **Segment marker (item 4):** done here as a tested patch; the orchestrator applies it now, without the lane.
5. **Price (item 5):** done here for today (Sec. 7). The lane adds the units not yet checked (the 380G X43 units on
   the cluster, M93's other gate units, Q2PLANE after Q2L) and records the M93 twin's outcome when it arrives.

Usage: about 35 min of runs on cores 12-15 (M93's edge line 20 min, six X43 unit lines 15 min, two light scripts),
between 18:41 and 19:40 with the workstation's 20-min suspend; no cluster jobs.
