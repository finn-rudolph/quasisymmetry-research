Last updated 2026-11-19 02:46 by the prior-art checker of M47 (Claude Opus 5.5)

# M47 prior-art check: (AX_p) for all parameters with the round-8 methods

Checks run (cores 16-19, <= 2.4 GB, mod 65521 only, scratch scripts not kept; machine load ~7, times ~2-3x the
cluster's): `qslib.engines.axis` / `pcross.crossing` profiled at stages 8-10 with 0, 1, 2, 4, 5 symbolic parameters;
vacuum vs pressure at p0 = l0 = 0 with zero tails; X37's chart B on the pressure engine at stage 10 on (1, 6, 1/2, -1/3)
and on the h^ = 0 slice (-1/2, 4, 1/2, 1/2); the (ii-b) p0-line at stage 10 with and without appended targets.

## Closest earlier attempts

- **M35** (`result.md` Sec. 4, `REVIEW.md` + addendum, R8 `JOBS.md`): all that is known on (AX_p). Stage 11 (cluster):
  (i) `[1]` at 5 points, (ii-a) nr2, ni2 `[1]` on 3 slices (both primes; 0.5-2.5 h per job at 128 GB); on h^ = 0
  target nr2 gave no answer in 5.6 h at both primes (generator 20-27 min). (ii-b): stage 9 on 11 slices but fails at
  16 p0 on a line; stage 10 `[1]` on the p0-, l0-, h0-, g0-lines through (1, 6, 1/2, -1/3) (65521) and at the
  p0-line's guard points; (p0, l0) plane generated (21 min, < 3 GB), nr3 / ni3 > 3 GB locally. S2 / S3 prepared,
  never submitted; AXPi6 (s0 on 16 h^ + g0 + 8 s0 = 0) never run.
- **Before M35**: X32 / X36 ((P_p), (B_p); exact low-stage and isodynamic counterexamples, K10), M24 Lemma 1G, M26
  Theorem P: superseded by Theorem A_p. No parametric (AX_p) work anywhere.
- **Vacuum, two parameters fewer**: (i) with (h0, g0, s0) symbolic undecided after 24-48 h at 380 GB (M25 AX, M27
  AXP1); (ii-a) AXP2 undecided at 24 h; h0 = 0 undecided (AXP2h; M41 CEN3 running); X37's AX11R (chart r2 != 0, stage
  11) running; M41 census and M42/M43 generic validity ((b9) open).

## What is new, and what is not

- New: any symbolic parameter in (i), (ii-a) with pressure; (ii-b) beyond lines; charts on the pressure engine.
- **(AX_p) contains (AX).** At p0 = l0 = 0 with all profile tails 0 the engine's conditions are the vacuum conditions
  (checked: stage 8, mode i, 10 of 10 identical). So (AX_p) at (h0, g0, s0, 0, 0), stage L, implies (AX) at (h0, g0, s0),
  stage L, and "(AX_p) for all parameters" includes vacuum (AX)(i), (ii-a) for all parameters, which round 8 has not
  decided. No guard found (g0, h^, 16 h^ + g0, 32 h^ + g0, s0) excludes p0 = l0 = 0.

## Measurements

- **The generator is the first wall** (all time in `crossing`, elimination <= 4 s). Numeric slice, stage 8 / 9 / 10:
  5 / 47 / 137 s ((ii-b); (ii-a) 305-336 s); stage 11: 20-40 min (M35). Symbolic: p0-line stage 9 226 s (x5), stage
  10 499 s / 467 MB; s0-line of (i) stage 9 497 s; (h0, g0) plane stage 9 547 s (x12); all four (ii-b) stage 8 131 s
  (x28); all five (i) stage 8: nothing in 590 s at 1.3 GB (> x100). Stage 11 with four or five symbols: out of reach.
- **Pivots** (K42): with all four (ii-b) parameters symbolic (stage 8) and on lines (stages 9, 10) every parameter pivot
  is a constant times a product of g0, h^, 16 h^ + g0, 32 h^ + g0 (h^ = h0 + (p0 + l0)/2); on the s0-line of (i) (stage
  9) a constant times a power of s0. Monomials after h0 -> h^, up to two linear guards. Line degree after elimination: 22.
