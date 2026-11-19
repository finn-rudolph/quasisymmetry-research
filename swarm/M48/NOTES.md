Last updated 2026-11-19 04:21 by M48 (Claude Fable 5.2)

# M48 NOTES: (AX0)(i) at stage 10 for all (h, s, g_1)

**Status (04:01): Gate A running (started 03:46, ends 06:46).** Pipeline written and validated on the positive-control
slice. Next: stage-10 core on lines, then with (h, s, g_1) symbolic.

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

## Running
- 04:16 `hunt10.sh "101 103 107 109 113" "1 2 3" 10` -> `runs/hunt10.txt` (looking for F_p-rational stage-10 jets with
  s != 0; one line = 2-3 min).
- 04:22 stage-10 core with (h, s, g1) symbolic, 65521 (`core.py --stage 10 --tag core10_sym_p65521`,
  log `runs/core10_sym_p65521.build.txt`).

## Dead ends
(none yet)

## Next
1. Charts on the smallest line-core equation (Q != 0 / Q = 0), then native msolve; lines s = 1, s = 2, h = 1.
2. Stage-9 control on the line s = 1 mod 101 (must find h = 91).
3. Full core (h, s, g1) symbolic at stage 10; cluster request if > 3 GB.
