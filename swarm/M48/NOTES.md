Last updated 2026-11-19 07:06 by M48 (Claude Opus 5.5, continuing after the Fable agent hit a usage limit)

# M48 NOTES: (AX0)(i) at stage 10 for all (h, s, g_1)

**Status (07:06): LANE ENDED (result.md, theorem.md).** Decided mod 65521 AND 65519 (CLAIM): the lines s = 1, s = 2
(h, g1 symbolic), the line h = 1 ((s, g1) symbolic) and the guard locus h = 0 ((s, g1) symbolic). K40 legs pass
(model A + Singular on slices). All (h, s, g1): cluster C10SYM at 65521 running (jobs 29629335 B, 29629338 AN), then
65519. Census at p = 101..113: all 27924 points (h, s) unit. Second prime is 65519 (speed: -l 44).

## Files
- `j48.py`: library. `build_raw(L, h, s, p)` = model J (X29 exporter, ParModel copied from `swarm/M34/ax0_par.py`) with
  g_1 promoted to a parameter (equation `g1poly - g1 = 0` appended after level 4; g1 takes the unused variable slot
  `omega`); `eliminate(...)` = port of M43's top-down loop (pivots = constant x monomial in h, s, g1; fraction-free;
  parameter-monomial content stripped); `order='small'` = parelim's order.
- `core.py`: builds a core, writes `cache/<tag>.out` (pickle; git-ignored on purpose, rebuild with the command in the
  summary) and `runs/<tag>.json` (pivots, guards, degrees, terms).
- `solve.py`: specialises a stored core (`--set h=91,s=1`), writes the msolve input with `qslib.msolve.write_input`
  (guard = product of the remaining parameters, one Rabinowitsch variable) and runs `run_msolve`.

- (Opus) `symtest.py <core> [n]`: sign symmetries of a core; `whom.py <core>`: scaling (weight) symmetries;
  `solvefile.py <file.ms> [msolve|singular|both]`: lint + msolve + Singular std on an input written by other code (K40);
  `chartB_sub.py`: chart Q = 0 with g1 eliminated through Q = 0 (Lemma 5 of `theorem.md`); `census10.sh`: plane census
  driver (half planes by the symmetry); `cluster/gen10.sh`: generator of the cluster request C10SYM.

## Done
- 03:52 positive control on the slice, p = 101, (h, s) = (91, 1): stage 9 core -> msolve: NOT unit, vdim 1, g1 = 63 = -1/8
  (as PRIOR_ART item 4); stage 10 core -> unit. (CLAIM, one prime; `runs/t9_91_1_p101.json`, `t10_91_1_p101.json`.)

- 03:53 line s = 1, stage 10, p = 65521: core built in 62 s, 124 MB (top-down order; `core.py --stage 10 --h sym --s 1
  --tag line10_s1_p65521`, log `runs/line10_s1_p65521.build.txt`): 13 monomial pivots (constants times h, g1, h g1),
  18 equations in k3v1, k3v3, k4v4 (+ h, g1), degrees 11..32, at most 5772 terms. Smallest equation E0 (117 terms) is
  linear in k3v1 with coefficient c g1 h^3 Q, Q = k3v3 h^2 + (3/2)(k3v3^2 + k3v3 h + h^2 + h) + (15/16) k3v3 + g1/32.
- 03:56 chart B (Q = 0 appended, guard h g1) on that line: **unit in 12 s, 94 MB** (`chart.py --chart B`). CLAIM, one prime.
- Low-level structure (h, s symbolic, `lowlev.py 7 sym sym 65521`): all level-5 conditions are multiples of ONE relation
  16 h^4 + 64 h^2 k3v3 + 4 h g1 + 2 s g1 + 48 h k3v0 + 32 k3v3^2 - 4 k3v3 = 0 (k3v2 was removed by the g1 equation,
  pivot 4).

- 04:11 chart A (Q != 0, k3v1 eliminated: 16 eqs in k3v3, k4v4, h, g1, degrees 23..51, guard h g1 Q) on the line s = 1,
  65521: NO ANSWER in 900 s / 2.2 GB, BUT the F4 log (`runs/line10_s1_p65521__A_sym.ms.log`) shows the degree falling
  24 -> 16, then rising 16 -> 26 while the pair list empties (3678 -> 56 pairs, still "new" elements): this is how a
  NON-UNIT basis ends, not a `[1]`. Suspicion: stage-10 jets exist on the line s = 1 at finitely many h over the
  closure of F_65521 (a K7-type exceptional set, or a component of the stage-9 curve that survives stage 10).
