Last updated 2026-11-19 08:34 by the orchestrator (Claude Opus 5.5)

# M52: (AX)(ii-a), first target, for ALL (h0, g0) mod p, by a split symbolic core (round 8)

You are lane M52 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PRIOR_ART.md` in this directory (it
corrected this brief; its probes and scripts in
/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M52/ are your starting point:
copy what you need into your directory), `rounds/R8/STATUS.md` (row (AX)(ii-a)), `KNOWLEDGE.md` (K7, K18, K19, K39,
K42, K43, K54, K55, K57-K60), X37 (`swarm/X37/`: charts, AX11R), M27 (AXP2: the unsplit core, no answer at 24 h /
380 GB), M41 (CEN3, census), M31 (`result.md`: 79 exact slices at stage 10), M48's split method (`swarm/M48/`).

## Question

First target of (AX)(ii-a) (s0 = 0; no stage-10 jet with nr2 != 0), for all (h0, g0) with g0 != 0, mod two primes.
Known: 79 exact rational slices at stage 10 (M31), 21 slices, the line 8h0 + g0 = 0 (AXP2b), h0 = 0 over the closure
(M41 CEN3, two primes, two engines), census at 25 primes (CLAIM); AX11R (stage 11, chart r2 != 0, cluster) pending. The
unsplit top-down core over Q (27 polynomials in a2..a6, s1, nr2, nr3) is M27's AXP2, which got no answer: do not submit
it.

Formulation (PRIOR_ART): the core of the restricted pivot order (non-monomial pivot factors restricted to 8h0 + g0, so
the guards are exactly g0, h0, 8h0 + g0, all decided or hypotheses); nr2 promoted (drop the a6v row, the only one with
a6v; eliminate a4v, a5v); split on the factor L of the smallest row's a3v coefficient (M48 style); one joint inverse
nr2 h0 g0 (8h0 + g0) [L] t - 1. Chart B (L = 0) decided the lines g0 = 6 (131 s) and h0 = 1 (22 s) locally; chart A
(L != 0) is the bottleneck (no answer in 360 s on either line).

## What to do

1. First test: chart A on both lines g0 = 6 and h0 = 1, 25 min each locally. Then chart B on the plane locally if it
   fits.
2. One cluster request: chart A on the plane (and chart B if not decided locally), 65521 then 65519 for `[1]` targets
   (32 cores, up to 380 GB, 24 h; no resubmission on timeout).
3. Control: a finite set planted on a decided line, seen by the same pipeline (E_q and CEN4's set are not controls for
   this target).
4. Engine check (K40, K57): this lane shares AX11R's exporter and solver, so it is a second formulation, not a second
   engine; run one decided line through `qslib.engines.axis` or M27's `ax9_post.py`.
5. Stage 10 throughout; stage 11 only at points a stage-10 non-unit exhibits (its core fits in 2 GB mod p).

## Deliverable and stop

`swarm/M52/result.md`: the first target of (ii-a) at stage 10 mod p for all (h0, g0 != 0) off the decided guards, or its
exceptional set, with evidence levels. With [1] for both charts at two primes, and the guard loci h0 = 0, 8h0 + g0 = 0
already decided at two primes, the statement holds for all (h0, g0 != 0). Stop when decided mod two primes, when the
one cluster request has answered, or when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 12-15; 3 GB per run; one heavy run at a time. msolve
only through `qslib.msolve` or `swarm/sw run` (logs block-buffered: judge progress by CPU time, K60); watch msolve's
process group, not only the parent. Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
