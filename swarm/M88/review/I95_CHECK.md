Last updated 2026-11-26 20:16 by the I95 checker (Claude Opus 5.5)

# I95: the guard plane h0 = 0 of (AX)(i) at stage 11, confirmation check

Checker: Claude Opus 5.5, fresh context, 26 Nov 18:09-20:16, launched by the orchestrator for R11 I95 (the finding of
M88's referee: `swarm/M88/REVIEW.md`, section "The guard plane h0 = 0", Open ends 2; `review/ref_runs.txt` Sec. 8).
Rules: `rules/COMMON.md`, `rules/REFEREE.md` (cluster-result check, standards), `rules/CLUSTER.md`. Cores 4-7, every
computation through `swarm/sw run M88`, at most two heavy processes. Read: the referee's section and scripts
(`h0test.sh`, `h0plane.sh`, `h0st.sh`, `msrun.py`), `swarm/M60/exp60.py`, `core60.py`, `ms60.py`, `cmp_exp.py`
(line by line), facts 0ff527cf, f785685f, 73f54d5f, 344bb284, 8da8c3b8, 7ec0b7a5, 97c10cc1, M64 `result.md` Sec. 6
(the h0 = 0 stratum), M70 `result.md` Sec. 4 (C0) and its census files, K70. My own scripts: `review/i95_gen.sh`
(generator with hash table), `i95_line.py`, `i95_ms.py`, `i95_sing.py`, `i95_points.py`, `i95_core.py`; outputs in
`review/i95_runs.txt`; cluster requests in `review/i95_requests.md`. The workstation was suspended for about 20 min
around 19:10; times below are the tools' own wall times.

## Summary

- **Confirmed, mod 65521 and mod 65519 (CLAIM, two primes):** no invariant stage-11 jet over any (0, g0, s0) with
  g0 s0 != 0. Regenerated from the raw export on, with my own scripts: every hash equals the referee's (raw f33e0798,
  inputs f508553a / 03f24313, full values below), msolve master gives `[1]` at both primes with the referee's F4
  counts (38714 pairs; 220.7 s each, two runs side by side at 2 threads; 1.78 GB).
