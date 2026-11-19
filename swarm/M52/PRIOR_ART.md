Last updated 2026-11-19 08:32 by the prior-art checker of M52 (Claude Opus 5.5)

# M52 prior-art check: (AX)(ii-a), first target, all (h0, g0), symbolic core

How I measured: cores 16-17, one thread, mod 65521, msolve 0.11 `-g 1 -m 300 -l 2` via `qslib.msolve` (linted), each
run under 10 min and a 2 GB address cap (one early run reached 2.7 GB: my watchdog missed msolve's process group).
Raw conditions: M31's `qexp` with s0 = 0; elimination in the order of M43's `core10_sym.py`. Scripts and logs are in the
checker's scratchpad (`prior_M52/`: `core_iia*.py`, `line_chart.py`, `split_test.py`). Every result here is a probe:
one prime, one engine.

## Closest earlier attempts
- **M27 AXP2 (round 7) is the unsplit core.** M27's `ax9_post.py --L 10` (M27's own adapted engine) gave 25 conditions,
  402-23198 terms, degree <= 30, in a2..a6, s1, nr2, nr3, with guards g0, h0, 8h0 + g0 (M27 `result.md` l. 69).
  - Cluster, target nr2: out of memory at 100 GB after 4 h 19 min; timeout at 65521 after 24 h on 380 GB (job
    29430034); at 32009 every target hit its 7 h 47 min limit.
  - Line g0 = 6 locally: over 3 GB within 244 s, whatever the target order (NOTES 15:45).
  - Guard loci: AXP2b (8h0 + g0 = 0) `[1]` at both primes (7 h 42 min, 172 GB). AXP2h (h0 = 0): no answer in 7.8 h.
- **X37's first chart** (r2 != 0) eliminates with pivots that are monomials in g0, h0, nr2; `ratio` scales the
  non-symmetric jets by nr2.
  - Line g0 = 6 at stages 10 and 11: no answer.
  - Diagonal 8h0 + g0 = 0: `[1]` in 125 s at stage 11; no answer in 180 s at stage 10.
  - AX11R runs this chart on the plane at stage 11. Job 29607521 has been preempted twice and has not answered.
- **Other results on (ii-a).**
  - M41: census at stage 10; CEN3 settles h0 = 0 over the closure (two primes, two engines); CEN4 found the stage-9
    finite set on h0 = 0.
  - M31: 79 exact rational slices at stage 10 (`result.md` l. 29).
  - M40's E_q lies in nr2 = 0, so it concerns only the second target.
- **M43, M48, M51** succeeded on cores with 5 unknowns ((i)) or 3 ((AX0)(i)). In M48, chart B was cheap and chart AN
  cost the time.

## Measurements (this check)
| System | Result |
|---|---|
| Core over Q, stages 9 / 10 | 5.5 s / 37.5 s, 0.49 GB. Stage 10: 27 polynomials, 396-14103 terms, degree 13-30, nr2-degree 6-12, in a2v..a6v, s1v, nr2, nr3: AXP2's unknowns. 15 pivots: 9 are constant x h0^a g0^b, 6 carry an extra (8h0 + g0)^k. Guards: exactly g0, h0, 8h0 + g0 once non-monomial pivot factors are restricted to 8h0 + g0. Unrestricted orders add 24h0 + g0 or 16h0 + g0: such guard lines come from the pivot order (likely also M41's 5h0 - g0 at 53, from its smallest-first order mod p) |
| Core at stage 11, mod p | 245 s, 1.88 GB: 56 polynomials, up to 33.8k terms, degree up to 36, in 9 unknowns. Over Q it needs more than 2 GB |
| Points | (1, 6) at stage 10: `[1]` in 0.4 s. (5, 17) at stage 9: vdim 338 (M31's degree) |
| Line g0 = 6, unsplit core + nr2 inverse | SIGSEGV at 311 s, 1.72 GB, F4 degree 15 (as M27) |
| nr2-chart (K59): a6v occurs in one row only, linearly, so that row is dropped; a4v and a5v are eliminated with pivots c nr2^k x monomial x (8h0+g0)^k. Leaves 5 unknowns: a2v, a3v, s1v, nr2, nr3 | Point (1, 6): `[1]`. Stage 9: vdim 338. Line g0 = 6: no answer in 540 s (degree 16). Line h0 = 1: no answer in 540 s (degree 11, 8600 pairs pending) |
| Split on the smallest row (M48). The row is linear in a3v, with coefficient h0 g0 (8h0 + g0)^2 L; L is linear in s1v with coefficient -h0 g0 | **Chart B** (L = 0, s1v eliminated, 4 unknowns): g0 = 6 `[1]` in 131 s / 0.94 GB; h0 = 1 `[1]` in 22 s / 0.2 GB; plane: no answer in 520 s (degree 15, 23k pairs, 1.4 GB). **Chart A** (L != 0, a3v eliminated, L inverted, degree <= 34): g0 = 6 no answer in 360 s (degree 15, 1.7 GB); h0 = 1 no answer in 360 s (degree 17, 1.0 GB) |

## The brief's questions
- **Stage 10 or 11?** Stage 10 suffices wherever anyone has tested:
  - census, CEN3, AXP2b, the 79 exact slices, and chart B on two lines above;
  - stage 9 fails generically (338 jets with nr2 != 0).
  AX11R's stage 11 is a choice of cost (K7), not a necessity. It also proves (ii-a) only at stage <= 11 (X37 REVIEW,
  error 3). Use stage 11 only at points that a stage-10 non-unit exhibits.
