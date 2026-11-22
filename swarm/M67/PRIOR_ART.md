Last updated 2026-11-22 02:45 by the brief writer of M67 (Claude Opus 5.5)

# M67 prior-art check: the quadruple F1..F4 of (AX)(i) on the stage-9 cover (R9 IDEAS I24)

Question (orchestrator, under the user's delegation; a census, not a lane, unless the result calls for one): do the
four constant-coefficient stage-10 functionals F1..F4 of (AX)(i) (M63's l1..l4 applied to Phi_6; in CORE10:
core[8], core[5] and the span of core[9], core[6]) ever vanish together on the stage-9 cover with h g s != 0? M64's
count (Sec. 6.4) predicts: pairs vanish on a curve, triples at finitely many points, the quadruple nowhere (expected
dimension -1). Outcome table: `swarm/M65/REVIEW.md`, last section.

Scripts (`.py`) and logs (`.txt`, each below 10 kB): `swarm/M67/prior/`. Evidence words as in `rules/COMMON.md`.

## Closest earlier work (judged by substance)

- **M41** (round 8, `swarm/M41/result.md`, `census.py`): exhaustive F_p^3 census of (i) at stage 10 at 11 primes
  (1 896 328 points, no hit; U5). It tests the WHOLE stage-10 system (all rows of M31's export, unit test), i.e. F1..F5
  together. A common zero of F1..F4 with F5 != 0 is not a failure of (i) and is invisible to it. Not the quadruple.
- **M63** (`swarm/M63/e6_census.py`, `result.md` Sec. 7): single rows core[8], core[5], core[9], core[6], core[17] at
  70 + 47 random points mod 43, 47; each single row has zeros (a hypersurface); pairs and triples not run, and random
  points cannot see the isolated triple points.
- **M64** (`result.md` Sec. 6.4, J5): the dimension count and the proposal of this census (I24).
- **M65** (`result.md` Sec. 3; fact d3459ac5): certified real zeros of the triples (8, 6, 5) and (8, 17, 6) in D_ell;
  core[9] is non-zero at the first. Its referee costed this census (0.1 s per msolve call, `review/ref_i24_timing.txt`)
  and wrote the outcome table.
- Not on record before this check: any F_p census of pairs, triples or the quadruple. **What is new**: nothing beyond
  M65 REVIEW's costed test; this check is that test, run at six primes.

## Which rows (the F3, F4 combination)

- F1 = c core[8], F2 = c' core[5] on V9 (M63 Sec. 6; REVIEW verdict 9; CLAIM at three parameter points).
- M63 Sec. 6 (lane text): F3 in span(core[8], core[9]), F4 in span(core[5], core[6], core[8], core[9]); the review
  (verdict 9) checked the weaker "F3, F4 in span(core[5], core[6], core[8], core[9])". As F1..F4 are independent on
  the fibre, span(F1..F4) = span(core[5], core[6], core[8], core[9]), so the quadruple zero set is the common zero set
  of **core[5], core[6], core[8], core[9]** on the stage-9 cover. That is what was run (with core[0..4], the stage-9
  core). The identification has constant coefficients that depend on the parameter point; it is a CLAIM at generic
  points. The census tests the four CORE10 rows themselves, which is the substance needed: their common emptiness
  implies (i) (a subset of the stage-10 rows).
- Triples recorded on the way: **tripA** = core[8], core[5], core[6] (M65's certified real triple 8, 6, 5) and
  **tripB** = core[8], core[5], core[9] (= {F1 = F2 = F3 = 0} by M63's lane-level statement F3 in span(core[8],
  core[9]), where the core[9]-coefficient is non-zero).

## What was run

- `prior/i24_census.py p 4 WORKDIR`: every (h0, g0, s0) in F_p^3 with h0 g0 s0 != 0 and 1 <= h0 <= (p-1)/2. The other
  half follows from the sign symmetry K55, checked exactly in the script on CORE10's supports: every one of the nine
  rows used is homogeneous under (h, g, s, s1v, s2v, ni2) -> -(...) with nr2, nr3 fixed, so hits come in +- pairs
  with equal vdims (confirmed at every Singular-checked point and its mirror). Per point: msolve -g 1 on core[0..4] +
  core[5] + core[8] (the pair). At pair hits: the stage-9 core alone (vdim), tripA, tripB, and the quadruple wherever
  a triple is not the unit ideal (a quadruple zero is a zero of both triples). A hit = not the unit ideal = a common
  zero over the algebraic closure of F_p in the affine fibre.
- Inputs only through `qslib.msolve.write_input` (linted again by `run_msolve`); each carries the guard
  (h0 g0 s0) zg0 - 1 as asked (at a point a non-zero constant: it changes neither the ideal nor the vdim; Singular,
  without guard, gives the same vdims). CORE10 through `m46lib.load_core` (sha256-pinned).
- Checks: (1) the numpy specialisation equals a pure-Python one read from the raw CORE10 JSON at 5 points
  (`check_spec.py`, `check_spec_p31.txt`); (2) **second engine**: Singular `vdim(std(.))` with its own reader,
  specialiser and writer (no qslib, no msolve, no numpy) at every triple hit, 2-3 other pair hits and 2-3 non-hits per
  prime, each with its sign mirror: all agree with msolve on stage9, pair, tripA, tripB, quad
  (`sing_check.py`, `sing_check_p31/37/41/43/47.txt`); (3) fault injection of the Singular checker (+1 on core[8] or
  core[9] at the p = 31 tripB hit changes the answers as expected: `sing_fault.py`, `sing_fault.txt`); (4) positive
  control: pair hits at about p per prime; no msolve failure at any point.
- Bad primes: the stage-9 fibre of CORE10 has vdim <= 535 at every sampled point mod 29 and mod 41 (generic vdim 535:
  one sheet of the 536 is lost mod p; for 41 already in M41 `NOTES.md` l. 106), against 536 at 58-71 % of points mod
  31, 37, 43, 47 (`s9_vdim_sample.py`, `s9_vdim_sample_p*.txt`). At 29 and 41 the census sees 535 sheets; they count
  as weaker evidence.
- Cost: 76 min wall for the six census runs on cores 12-15 (4 workers; 0.107 s per point and core at p = 47), plus
  about 8 min for the vdim samples and the Singular checks: about 85 min in all.

## Result (CLAIM: mod p, F_p-rational parameter points only)

Counts are for the half h0 <= (p-1)/2; the full F_p^3 count is twice that. [generic] = stage-9 vdim equal to the
prime's generic vdim and off the four drop planes h = s, 4h + 5g = 0, g = 2h, 2h + s = 0
(`prior/summarize.py`, `prior/summary.txt`; the SUMMARY lines inside the census logs use 536 at every prime and so
mislabel the bad primes 29 and 41).

| p | generic stage-9 vdim | points (half) | msolve failures | pair hits half (full) [generic] | tripA (8,5,6) half (full) [generic] | tripB (8,5,9) half (full) [generic] | quadruple tested | quadruple hits |
|---|---|---|---|---|---|---|---|---|
| 29 (bad) | 535 | 10 976 | 0 | 20 (40) [10] | 0 | 0 | 0 | 0 |
| 31 | 536 | 13 500 | 0 | 8 (16) [5] | 0 | 1 (2) [1] | 1 | 0 |
| 37 | 536 | 23 328 | 0 | 20 (40) [16] | 1 (2) [0] | 1 (2) [0] | 2 | 0 |
| 41 (bad) | 535 | 32 000 | 0 | 10 (20) [5] | 1 (2) [1] | 0 | 1 | 0 |
| 43 | 536 | 37 044 | 0 | 19 (38) [11] | 0 | 1 (2) [0] | 1 | 0 |
| 47 | 536 | 48 668 | 0 | 27 (54) [16] | 0 | 1 (2) [1] | 1 | 0 |
| total | | 165 516 (331 032 full) | 0 | 104 (208) [63] | 2 (4) [1] | 4 (8) [2] | 6 | **0** |

- Pair: vdim 1 (a single jet) at every hit. Non-generic pair hits (vdim below generic or on a drop plane):
  41 of the 104, about the share of non-generic points among all points (29-42 % at the good primes,
  `s9_vdim_sample_p*.txt`); listed in `summary.txt`.
- Triple hits (each with its mirror; vdim 1 each), listed apart by fibre type:
  - p = 31: tripB (13, 28, 6), vdim 536, generic;
  - p = 37: tripA (6, 16, 31), vdim 535 (below generic);
  - p = 37: tripB (11, 17, 15), vdim 534, on the drop plane 2h + s = 0;
  - p = 41 (bad prime): tripA (3, 3, 40), vdim 535 = generic at 41;
  - p = 43: tripB (12, 2, 2), vdim 535 (below generic);
  - p = 47: tripB (3, 8, 25), vdim 536, generic.
  No point is a hit of both triples.
- Quadruple: tested at every triple hit; **no hit at any prime** (0 of 165 516 points in the half, i.e. of
  331 032 points of F_p^3 with h g s != 0 over six primes).

## Reading (per M65 REVIEW's outcome table)

- **A curve is excluded** (as far as a census can): a curve of quadruple zeros lies in the pair set, and the pair set
  shows about p hits per prime; not one of them is a quadruple hit, at any of six primes. So the F1..F4 route is not
  killed by a curve (more precisely: no curve component with F_p-points at these primes, e.g. none defined over Q;
  K20).
- **No recurring points**: no quadruple hit at any prime, so nothing recurs.
- **Outcome "none, with triple hits present"**: the triple steps do see isolated points (tripA at 2 of 6 primes,
  tripB at 4 of 6, some triple at 5 of 6; 0-2 hits per prime in the half, never about p, as the count predicts for
  finite triple sets and as M65's certified real triples show), and the quadruple is empty at all of them. This is
  U5-type evidence that the quadruple is empty over C with h g s != 0, i.e. that (i) holds without the
  jet-dependent F5 (Omega): the stage-9 core plus the four
  constant-coefficient rows core[5], core[6], core[8], core[9] would already have no common zero. **Evidence, never a
  proof** (CLAIM): a census sees only F_p-rational parameter points; a non-empty finite quadruple set formed by one
  generic sign-symmetric Galois orbit would show F_p-points at about 39 % of primes (K54), so six empty primes leave
  about 0.6^6 = 5 % for one such orbit, and the census is blind to orbits whose Galois group rarely fixes a point.
- Observations, not explained and not needed for the question: 3 of the 6 triple hits lie in fibres of vdim below
  generic (535, 534) or on the drop plane 2h + s = 0; at a non-generic share of about 29-44 % of all points this is
  not significant (about 0.4 for 3 or more of 6). The pair hit numbers vary between primes (full counts 40, 16, 40,
  20, 38, 54 at 29, 31, 37, 41, 43, 47; heuristic reading: an image curve whose components are not all defined over
  every F_p). All pair and triple hits have vdim 1 (one jet; no positive-dimensional fibre seen).

## Expected failure mode (of any lane on this question)

Turning the census into a statement for all parameters is the same 3-parameter elimination as (i) itself (M64 Sec.
6.4, K63: no plane of (i) fits in 3 GB in any direct-F4 form tried). The subsystem is smaller (9 rows instead of 19;
it drops core[17], the largest row with 40 435 terms), but nothing suggests that removes the wall. A structural
explanation of the emptiness would be an explanation of (i) (and of U5) itself, not something specific to I24.

## Required reading (for whoever uses this)

`swarm/M65/REVIEW.md` (last section); `swarm/M63/result.md` Sec. 5-6 and `REVIEW.md` verdict 9; facts f306189d,
c6e4bc52, d3459ac5; K20, K54, K55, K63 (`knowledge/INDEX.md`); `rounds/R9/IDEAS.md` U5, I24; this file and
`prior/summary.txt`.

## Recommendation: no lane needed

- The question is answered at the level a census can answer it, with the expected outcome (no quadruple zero at six
  primes, triple zeros present, no curve). A lane could only (a) prove emptiness, which is the K63 elimination for
  all parameters, or (b) extend the census, which adds evidence of the same kind. Neither is worth a lane now.
- Optional, if a later decision depends on the quadruple (e.g. choosing core[0..4] + core[5, 6, 8, 9] as the input of
  a certification attempt for (i)): (1) the census at more primes on the cluster to the K54 standard (15-25 primes;
  primes 53-113 are about 5 million points of the half, about 150 core-h at the 0.11 s per point measured here;
  estimate, not run); (2) one line test: K70's weighted F4 on a coordinate line with core[0..4] + core[5, 6, 8, 9]
  against the full CORE10, to see whether dropping core[17] and the other rows makes lines cheaper (not run).
- Suggested state line for I24 in `rounds/R9/IDEAS.md`:
  "State: census done (M67 prior-art check, `swarm/M67/PRIOR_ART.md`): exhaustive over F_p^3 with h g s != 0 (half
  by K55) at p = 29, 31, 37, 41, 43, 47 (29 and 41 bad primes of CORE10's stage-9 core): pairs core[5], core[8]
  208 hits (about p per prime, control), triples (8, 5, 6) 4 and (8, 5, 9) 8 hits (isolated points), quadruple
  core[5, 6, 8, 9] (= span F1..F4) no hit at any prime among 331 032 points, so no curve and no recurring points
  (CLAIM; evidence for emptiness, i.e. for (i) without the jet-dependent F5, never a proof). No lane: proving
  emptiness is the K63 elimination."