- Stage-9 control point (91, 1) mod 101 from the LINE core specialised at h = 91: same single jet (g1 = -1/8,
  k3v1 = -35, k3v3 = -49, k4v4 = -69); Q != 0 there: the control point lies in chart A.
- Rescaling by powers of h (`rescale.py`): best weights k3v1/h, k3v3*h, g1*h^2 lower the max degree only 32 -> 28.
- Partial cores on the line (`--skip k4v2`: 4 unknowns, degrees <= 29; `--minlevel 5`: 6 unknowns, 53 eqs, degrees 4..30
  with low-degree equations first): built, not yet run.

- 04:15 POSITIVE CONTROL on the line (stage 9, s = 1, p = 101): line core (h symbolic, 26 s) specialised at every
  h in F_101^* (`census_line.py --core line9_s1_p101`, 43 s): exactly one hit, h = 91 (vdim 1). Same answer as the
  checker's raw census. CLAIM (one prime).
- 04:20 stage-9 core with (h, s, g1) ALL symbolic, 65521: 38 s, 68 MB (`core.py --stage 9 --tag core9_sym_p65521`):
  14 pivots, all constants times monomials in h, s, g1; 5 equations in k3v1, k3v3, k4v4, degrees 18, 29, 23, 16, 13,
  terms 611, 4565, 1585, 384, 170. Smallest (170 terms) linear in k3v1, coefficient c g1 h^3 Q,
  Q = h^2 s^2 + h s^3 + (2/3) k3v3 h^2 + k3v3 h s + (2/3) k3v3 s^2 + k3v3^2 + s g1/48 - k3v3/24.
- 04:21 native msolve on the 6-unknown partial core of the line s = 1 (stage 10): stopped by me at 1.5 GB after 8 min;
  its F4 trace also ends like a non-unit basis (degree 9 -> 13, pairs 1336 -> 400, `runs/line10_s1_min5_native.ms.log`).
- hunt (`hunt10.sh`): stage-10 line cores over small primes, every h in F_p: s = 1, p = 101: no hit (100 slices unit).

- 04:23 **stage-10 core with (h, s, g1) ALL symbolic, 65521: 85 s, 128 MB** (`core.py --stage 10 --tag
  core10_sym_p65521`, `runs/core10_sym_p65521.json`, log `.build.txt`): raw 76 conditions (43725 terms, 13 s), 15 pivots,
  all constants times monomials in h, s, g1 (guards h, s, g1 only); 17 equations in k3v1, k3v3, k4v4, degrees 13..37
  (18, 29, 29, 29, 23, 16, 16, 13, 37, 37, 31, 31, 29, 24, 24, 18, 18), at most 13587 terms. The 5 stage-9 equations
  are among them (same Q). The checker's smallest-first order had not finished in 595 s: top-down order is the point.
- 04:23 second engine on the control slice: model A (`ax0_adapted48.py --L 9 --h0 91 --s0 1 --p 101`, 50 s; input linted
  clean) gives a single point as well (reduced basis = 10 linear polynomials). Two engines agree at (91, 1) mod 101.
- 04:26 CORRECTION of the 04:11 reading: chart B's own trace on the line also rises (8 -> 19, pairs running out) and
  then collapses to `[1]`. So the shape of chart A's trace does NOT indicate a non-unit; chart A on the line is simply
  undecided (too expensive in that form: dense rows, F4 degree 26+ in 5 variables, > 2.2 GB).
- chart B on the line with only the 9 core equations of degree <= 20 (`--maxdeg 20`): `[1]` in 12 s as well. So the
  high-degree equations are not needed there; subsets are sound for a unit.
- chart B with (h, s, g1) symbolic (`--core core10_sym_p65521 --chart B`): stopped by me after 6 min (rounds of minutes
  at degree 13-15, 630 MB); to be retried with `-l 44` and a degree subset.
- hunt, stage 10, p = 101, lines s = 1, 2, 3: no F_101-rational exceptional h (300 slices unit).