- **The region is exactly g0 s0 != 0 and the derivation holds over Z_(p)** (code read; pivots printed at both primes;
  the exact export reduced mod p equals the mod-p exporter's at both primes). The Kummer weights touch only the 14
  unknowns and keep a `[1]` (7ec0b7a5).
- **Controls.** Positive at stage <= 8: at three random points of h0 = 0 the stage <= 8 core is non-unit, dimension 4,
  by msolve and Singular (M64: jets exist over every point at stage 8). The requested stage-9 control on a line did
  not finish locally (3 GB and 6 GB caps): a cluster request (I95CTL).
- **Second engine.** Singular agrees at sample points (stage-11 core and stage <= 9: unit). On a line msolve's `[1]`
  takes 2.4-6 s, but Singular gave no answer in any of four formulations (25-58 min each, under 0.7 GB): unfinished,
  cluster request I95SING. No engine disagrees.
- With 0ff527cf, (AX)(i) at stage 11 holds mod p on its whole domain g0 s0 != 0 (CLAIM). New fact d8c90967 under
  f785685f; notes on f785685f, 73f54d5f, 344bb284 (ET0 is no longer needed for Theorem 1's (i) mod p), 0ff527cf.

## Verdicts

1. **(AX)(i) at nominal stage 11 on the plane h0 = 0: for all (g0, s0) with g0 s0 != 0 there is no invariant stage-11
   jet, mod 65521 and mod 65519.** CLAIM (two primes), confirmed: regenerated and rerun independently (I95 checker).
   - Export: `exp60.py 11 0 sym sym` (exact over Q, qexp): 85 conditions, 30 variables, 25.9 s; sha256
     f33e0798ffd46da696488cc85be974f128c2c7dcc7c5d2c4bbbd090fa0a6617d, the referee's.
   - Cores (`core60.py RAW P - t u CORE --order lin`, 7.0 s each): 70 rows in the 14 unknowns s1v, s2v, nr2-nr7,
     ni2-ni7; 12 pivots; guards u, t.
   - Inputs (`ms60.py ... --wsub s1v=3,s2v=5,nr2=2,...,ni7=13 --write-only 1`): 70 rows + the guard row, 7.3 / 7.4 MB;
     sha256 f508553aa1a0abd844dc7343bb11cfbaba809f98fa659e9e9a15540e4c067f7e (65521) and
     03f243130bfa99b7a80205cbd4cbe6e568b4f737aa01ffddcbb3ca8d3c932762 (65519), equal to the referee's; lint: one exact
     duplicate row (warning, harmless). `i95_gen.sh` writes the same files from an empty directory at both primes and
     checks them against its table.
   - msolve master, the workstation's admitted build (`~/opt/msolve-master-ws`, commit 0ae16f24, registry entry with a
     pass), `-g 2 -l 44 -m 300 -t 2` through `run_msolve`: answer file `[1]:` ("Grobner basis has a single element",
     "No solution") at both primes; 220.7 s each (run side by side), peak 1.78 GB; 38714 pairs reduced, 77507 rows,
     largest matrix 34068 x 61364 (65521) and 34065 x 61361 (65519): the referee's counts exactly.
   - `-l 44` at a prime in (2^15, 2^16) is sound for a `[1]` (`rules/CLUSTER.md`).
   - Missing for more: over Q (R11 I67); a second exporter (K57); the stage-9 control and Singular on a line
     (verdicts 4-5; cluster).
2. **The region and the derivation over Z_(p).** ACCEPTED (exact, code read, pivots printed at both primes;
   `i95_core.py`, `cmp_exp.py`).
   - Export: qexp's raw conditions are equivalent to all conditions of nominal stage <= 11 for g0 != 0, for every call,
     h0 numeric included (8da8c3b8, Fact E: pivots rational x g0). The exact export reduces mod p (core60's `red`
     raises on a p in a denominator) and equals the mod-p exporter's (`exp60.py ... P`, 25 s) condition by condition
     up to non-zero scalars at both primes ("compared 85 conditions: 0 differ"): no exporter pivot constant vanishes
     mod p and no condition reduces to 0.
   - core60 (read line by line): a pivot is the coefficient c of a variable of degree 1 in its row, c a polynomial in
     (t, u) = (g0, s0) only; each other row h of degree d in that variable becomes c^d h(v = -g/c); only irreducible
     factors of pivots (the guards) are divided out; only the pivot rows are dropped (85 - 12 = 73 rows; 3 become
     identically 0, 70 remain). The 12 pivots, both primes (`i95_core.py`):
     a2v 8u, a3v 1536 t u^2, a4v c u^3, s3v c t u^2, a5v c t u^4, s4v c t^2 u^3, a6v c t^2 u^5, s5v c t^3 u^4,
     a7v c t^3 u^6, s6v c t^4 u^5, a8v c t^4 u^7, s7v c t^5 u^6, with c = 56881, 53174, 39224, 44255, 25602, 22647,
     52136, 12445, 13025, 38511 at 65521 (the referee's list) and 55727, 12953, 52703, 31894, 12136, 22191, 27147,
     63480, 42304, 43424 at 65519: monomials in g0, s0 with constants non-zero mod p; guards exactly {g0, s0}.
     nr8 and ni8 occur only in four stage-11 rows (D[0,0,7], D[2,0,5], D[4,0,3], D[6,0,1]) and leave the core free
     (their pivots in T3's core carry h0, `ref_runs.txt` Sec. 9).
   - ms60: no chart, keep/drop, rescale or extra rows; the guard is (g0 s0)(pivot guards g0 s0): the last row of both
     inputs is `zg0*t^2*u^2 - 1` (65520 = -1 mod 65521, 65518 = -1 mod 65519), the only row with zg0; 71 rows.
   So the `[1]` says: no stage-11 jet over any (0, g0, s0) in the closure of F_p with g0 s0 != 0. The region is all
   of (i)'s domain on this plane: (i) assumes g0 != 0, D_ell needs g0 s0 != 0, and s0 = 0 is the conclusion.
3. **The Kummer weights keep a `[1]`.** ACCEPTED (by 7ec0b7a5; code read). `--wsub` composes x -> x^w on exactly the
   14 core unknowns (the list names all 14 and nothing else); t, u and the guard variable are untouched (the guard
   polynomial in t, u is composed with the same map and does not change). A zero of the original pulls back to a zero
   of the substituted system over the closure (w-th roots), so the substituted `[1]` excludes zeros of the original.
   At sample points the unweighted core is unit too (verdict 5).
4. **Controls.**
   - Positive, stage <= 8: `core60 --stages 5,6,7,8` on the plane (6 monomial pivots, guards g0, s0; 8 rows in 8
     unknowns) at three random points of h0 = 0 (seed 9601): non-unit, msolve basis of 77 elements (exact, `-l 2`)
     and Singular `std`: dimension 4, at all three. M64's count (`swarm/M64/result.md` Sec. 6.2: dims 10, 10, 8, 6,
     -1 at stages 5-9 at a random point of h0 = 0) says jets exist there: the pipeline keeps them. A comparison of
     Krull dimensions with the raw stage <= 8 rows at the same points (no elimination) did not finish: Singular `std`
     ran over 15 min, msolve's exact basis hit the 3 GB cap (positive-dimensional in up to 28 unknowns); dropped.
   - Consistency: at two random points the stage <= 9 core (24 rows, 8 pivots) and the full stage-11 core are unit by
     msolve and Singular (M64: stage <= 9 is empty over a generic point).
   - Positive, stage <= 9 on a line (requested): not finished locally. The generic line (DRL, `-l 2`, `-m 300`) was
     killed at the 3 GB cap in F4 degree 9 after 7 min; the axis-parallel line g0 = T, s0 = 34119 crawled with
     `-m 300` (300-pair rounds in degree 9, about 17000 pairs pending; stopped after 8 min) and, with `-m 2000` at
     6 GB, was killed at the cap after 13 min inside its first degree-9 round. Unfinished, not results: cluster
     request I95CTL (`review/i95_requests.md`).
   - The referee's own attempt at this control used the Kummer form, which multiplies every solution by prod w =
     5443200 on these ten unknowns (K70): it could not have served (Errors 1).
   - M70's 26 points of C0 mod 31 cannot be used: 31 (and 37, 41, 43, 47, 53) are bad primes for this export path
     (`cmp_exp.py`: 67-83 of 85 conditions differ from the mod-p exporter; the core's pivots move to other stages).
5. **Second engine.** Agreement at sample points (CLAIM); on a line unfinished, no disagreement.
   - Singular agrees with msolve at sample points of the plane (`i95_points.py`, seeds 9602-9603): stage-11 core unit
     at two points, stage <= 9 core unit at two (16-40 s each), stage <= 8 dimension 4 at three. The referee had the
     raw conditions and the weighted core unit by Singular at two other points (`ref_runs.txt` Sec. 8).
   - Generic line g0 = 44669 + 3566 T, s0 = 34119 + 19859 T (seed 9595), the 70 rows of the plane core restricted to
     it: msolve weighted `[1]` in 2.4 s at 65521 and 6.0 s at 65519 (7416 pairs at both); Singular on the same rows
     without the Kummer substitution, in wp(level weights): `std` no answer in 1500 s (0.71 GB), `slimgb` no answer in
     1500 s (0.36 GB); `std` in dp on msolve's own Kummer-form input (byte-identical `.ms`): no answer in 1600 s (0.61
     GB).
   - Axis-parallel line g0 = T, s0 = 34119 (degree 10 in T against 15): msolve `[1]` in 4.2 s (one thread); Singular
     `std` in wp: no answer in 3500 s (0.68 GB).
   - Unfinished, not results; nothing disagrees. Cluster request I95SING (the generic line at both primes, 48 h).

## Errors and overstatements

1. **The referee's positive control on h0 = 0** (`ref_runs.txt` Sec. 8, `h0st.sh`; REVIEW "The guard plane h0 = 0",
   "positive control ... stopped at 3 GB"): it was run in the Kummer form, whose solution count on the line is the
   control's count times 5443200 (K70, "Controls"); a non-unit control belongs in DRL (or Singular wp). Not wrong as
   reported (unfinished), but the next attempt must not repeat it.
No other error: the referee's recipe, hashes, F4 counts, pivots and reading are reproduced exactly (the plane run's
"2.5-3 min at 1.8 GB" too: 220.7 s here with two runs sharing four cores).

