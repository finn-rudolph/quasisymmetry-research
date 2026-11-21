Last updated 2026-11-21 09:47 by M62 (Claude Opus 5.5)

# M62 notes

Status: 09:47. Part A items 1-3 done; Part B B1-B4 PASS (both checkers). Next: h0 = 0 specialisation of iia_L10 (X37), result.md.

Scratch (large files, not in git): /tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m62
(called <scratch> below; sha256 of every file recorded in the logs).

## Done

- A item 1: T3 rerun (`runs/a1_harm_sym.txt`): dump <scratch>/harm_sym.sing sha256 da0bfc68... = prior's. T4 rerun
  (`runs/a1_elim_line.txt`, `runs/a1_cmp_cores_prop.txt`): core sha256 c7592709... = prior's; 18 of 18. Diff of the
  copies (`runs/a1_diff_copies.txt`, `diff_copies.py`): only logging / forced pivots / subst hook (unused in A).
- qexp symbolic dump via qexp's own QEng.dump (`qexp_dump.py`, `runs/a1_qexp_dump.txt`): sha256 d098f96d...
- Singular checker (`chk_sing.py`, `tosing.py`): A1 PASS (54 ratio 1, D[1,1,0] qexp = h0 * e50; `runs/a1_sing.txt`),
  A2 PASS (18 +- matches, C_14 = (2h0-g0) C_2, pivots equal up to sign; `runs/a2_sing.txt`). Exact, Singular.
- Own-pivot control (`runs/a1_own_control.txt`): copied Line.run with e50line's own pivots reproduces M50's
  line_sym.sing.out (f8f14260...) byte for byte after the header; 9 of 55 proportional, as M50.
- First checker rewritten (`chk_flint.py`; reads the files, checks stages, bijection, CORE10 from the cluster file
  6760dd27...): A1 PASS (`runs/a1_flint.txt`), A2 PASS (`runs/a2_flint.txt`). Both checkers allow e50 rows that qexp
  drops as duplicates (needed at points; none in A).
- Faults (`faults.py`, `run_faults.py`; `runs/a3_faults.txt`, `runs/a3_fault_reasons.txt`): coefficient, term,
  swap across stages (dump and core), raw stage-5 row changed (A1, and A2 after M50's elimination: 36-polynomial
  core): all 16 runs FAIL at the right rows, both checkers.

- Part B (`run_partB.py`, `harm_gen.py`; logs `runs/b1_p0.txt`, `runs/b2_b4.txt`; details <scratch>/partB/*.txt):
  fresh qexp dumps byte-identical to the stored files (iib_L9 e33a5917, iib_h0_L9 71df1c96, iib_A_L9 bccb797f,
  M54 iib_A_L10 0a93ee55, iia_L10 589e1d85); every stored row = e50 row (ratio 1; D[1,1,0] ratio h0 in iib_L9 and
  iia_L10); e50's extra rows are duplicates qexp drops (p0: 2, h0 = 0: 2, lines: 2). Both checkers PASS.
- Caveat found: qexp D[1,1,0] = h0 * e50 D[1,1,0]; e50 strips h0 (equivalence only off h0 = 0), so for uses that
  specialise the symbolic export at h0 = 0 (X37's h0 = 0 certificate) a direct h0 = 0 e50 run is needed.

## Dead ends

(none)

## Next

1. Part B with `harm_gen.py L h0 g0 s0 n2zero out.sing` (QLog pivots, e50 sym raw rows substituted, LineForced):
   B1 p0 (10, 1, -2, 3/2; fresh qexp: the M43 checkers call qexp themselves); B2 iib_L9 (9, sym, sym, 0, n2) vs
   swarm/M31/cert/iib_L9.json e33a5917, iib_h0_L9 (9, 0, sym, 0, n2) 71df1c96, iib_A_L9 (9, sym, *-16, 0, n2) bccb797f;
   B3 M54 (10, sym, *-16, 0, n2) vs swarm/M54/runs/iib_A_L10.json 0a93ee55; B4/B5 X37 chart B, h0 = 0, M53, M57 all
   read swarm/M31/runs/iia_L10.json (10, sym, sym, 0) sha 589e1d85 (not in git; = swarm/M41/mkexport.py iia).
2. result.md: A4 statement + A5 proof (pivot-block independence).