- 04:35 Singular leg (std, dp, one thread) on chart B of the line s = 1 (degree <= 20 subset, text from the qslib
  file via `ms2sing.py`): basis 1, 125 s. `chart.py --singular 1` now writes the Singular input directly from the flint
  polynomials (not through qslib; K40): control slice (91, 1) mod 101: stage 9 vdim 1, stage 10 unit.
- msolve pathologies found (dense rows): (a) a round that selects ~1000+ pairs stalls for minutes and GBs (seen with
  `-l 2` and `-l 44`); `-m 300` (`--pairs 300`) removes it; (b) F4 first builds the basis of the low-degree sub-ideal
  (E0 and the guard) up to degree 12-14 before it uses the stage-10 equations of degree 13+; (c) on a SLICE of the line
  core the unit is found at degree <= 10 with matrices <= 1613 x 1744 (0.3 s).
- **04:45 chart AN (the core as it is, guard h g1 Q, no substitution) on the line s = 1, 65521, 9 core equations of
  degree <= 20, `-l 44 -m 300`: UNIT in 721 s, 1984 MB** (`runs/l10s1_AN_d20_m300.txt`, F4 trace
  `runs/l10s1_AN_d20_m300.ms.log`: degree up to 20, then collapse 9, 8, 7, 6, 4). With chart B this decides the line
  s = 1 at stage 10 mod 65521: no jet with s = 1, h != 0, g1 != 0 over the closure of F_65521. CLAIM (one prime).
- hunt, stage 10: lines s = 1, 2, 3 at p = 101, 103, 107 (9 lines, 927 slices): no F_p-rational exceptional h.

- 05:00 Singular std on chart AN of the line s = 1 (degree <= 20 subset, one thread): NO ANSWER in 1200 s
  (`runs/l10s1_AN_d20_sing.txt`). The Singular leg stays on chart B (unit) and on slices.
- 05:02 SYMMETRY (exact mod 65521, all 17 equations of the symbolic stage-10 core, `symtest.py core10_sym_p65521 17`):
  the core is invariant under (h, s, g1, k3v1) -> -(h, s, g1, k3v1), k3v3, k4v4 fixed (K55 analogue). Exceptional
  points come in +- pairs; a plane census needs s in 1..(p-1)/2 only.
- 05:03 cluster request C10SYM written (`cluster/README.md`, generator `cluster/gen10.sh`): full (h, s, g1) core, charts
  B and AN, 65521 then 32003. Generator tested locally (100 s; targets lint clean; B target identical, sha256
  6b25c452..., to the earlier `core10_sym_B` input: the build is deterministic).

- 05:02 **line s = 2, stage 10, 65521: chart AN UNIT in 885 s, 1984 MB** (`runs/line10_hsym_s2_p65521.AN.txt`); with
  chart B (15 s) the line s = 2 is decided mod 65521 (CLAIM, one prime).