## Graph changes (`swarm/sw facts check` passes)

- **New: d8c90967 "(AX)(i) at stage 11 on the plane h0 = 0 (M88 referee, confirmed)"** (finite statement, group
  (AX)(i), part of f785685f, status open): one CLAIM entry (verdicts 1-2; primes 65521, 65519; engines M60's plane
  core, weighted F4, msolve master; checked_by Singular at sample points; requests M88/I95CTL, I95SING); missing: the
  stage-9 control and Singular on a line (cluster), over Q, a second exporter. Placed after 97c10cc1 in `layout.toml`.
- **f785685f** "(AX)(i) at finite stages": `missing` (mod p all of g0 s0 != 0 is covered at stage 11, h0 = 0 by
  d8c90967) and the note on its stage-11 parts.
- **73f54d5f** "(AX)(i)": the note on planes (the guard plane h0 = 0 decided at stage 11 by its own core).
- **344bb284** "(AX)(i) on the guard locus h0 = 0": a note that Theorem 1's (i) mod p does not need it (finite stages
  suffice; d8c90967); ET0 still decides the stronger stage-10 statement. Its `missing` and evidence are unchanged.
- **0ff527cf**: the pointer "at stage 11 R11 I95" replaced by d8c90967.

## Knowledge changes

- **K70** (methods): Controls: a control that must be non-unit over a curve of jets goes in DRL or a weighted order
  without substitution, never in the Kummer form (Errors 1, verdict 4); Scope: "Singular `std` in `wp`" moved out of
  "Not tried": `std` and `slimgb` in wp gave no answer in 1500 s on a line msolve decides in 2.4 s (verdict 5);
  Source; index line ("non-unit controls ... run them in DRL").
