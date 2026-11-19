Last updated 2026-11-19 02:50 by the orchestrator (Claude Opus 5.5)

# M48: the degenerate-axis statement (AX0)(i) with (h, s) symbolic, by the round-8 methods (round 8)

You are lane M48 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md` (rows Theorem A0, (AX0)), `KNOWLEDGE.md` (K7, K18, K19, K23, K39, K40, K42, K43, K45, K51),
`PRIOR_ART.md` in this directory, lane M34 (`swarm/M34/result.md`, `theorem.md`; scripts `ax0_*.py`, `cert_*`), and the
round-8 lanes whose methods you reuse: M43's symbolic core (`swarm/M43/cluster/core10_sym.py`, output
`rounds/R8/cluster_out/M43_CORE10/`: all pivots constants times monomials in the parameters, 3 min on one core), X37's
charts, M41's census over F_p with a positive control.

## Question

Theorem A0 (proved in outline, M34): where W has a simple zero on the stellarator-symmetry line at the crossing, the
conclusion of Theorem B follows from the pointwise statement (AX0). Its part (ii) is known with h symbolic at stage 10
at two primes (stage 9 is not enough: 1554 exceptional h at 32003). Its part (i) (a simple zero with strain s != 0) is
known only on slices: `[1]` at 24 pairs (h, s) at two primes, exact over Q at (h, s, g_1) = (1, 1, 3) (stage 9); with
(h, s) symbolic msolve timed out at stages 9 and 10 (11 h). Task: decide (AX0)(i) mod two primes for all (h, s) off
explicit guards, or find its exceptional set; if feasible, generic validity over Q as M42/M43 did for (AX)(i).

## What to do

1. Measure first (K19): the cost of one slice and one line (h or s symbolic) in M34's exporter and in `qslib.engines`
   (if one of them exports (AX0)); whether the linear unknowns eliminate with pivots that are monomials in (h, s, g_1)
   (K42; port M43's `core10_sym.py`), and the size of the resulting core.
2. With a small core: msolve on the core with (h, s) symbolic (locally if it fits in 3 GB, else one cluster request);
   the eliminant to the parameters if not `[1]`; then stage + 1 once at any exceptional values (K7), then reality (K8).
3. If the core is not small: lines in h and in s through several points, a census over F_p for small primes with a
   positive control (M41) to locate any exceptional set, and charts on the non-zero coordinates (X37).
4. Each guard locus (h = 0, g_1 = 0, ...) is a separate statement; cross-check a decisive claim with a second engine
   (M34's two exporters) on at least one slice (K40); lint every msolve input (K39).

## Deliverable and stop

`swarm/M48/result.md` (and `theorem.md` for proofs): (AX0)(i) mod p for all (h, s) off explicit guards, or its
exceptional set, with evidence levels. Stop when decided mod p (or an exceptional set is located and checked one stage
up), when the measurements show neither the core nor lines can finish within the cluster's 24 h at 380 GB, or when your
context is nearly used up.

## Practical

Model: Fable, effort max. Cores 12-15; 3 GB per run; one heavy run at a time (four lanes share 15 GB). msolve only
through `qslib.msolve` or `swarm/sw run`. Cluster requests: `rules/LANE.md` (`swarm/sw ask`); few, long tasks.
