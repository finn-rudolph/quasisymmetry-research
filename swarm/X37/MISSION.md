Last updated 2026-11-18 21:26 by the orchestrator (Claude Opus 5.5)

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

## What to do (revised after `PRIOR_ART.md`)

1. First hour: Astra's chart r2 != 0 for (ii-a) (AXP2's target nr2 with a3..a6 solved out by the pivots `T[j-3,0,3]`;
   the pivots are present exactly as stated in both exports; this chart needs only g != 0) on the line 8h0 + g0 = 0,
   whose cost and answer are known (AXP2b: `[1]`, 7 h 42 min, 172 GB on the cluster), then on the line g0 = 6. The
   chart r2 = 0 is AXP2b's step of appending nr2 as an equation; Astra's charts do not exist for (i). Do not start at
   h0 = 0 (the hardest line known: it cannot discriminate).
2. Benchmark table for (ii-a) with real baselines: the line 8h0 + g0 = 0 (reference, cluster numbers above) and g0 = 6
   (M27's `ax9_post.py`: killed at 2.0 GB after 507 s without answer, reproduced; M25's variables on g0 = 5: over 3 GB
   after 177 s). A factor cannot be measured against a killed run: compare by answer reached, F4 degree reached at a
   fixed time and memory, and time to answer where there is one. Variants: Astra's chart r2 != 0; stage 11; guards of
   the degree-drop loci; appending decided targets; msolve `-S` (F4SAT) ONLY at a large prime (it refuses 65521 and
   32003 as "too low characteristic"; it works at 1073741827 and 2147483629, also through `qslib.msolve.run_msolve`).
   The dilation grading is only a rescaling on lines with g0 fixed: test it, if at all, on lines through other
   directions. Same machine, limits and timeouts for every variant.
3. Part (i): the line (1, 6, s0) is already decided at stage 10 by M25's `par_pt.py` in minutes (generator 68 s, msolve
   132 s, 651 MB, F4 degree 12); the open problem is the two-parameter plane, where `par_pt.py`'s generator itself
   exceeds 3 GB. Benchmark (i) on one plane (e.g. g0 fixed, (h0, s0) symbolic) only if 1-2 leave time.
4. Stop rule: each variant at most 30 minutes locally. If no variant reaches an answer on g0 = 6 (or clearly beats the
   baseline in F4 degree and memory at equal time), stop and report. Otherwise: a cluster request (generator +
   targets for `qslib/cluster/gen_solve.sh`) for (ii-a) with (h0, g0) symbolic in the winning formulation, and, if the
   chart makes the systems small, an attempt at an exact certificate over Q on that chart (KNOWLEDGE K23 methods).
5. Coordinate with lane M41 (it maps the exceptional set E_10): if E_10 meets a benchmark line, no `[1]` exists there
   for any variant; read M41's bulletin lines before choosing lines. Quotient-algebra obstructions (Astra approach 3)
   only if time is left.

## Deliverable and stop

`swarm/X37/result.md` with the benchmark table (every number reproducible from a script in your directory), the
recommended formulation, decided runs with evidence levels, and what failed. Stop by the stop rule, or when the winning
formulation has been pushed to a cluster run or a certificate, or when your context is nearly used up.

## Practical

Model: GPT-6.2 Astra, effort max (Codex lane, `swarm/ORCH/codex_lane.sh`). Cores 12-15; 3 GB per run; one heavy run at
a time (four lanes share 15 GB). msolve only through `qslib.msolve` (`run_msolve` with timeouts) or `swarm/sw run`.
