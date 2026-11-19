Last updated 2026-11-19 03:46 by the orchestrator (Claude Opus 5.5)

# M48: the degenerate-axis statement (AX0)(i) for all parameters at stage 10, time-boxed (round 8)

You are lane M48 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md` (rows Theorem A0, (AX0)), `KNOWLEDGE.md` (K7, K18, K19, K23, K39, K40, K42, K43, K45, K51),
`PRIOR_ART.md` in this directory (it corrected this brief; its measurements and scripts are your starting point), lane
M34 (`swarm/M34/result.md`, `theorem.md`; `ax0_par.py` (model J), `ax0_adapted.py`, `cert_*`), M43's top-down symbolic
elimination (`swarm/M43/cluster/core10_sym.py`; output `rounds/R8/cluster_out/M43_CORE10/core10.log`), X37's charts.

## Question

Theorem A0 (proved in outline, M34): where W has a simple zero on the stellarator-symmetry line at the crossing, the
conclusion of Theorem B follows from the pointwise statement (AX0). Part (ii) is known with h symbolic at stage 10, two
primes. Part (i) (strain s != 0) is known only on slices (`[1]` at 24 pairs (h, s), two primes; exact over Q at
(h, s, g_1) = (1, 1, 3), stage 9). It is genuinely open: (AX) is a different stratum, M40's mechanism gives only
q = -4hs at g = 0, Lemma F0 and Lemma 2 assume s(x0) = 0.

The parameters are three, (h, s, g_1): in M34's exporter g_1 is a guarded jet coordinate; promote it to a parameter by
swapping it for k3v0 (constant pivot -12; on lines with s fixed, k3v2 with pivot -8h). Then (prior-art check) at stage 9
every pivot is a constant times a monomial in (h, s, g_1) and the core is 5 equations in 3 unknowns (5 min, 110 MB).
But stage 9 is NOT enough for (i): stage-9 jets with s != 0 exist at (h, s) = (91, 1) mod 101 (msolve and Singular) and
(1, 2) mod 103, apparently on a curve; stage 10 at (91, 1) is `[1]`. So work at stage 10 from the start.

Task: decide (AX0)(i) at stage 10 mod two primes for all (h, s, g_1) off explicit guards (s != 0, g_1 != 0 are
hypotheses; h = 0 is the one guard locus, a separate statement), or find its exceptional set. Not in scope: exactness
over Q beyond one slice or line (M42/M43's generic-validity route is still open, M46).

## What to do

1. Gate A (3 h): build the stage-10 core with g_1 a parameter, porting M43's top-down elimination loop to model J
   (`ax0_par.py`; do not use M31's `qexp`, which divides by g0); record the pivots. Decide lines on the core (s = 1,
   s = 2, h = 1), first in the X37-type charts on the smallest equation (Q != 0, Q = 0), then natively: `[1]` within
   30 min and 3 GB makes the full job plausible; a non-unit gives the exceptional h on that line, then stage 11 there.
   Positive control: the same pipeline at stage 9 on s = 1 mod 101 must find h = 91. If the core is not built and two
   lines are not decided (locally or by one cluster request) within 3 h, stop the symbolic route.
2. At most one symbolic cluster job: the stage-10 core in (h, s, g_1) at both primes, 24 h; not resubmitted if it times
   out (request through `swarm/sw ask`, with a generator script in your directory).
3. Fallback: a stage-10 census over F_p^2 (or F_p^3) on the core (about 0.3 s per point; a new driver of ~15 lines, M41's
   tool needs g0 != 0) with the stage-9 curve as positive control; report as CLAIM in M41's reading.
4. Second engine (K40): `ax0_adapted.py` on M35's `pcross` (5 min per symbolic build, non-monomial guards) on one slice
   or line, and a Singular leg for the solver. No symbolic stage-9 runs for (i). Lint every msolve input (K39).

## Deliverable and stop

`swarm/M48/result.md` (and `theorem.md` for proofs): (AX0)(i) at stage 10 mod p for all parameters off explicit
guards, or its exceptional set (with stage 11 there), with evidence levels. Stop at a failed gate, when the one
symbolic job and the census have reported, or when your context is nearly used up.

## Practical

Model: Fable, effort max. Cores 12-15; 3 GB per run; one heavy run at a time (four lanes share 15 GB). msolve only
through `qslib.msolve` or `swarm/sw run`. Cluster requests: `rules/LANE.md` (`swarm/sw ask`); few, long tasks.
