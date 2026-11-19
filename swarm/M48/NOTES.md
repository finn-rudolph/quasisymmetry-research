Last updated 2026-11-19 05:06 by M48 (Claude Opus 5.5, continuing after the Fable agent hit a usage limit)

# M48 NOTES: (AX0)(i) at stage 10 for all (h, s, g_1)

**Status (04:58): Gate A passed (orchestrator).** Core built with (h, s, g1) symbolic at stages 9 and 10 (seconds).
**Line s = 1 DECIDED at 65521: chart Q = 0 `[1]` (12 s; Singular 125 s) and chart Q != 0 `[1]` (721 s, 2 GB).**
Line s = 2 at 65521: chart Q = 0 `[1]` (15 s); chart AN running. Controls pass. Next: second line, second prime (32003),
then the one symbolic cluster job / census fallback, result.md.

## Files
- `j48.py`: library. `build_raw(L, h, s, p)` = model J (X29 exporter, ParModel copied from `swarm/M34/ax0_par.py`) with
  g_1 promoted to a parameter (equation `g1poly - g1 = 0` appended after level 4; g1 takes the unused variable slot
  `omega`); `eliminate(...)` = port of M43's top-down loop (pivots = constant x monomial in h, s, g1; fraction-free;
  parameter-monomial content stripped); `order='small'` = parelim's order.
- `core.py`: builds a core, writes `cache/<tag>.out` (pickle; git-ignored on purpose, rebuild with the command in the
  summary) and `runs/<tag>.json` (pivots, guards, degrees, terms).
- `solve.py`: specialises a stored core (`--set h=91,s=1`), writes the msolve input with `qslib.msolve.write_input`
  (guard = product of the remaining parameters, one Rabinowitsch variable) and runs `run_msolve`.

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

## Running
- 04:58 (Opus continuation) `line.sh sym 2 65521`: chart B UNIT (15 s, `runs/line10_hsym_s2_p65521.B.txt`); chart AN
  (msolve -l 44 -m 300, 9+1 eqs of degree <= 20) running, cap 1700 s -> `runs/line10_hsym_s2_p65521.AN.txt`.
- hunt10 (p = 113 left) -> `runs/hunt10.txt`; hunt9 positive control (p = 103 left) -> `runs/hunt9.txt` (stage 9 hits at
  p = 101: s = 1 h = 91; s = 2 h = 9; s = 3 h = 19, 59: the stage-9 curve meets every line, as expected).
- Singular std on chart AN of the line s = 1 (`runs/l10s1_AN_d20_sing.txt`, cap 1200 s, one core).
- ended: `chart.py --core line10_s1_p65521__bl --chart native --guard h` (blow-up of the g1 = 0 family, `blow.py`): no
  answer in 300 s (experiment; the line is decided by the charts anyway).

## Dead ends
(none yet)

## Next
1. Charts on the smallest line-core equation (Q != 0 / Q = 0), then native msolve; lines s = 1, s = 2, h = 1.
2. Stage-9 control on the line s = 1 mod 101 (must find h = 91).
3. Full core (h, s, g1) symbolic at stage 10; cluster request if > 3 GB.