- **Charts** (K43): the stage-5 row E4_re21[X^0] with nr2 = 0 is (16 h^ + g0)(s1 + ni2) = -g0 ni2, X37's identity with
  h -> h^. Chart B (nr2 = 0, deviations scaled by ni2; all pivots numeric) at stage 10: 8 conditions in 5 unknowns,
  `[1]` in 0.1 s on (1, 6, 1/2, -1/3); 8 in 4, `[1]` in < 0.1 s on h^ = 0 (native with nr2 = 0 appended: 22 conditions
  in 20 unknowns, `[1]` in 24 s). So the second target of (ii-a) holds at stage 10 on both slices, h^ = 0 included (new;
  CLAIM, one prime). What timed out on h^ = 0 is the first target nr2 (chart A, stage 11; vacuum: AX11R).
- **(ii-b) cost is the single target nr3**: p0-line, stage 10: s1 `[1]` 0.1 s; nr3 `[1]` 369 s / 0.9 GB (with s1
  appended: no answer at a 300 s cap); ni3 with s1, nr3 appended `[1]` in 0.1 s (K19(3); M35: 98-121 s without).
- **Census** (M41): its 0.2-1.3 s per point rest on M31's symbolic export over Q (built in 9-30 s). Here a stage-11 point
  costs 20-40 min and no 4-5-parameter export exists; F_37^4 has 1.9e6 points. Not transferable as is.

## Expected failure mode

(i), (ii-a): 4-5-parameter stage-11 systems are vacuum's undecided 3-parameter runs plus two parameters, four profile
tails and a stage (K18); the generator dies first. On h^ = 0 the pivots h^ vanish (22 conditions in 20 unknowns at
stage 10 against 13 in 12), like h0 = 0 in vacuum, still open there. (ii-b): msolve on target nr3 on planes, then the
generator for three and four symbols (stage 10: a 1-core cluster job of hours).

## Cheapest decisive first test (about 1 h, cluster)

Target nr3 of M35's AXPiib10_pl ((p0, l0) plane over (1, 6), stage 10), 32 cores, 40 min cap, `-v 2`. `[1]`: planes
are feasible (ni3 follows in seconds with nr3 appended); go to the (h0, g0) plane, then three symbols with h^ as a
parameter. No answer: if the F4 degree still grows (K18), (ii-b) for four parameters needs another formulation; report
lines and planes. In parallel (1 core, cap 4 h / 64 GB): the 4-parameter stage-10 export with s0 = 0 (it serves (ii-b)
by ni2 = nr2 = 0 and chart B by nr2 = 0: the engine divides only by numeric units, so substitution commutes), and S3's
stage-11 s0-line generator, to learn whether any stage-11 line can be generated.

## Recommendation

**Launch with the changes below**, re-scoped to: (ii-b) for all four parameters (stage 10); the second target of (ii-a)
for all four parameters by chart B (stage 10); (i) and the first target of (ii-a) on lines and the special slices only
(h^ = 0 by chart A at stage 11), stated relative to vacuum (AX). Submit the first test before the lane starts (nothing
at stage 11 runs locally).

## Corrections to the brief

1. Goal: replace "decide (AX_p) for all parameters" by the scope above; state that (AX_p) on p0 = l0 = 0 contains (AX),
   so (i), (ii-a) for all parameters wait for vacuum (AX11R, (b9)).
2. "No result with symbolic parameters" is wrong for (ii-b): four one-parameter lines at stage 10 (M35 Sec. 4.2).
3. Second engine: none generates (AX_p) (`qslib.engines.axis` is a copy of M35's code; M31's `qexp.py` is vacuum
   chi-only; X32 / X36's model needs grad p != 0). Use `swarm/M35/review_checks/cart8.py` (K38) for the conditions,
   Singular from flint text (K40) for the solver, M31's engine on p0 = l0 = 0 with zero tails.
4. Step 4 (census) as written is infeasible; at most one- or two-parameter families from a symbolic export, with M35's
   degree-16 stage-9 p0-line of (ii-b) as the positive control.
5. Step 3: charts split (ii-a); chart B is cheap (above), the content is chart A, after AX11R reports, h^ = 0 first.
6. Stop rules: no job with more than two symbols before a plane is `[1]`; a generator over 4 h or 64 GB ends that
   formulation; a symbolic non-unit: eliminant, one stage up once (K7), then reality (K8); each guard locus (g0, h^,
   16 h^ + g0, 32 h^ + g0, s0) is a separate statement; no 4- or 5-parameter stage-11 job.
7. Every stage-11 run is a cluster run (generator 40 min locally; (i) msolve > 2 GB): plan batches early.