- 05:04 line s = 1 at 32003: core rebuilt at 32003 (`runs/line10_hsym_s1_p32003.build.txt`), chart B UNIT (15 s, -l 2).
- 05:10 K40 second ENGINE (model A, M35's pcross via `ax0_adapted48.py`, own writer) at stage 10, inputs lint clean,
  solved by msolve AND Singular std (`solvefile.py`, Singular text by `ms2sing.py`): (h, s) = (91, 1) mod 101: unit /
  unit (the stage-9 control point: at stage 9 both solvers give vdim 1, so the leg detects non-units); (2, 1) mod
  65521 (on the line s = 1): unit / unit. Model J agrees on both slices.
- 05:12 stage-9 plane census at p = 101 (positive control of `census_plane.py`, rows s = 1..16, then stopped): 14
  hits on 11 of 16 rows (the stage-9 curve; corrected 07:05 from "13 of 16"); rows 1-3 reproduce the line hunts exactly ((91,1), (9,2), (19,3), (59,3)),
  i.e. the specialised symbolic core and the line cores agree (`runs/plane_core9_sym_p101.txt`).
- `whom.py`: no weights (no scaling symmetry) on the symbolic core and the line core (confirms PRIOR_ART).

- 05:14 32003 dropped as second prime, FOR SPEED ONLY. CORRECTION (05:22) of my first reading: chart AN of the line
  s = 1 mod 32003 (msolve -l 2 -m 300; -l 44 is not available below 2^15) did NOT stall. Its log is block-buffered
  (`msolve_lb.sh`'s stdbuf does not make msolve flush per line; the log can lag by up to 4 KB): it looked frozen at
  one degree-12 round for 9 min, I killed it, and the flushed log shows it had reached degree 16 normally, with rounds
  3-4x slower than with -l 44 mod 65521 (expected total about 45 min instead of 12; `runs/line10_hsym_s1_p32003_AN.ms.log`).
  Chart B mod 32003 was `[1]` (15 s). Second prime now 65519 (> 2^15, so -l 44 is available and a `[1]` is sound).
  Lesson: judge msolve progress by CPU time and the .ms.log size after the run, not by a live tail.
- 05:16 **h = 0 (the guard locus), stage 10, (s, g1) symbolic, 65521: `[1]`** (native, guard s g1, all 57 core
  equations; 119 s, 386 MB; `runs/h0_10_native.txt`, log `.ms.log`). Core: `core.py --h 0 --s sym` (38 s): pivots
  constants x monomials in s, g1 (guards s, g1 = the hypotheses); 57 equations in 11 unknowns, degrees 2..17; smallest
  16 k3v3^2 - 2 k3v3 + s g1 = 0; no scaling symmetry (`whom.py`). So no stage-10 (AX0)(i) jet with h = 0, s g1 != 0
  mod 65521 (CLAIM, one prime).

- 05:19 **h = 0 at the second prime 65519: `[1]`** (core rebuilt mod 65519, native, guard s g1; 163 s, 386 MB;
  `runs/h0_10_native_p65519.txt`). So h = 0 is decided at two primes (CLAIM).
- 05:19 chart B with g1 ELIMINATED through Q = 0 (`chartB_sub.py`, Lemma 5 of `theorem.md`): on the line s = 1 mod
  65521 `[1]` in 7.4 s (6 -> 5 variables), agreeing with chart B. Symbolic version (h, s): 17 equations in k3v1, k3v3,
  k4v4, h, s, degrees 14..41, guard h s Q0 (1.38 MB input): to be run after the lines.
- line hunts complete: stage 10, s = 1, 2, 3 at p = 101, 103, 107, 109, 113 (15 lines, 1584 slices): all unit, no hit;
  stage 9 control, s = 1, 2, 3 at p = 101, 103: a hit on every line (h = 91; 9; 19, 59; 85; 1; 56).
- 05:30 model A at (h, s) = (0, 1) mod 65521 built (16 variables, 23 equations; input
  `runs/adA_h0s1_p65521_L10_base.ms`); the first solve's output line was lost (my pipe kept the wrong line); re-solving.

- 05:37 **line s = 1 at the second prime 65519: chart AN `[1]`** (1288 s under load, 1984 MB; chart B `[1]` 14 s):
  the line s = 1 is decided at TWO primes (65521, 65519) (CLAIM).
- 05:40 K40 for h = 0: model A (independent engine) at (h, s) = (0, 1) mod 65521, stage 10: msolve unit (499 s) AND
  Singular unit (10 s) (`runs/adA_L10_h0_build.txt`). Singular on the whole h = 0 core (s, g1 symbolic, model J): no
  answer in 1200 s (`runs/h0_10_sing.txt`).
- 05:38 census p = 101 stage 10: half plane complete, 50 rows x 100 h = 5000 points (all of (F_101^*)^2 by the
  symmetry): all unit, no hit, no missing answer (`runs/plane_core10_sym_p101.txt`).

- 05:51 **line s = 2 at the second prime 65519: chart B `[1]` (15 s), chart AN `[1]` (703 s, 1984 MB)**. With the
  65521 runs: **the lines s = 1 and s = 2 are decided at two primes (65521, 65519)** (CLAIM).
- symbolic core mod 65519 built (`runs/core10_sym_p65519.json`; same shape); the sign symmetry holds mod 65519 too.
- 05:52 symbolic chart B with g1 eliminated (`chartB_sub.py --core core10_sym_p65521`, 3 GB, 4 threads, cap 1750 s)
  started -> `runs/c10_Bsub_p65521.txt`. (A 5 GB variant was refused by the permission system; the lane's limit is 3 GB.)

- 06:21 symbolic chart B with g1 eliminated (`chartB_sub.py --core core10_sym_p65521`, (h, s) symbolic, 6 variables,
  -l 44 -m 300, 4 threads): NO ANSWER in 1750 s (timeout), 1358 MB; F4 at degree 16 (matrices 26405 x 57445, rounds
  of 30-48 s, about 2000 pairs left) (`runs/c10_Bsub_p65521.txt`, `.ms.log`). Locally out of reach like the appended form.
- 05:55 K40 on the line s = 2: model A at (h, s) = (3, 2) mod 65521: msolve unit (24 s), Singular unit (12 s)
  (`runs/adA_L10_s2_build.txt`).
- census p = 103 complete: all 5202 points (s <= 51) unit, no hit (`runs/plane_core10_sym_p103.txt`).

- 06:51 line h = 1 built as its own line core (`line.sh 1 sym 65521`): the core keeps 5 unknowns (k3v1, k3v3, k4v4,
  k5v1, k6v0: with h a number the top-down order meets non-monomial coefficients), 28 equations. Chart B `[1]` (9 s);
  chart AN NO ANSWER in 1700 s, 2.2 GB (F4 degree 12, matrices 97182 x 114638; `runs/line10_h1_ssym_p65521.*`).
  Better: the SYMBOLIC core specialised at h = 1 (valid: its pivots are monomials in h, s, g1 and h = 1 != 0): 3
  unknowns; chart B `[1]` in 1.5 s (`runs/c10s_h1_B.txt`); chart AN running (`runs/c10s_h1_AN.txt`, cap 1500 s).
- census p = 107 complete (5618 points, no hit); p = 109 complete or nearly; p = 113 running.

- 06:55 **line h = 1 DECIDED at two primes** via the SYMBOLIC core specialised at h = 1 (valid: pivots are monomials
  in h, s, g1): chart B `[1]` 1.5 s / 2.0 s, chart AN `[1]` 33 s / 30 s (65521 / 65519), <= 185 MB
  (`runs/c10s_h1_*.txt`). h-lines are cheap, s-lines are not: the core's high degrees are in h (h-degree up to 32);
  the specialised symbolic core at s = 1 (same 9 equations of degree <= 20 as the line core) gave no answer in 600 s.
- 07:03 **census complete**: stage 10, half planes s = 1..(p-1)/2, all h, at p = 101, 103, 107, 109, 113: 27924
  points, all unit, no hit, no missing answer (= all of (F_p^*)^2 by the symmetry) (`runs/plane_core10_sym_p*.txt`).

## Running
- nothing local. Cluster C10SYM at 65521: jobs 29629335 (chart B), 29629338 (chart AN), 32 cores, 380 GB, 24 h.

## Dead ends (scope: local, 3 GB, 4 cores; time caps as stated)
- Chart A (k3v1 substituted on Q != 0) on the line s = 1: dense, degrees 23-51, no answer in 900 s / 2.2 GB. Chart AN
  (the core as it is, Q in the guard) is the working form.
- Symbolic chart B (Q appended, 7 variables) without -l 44/-m: F4 degree 18 after 3.5 min, 636 MB, stopped. With g1
  eliminated (6 variables, -l 44 -m 300): degree 16, no answer in 1750 s / 1.4 GB.
- Singular std (one thread) on chart AN of the line s = 1 and on the whole h = 0 core: no answer in 1200 s.
- Blow-up of the g1 = 0 family (`blow.py`) + native with guard h only on the line s = 1: no answer in 300 s.
- Rescaling by powers of h (`rescale.py`): max degree 32 -> 28 only.
- No scaling symmetry to normalise a parameter (`whom.py`); only the sign symmetry (h, s, g1, k3v1) -> -(...).

## Next (for whoever reads the cluster answer)
1. C10SYM both `[1]` at 65521: run step 2 at 65519 (`cluster/README.md`); both primes `[1]` = (AX0)(i) at stage 10 for
   all (h, s, g1) (with h = 0 from above). A non-unit basis: eliminate to (h, s, g1), then stage 11 there (K7).
2. If C10SYM times out: use that h-lines are cheap (35 s): Singular std over the coefficient field (p, h), or an
   eliminant in h interpolated from h-lines; or an h-line census (every h in F_p, (s, g1) over the closure).
