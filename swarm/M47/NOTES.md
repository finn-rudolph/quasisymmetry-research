Last updated 2026-11-19 03:16 by M47 (Claude Opus 5.5)

# M47 notes: (AX_p) with symbolic parameters ((ii-b) and chart B of (ii-a) at stage 10)

## Status

Started 02:50. Cluster test T1 (job 29621565: (ii-b) target nr3 on M35's (p0, l0) plane, stage 10, 65521, 32 cores,
msolve cap 40 min) submitted by ORCH at 02:49; outcome pending.

## Plan (from MISSION.md, re-scoped by PRIOR_ART.md)

1. T1 -> planes feasible or not for (ii-b).
2. Chart B of (ii-a) (nr2 = 0 => ni2 = 0): own driver on the pressure engine (`qslib.engines.pcross`), deviations
   scaled by ni2; slices -> lines -> planes locally; four parameters on the cluster (generator is the wall).
3. (i), chart A of (ii-a): only lines/slices, after AX11R.
4. Second engine: Singular from own text; cart8.py for the conditions.

## Tools (this lane)

- `pgen.py`: generator (qslib.engines.pcross, s0 = 0, engine zeros `--zero nr2`), cache `work/<key>.npz` (raw
  conditions, reusable), post-generation zeros/substitutions (`--zero2`, `--subs`), chart (`--chart c`: deviations
  scaled by c, c-powers divided out, c inverted), linear elimination with pivots const x c-monomial x parameter
  polynomial (guards, `--pelim 1`), msolve inputs via qslib, `--run <timeout>`.
  One export with nr2 = 0 serves BOTH chart B (chart ni2) and (ii-b) (zero2 ni2; s1 target; chart nr3 with s1 = 0;
  chart ni3 with s1 = nr3 = 0).
- `sing.py`: second solver leg (K40): own Singular text from the cache, NO elimination, same zeros/chart; std = 1?

## Done

- Slice (1, 6, 1/2, -1/3), stage 10, 65521 (generator 227 s, nr2 = 0): chart B 28 raw -> 8 polys in 5 unknowns, `[1]`
  0.1 s (= PRIOR_ART); (ii-b) native s1, nr3, ni3 `[1]` (15 polys in 12 unknowns); (ii-b) charts: nr3 != 0 (s1 = 0):
  6 polys in nr3 ALONE, `[1]`; ni3 != 0 (s1 = nr3 = 0): 7 polys in ni3 alone, `[1]`. Singular (raw, no elimination)
  agrees on all five (0.2-1.4 s).

## Dead ends

(none yet)
