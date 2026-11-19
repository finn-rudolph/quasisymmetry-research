Last updated 2026-11-19 04:08 by M48 (Claude Fable 5.2)

# M48 NOTES: (AX0)(i) at stage 10 for all (h, s, g_1)

**Status (04:08): Gate A running (started 03:46, ends 06:46).** Pipeline written and validated on the positive-control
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
- 04:03 positive control on the slice, p = 101, (h, s) = (91, 1): stage 9 core -> msolve: NOT unit, vdim 1, g1 = 63 = -1/8
  (as PRIOR_ART item 4); stage 10 core -> unit. (CLAIM, one prime; `runs/t9_91_1_p101.json`, `t10_91_1_p101.json`.)

## Running
- line s = 1, stage 10, p = 65521: `core.py --stage 10 --h sym --s 1 --tag line10_s1_p65521`
  (log `runs/line10_s1_p65521.build.txt`).

## Dead ends
(none yet)

## Next
1. Charts on the smallest line-core equation (Q != 0 / Q = 0), then native msolve; lines s = 1, s = 2, h = 1.
2. Stage-9 control on the line s = 1 mod 101 (must find h = 91).
3. Full core (h, s, g1) symbolic at stage 10; cluster request if > 3 GB.