- **K63** (mathematics): the clause on the guard plane h0 = 0 "not yet checked" replaced by the confirmation
  (d8c90967); its index line likewise.
- **attempts.md**: the referee's h0 = 0 plane marked confirmed; a line for this check (guard locus h0 = 0).
- **review_log.md**: a section for this check.

## Ideas and unexplained observations

- **I95** (`rounds/R11/IDEAS.md`): state set to worked, with the pointer; not to be carried over (its two cluster
  requests live in JOBS.md once submitted).
- Observation, not entered as an idea: on h0 = 0 the stage-11 plane (`[1]`, 1.8 GB) is cheaper than every smaller
  system tried on it: stage <= 10 alone gave no answer in 900 s / 3.5 GB (the referee), the stage <= 9 control on a
  line needs more than 6 GB (here). It is M88's measured rule "systems with points cost more than the inconsistent
  ones near them" (`swarm/M88/REVIEW.md` verdict 12) once more; nothing new to test.

## Open ends

- Cluster requests (`review/i95_requests.md`): I95CTL (the stage-9 control on two lines of h0 = 0, both primes, exact)
  and I95SING (Singular on the stage-11 generic line and on the control line, both primes). A `[1]` from I95CTL or a
  non-unit from I95SING stops the use of d8c90967.
