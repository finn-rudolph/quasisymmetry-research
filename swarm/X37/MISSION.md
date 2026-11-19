Last updated 2026-11-18 21:07 by the orchestrator (Claude Opus 5.5)

# X37: formulation benchmarks for (AX)(ii-a) and (i), with stop rules (round 8)

You are lane X37 (Codex). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K18, K19, K23, K39, K40), `PRIOR_ART.md` in this directory, and the round-8
panel: `rounds/R8/panel/DOSSIER.md` and the answers `answer_astra.md` (approaches 1, 3), `answer_opus.md` (approach 2),
`answer_fable.md` (approach 4 and fact F4).

## Question

Is there a formulation of (AX)(ii-a) (two parameters) and (i) (three) that exact tools can finish? The panel disagrees:
Opus proposes stage 11, the dilation grading (charts other than k0 = 1, a unimodular monomial change as in X35), guards
on the loci where the stage-9 covers lose points to infinity, and M25's line variables; Fable measured stage 11,
weighted degrees, msolve's F4SAT (`-S`) and re-gauging on lines and found no gain (short probes); Astra proposes two
charts for (ii-a) with linear pivots that need only g != 0 (chart r2 != 0: `T[j-3,0,3]` solves a_j, j = 3..6, pivots
g^k r2; chart r2 = 0, y2 != 0: stage 5 gives (16h + g) b1 = -g y2, then `T[j,1,0]` solves a_j with pivots g^k b1), and
obstructions computed in the finite stage-9 algebra (quotient-ring linear algebra; Singular `kbase` / `reduce`).
Your task: settle this with a fair benchmark, then push the winning formulation as far as it goes.

## What to do

1. First hour: Astra's chart eliminations for (ii-a) mod 65521: both charts at (h, g) = (1, 6), then 15 minutes each at
   h = 0 with g symbolic; record the largest polynomial and the highest F4 degree.
2. Benchmark table on two fixed hard lines with baselines: (ii-a) on g0 = 6 with h0 symbolic (M27's `ax9_post.py`:
   killed at 3.1 GB after 244 s locally) and (i) on (1, 6, s0) (M31's `core_line.py`: killed at 2.9 GB after 550 s).
   Variants: Astra's charts; stage 11; the grading / monomial change; F4SAT; guards of the degree-drop loci; M25's
   variables; appending decided targets. Measure peak memory, maximal F4 degree, time, and the answer. Same machine,
   same limits, same timeouts for every variant.
3. Stop rule: each variant at most 30 minutes locally. If no variant beats the baseline by a factor of 10 on both
   lines, stop and report. Otherwise: a cluster request (generator + targets for `qslib/cluster/gen_solve.sh`) for
   (ii-a) with (h0, g0) symbolic in the winning formulation, and, if the charts make the systems small, an attempt at
   an exact certificate over Q on one chart (KNOWLEDGE K23 methods).
4. Quotient-algebra obstructions (Astra approach 3) only if 1-3 leave time.

## Deliverable and stop

`swarm/X37/result.md` with the benchmark table (every number reproducible from a script in your directory), the
recommended formulation, decided runs with evidence levels, and what failed. Stop by the stop rule, or when the winning
formulation has been pushed to a cluster run or a certificate, or when your context is nearly used up.

## Practical

Model: GPT-6.2 Astra, effort max (Codex lane, `swarm/ORCH/codex_lane.sh`). Cores 12-15; 3 GB per run; one heavy run at
a time (four lanes share 15 GB). msolve only through `qslib.msolve` (`run_msolve` with timeouts) or `swarm/sw run`.