- **Do monomial pivots carry over?** For the parameters, yes. But s0 = 0 kills the a_n pivots g0 s0 of (i). The core
  therefore keeps 8 unknowns. Promoting nr2 and splitting on L brings it down to 4.
- **Is this a second route next to AX11R?** It is a second formulation: stage 10, an nr2 inverse, a different
  elimination. It is not a second engine, because it uses the same exporter and the same solver (K57). For the engine
  check, one decided line through `qslib.engines.axis` or through M27's `ax9_post.py` (an independent exporter).
- **Controls.**
  - E_q has nr2 = 0: the nr2 target cannot see it.
  - The stage-9 core has jets at every point, so it shows only that NOT can occur.
  - CEN4's set lies on h0 = 0, which is a guard of the core.
  - Use instead a finite set planted on a decided line: chart B on g0 = 6 with the stage-9 core plus one stage-10
    row. Its roots in h0 must match the pointwise `census.py` answers at a prime near 100.

## What is new
Compared with AXP2: the nr2 promotion, the dropped a6v row and the split on L. They take the core from 8 unknowns to 4;
chart B decides lines in seconds. Compared with AX11R: stage 10 and a different elimination. Every guard locus is
already decided at two primes (h0 = 0 by CEN3, 8h0 + g0 = 0 by AXP2b). So `[1]` for charts A and B at two primes
gives the first target at stage 10 for all (h0, g0 != 0) mod p. With X37's chart B this is (ii-a) at stage 10.

## Expected failure mode
Chart A does not decide. On lines it is the bottleneck, as AN was in M48 and M51. The unsplit plane is AXP2, which gave
no answer in 24 h on 380 GB. Chart B on the plane probably needs the cluster too (in M48 it took 46 min and 15 GB on
32 cores).

## Cheapest decisive first test (1 h)
- Chart A on g0 = 6 and on h0 = 1: 3 GB, 4 threads, 25 min each, `-m 300` (K60).
- Chart B on the plane: 3 GB, 4 threads, 10 min, for its F4 profile.
- No chart-A line `[1]`: no plane job in this form. Either split chart A again on its smallest row, or stop.

## Recommendation
Launch with the changes below.

## Corrections to the brief
1. Step 1: the unsplit core is AXP2; do not submit it. Use instead:
   - the core of the restricted order (guards g0, h0, 8h0 + g0);
   - nr2 promoted (a6v row dropped; a4v, a5v eliminated);
   - the split on L;
   - one joint inverse nr2 h0 g0 (8h0 + g0) [L] t - 1.
2. Stage 10 throughout. Stage 11 only at points that a stage-10 non-unit exhibits; its core fits in 2 GB mod p.
3. Step 2: lines with the unsplit core or the nr2-chart do not fit in 2 GB and 10 min. Go straight to the split; the
   cluster request is chart A on the plane (and chart B if it is not decided locally).
4. Step 3: E_q is not a control for nr2, and CEN4 controls only an h0 = 0 sub-core. Use the planted set above.
5. Step 5: the guard loci are g0, h0 and 8h0 + g0, and all are decided. Other lines h0 + c g0 come from the pivot
   order; restrict non-monomial pivot factors to 8h0 + g0.
6. For the orchestrator: STATUS's "21 slices" leaves out M31's 79 exact slices.
