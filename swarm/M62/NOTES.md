Last updated 2026-11-21 09:38 by M62 (Claude Opus 5.5)

# M62 notes

Status: 09:38. DONE: Part A items 1-5 and Part B (all listed exports) finished, no mismatch; result.md written.
Stop criterion met (Part A done, Part B done).

Scratch (large files, not in git): /tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m62
(called <scratch>; sha256 of every file in `runs/hashes.txt`; regeneration commands in `result.md` Sec. 8).
The prior check's own scratch files were moved to <scratch>/prior_check/ (same hashes as its copy_control.txt).

## Done (all exact, two checkers, unrefereed)

- A item 1: T3 rerun (`runs/a1_harm_sym.txt`): dump <scratch>/harm_sym.sing sha256 da0bfc68... = prior's. T4 rerun
  (`runs/a1_elim_line.txt`, `runs/a1_cmp_cores_prop.txt`): core sha256 c7592709... = prior's; 18 of 18. Diff of the
  copies (`runs/a1_diff_copies.txt`, `diff_copies.py`): only logging / forced pivots / subst hook (unused in A).
  Own-pivot control (`runs/a1_own_control.txt`): reproduces M50's line_sym.sing.out (f8f14260...) after the header.
- qexp symbolic dump via qexp's own QEng.dump (`qexp_dump.py`, `runs/a1_qexp_dump.txt`): sha256 d098f96d... =
  swarm/M31/runs/i3_L10.json.
- Checkers: `chk_flint.py` (flint, own parser, CORE10 from the cluster file, stages, bijection) and `chk_sing.py` +
  `tosing.py` (Singular; json/fractions converter): A1 PASS (54 ratio 1, D[1,1,0] qexp = h0 * e50), A2 PASS (18 +-
  matches, C_14 = (2h0-g0) C_2, pivots equal up to sign). `runs/a1_flint.txt`, `a1_sing.txt`, `a2_flint.txt`,
  `a2_sing.txt`; Singular scripts and outputs in `runs/singular/`.
- Faults (`faults.py`, `run_faults.py`; `runs/a3_*`, `runs/faults/`): 16 runs, all FAIL at the right rows. The prior
  check's cmp_cores_prop.py passes the stage swap (`runs/a3_prior_checker_on_swap.txt`): it has no stage check.
- A item 5: `lemma_pivot.md` (Lemma 1: the conditions generate I ∩ S for any unit pivot block; Lemma 2: sequential
  elimination; Corollary: M50's own core and CORE10 generate the same ideal over Q[p][1/(h0 g0 s0 (8h0-g0))]).
- Part B (`harm_gen.py`, `run_partB.py`; `runs/b1_p0.txt`, `runs/b2_b4.txt`, `runs/b5_iia_h0.txt`,
  `runs/b5_iia_g6.txt`, `runs/b_faults.txt`, details `runs/partB/`): p0 (M43), iib_L9, iib_h0_L9, iib_A_L9 (M31),
  iib_A_L10 (M54), iia_L10 (X37/M53/M57) and its specialisations h0 = 0 (X37 certificate) and g0 = 6 (M53): fresh
  qexp dumps byte-identical to the stored files; e50 = stored rows exactly (ratio 1, or h0 for D[1,1,0]; extra e50
  rows are multiples of lower rows). Both checkers PASS.
- Side observation (`struct_rows.py`, `runs/struct_rows.txt`, Singular, exact): D[1,1,0] = h0 D[0,0,1] and
  D[0,3,0] = (8h0 - g0) D[0,0,1] in the (i), (ii-a), (ii-b) symbolic exports.

## Dead ends

(none)

## Next

Nothing left in the brief. Suggestions: result.md Sec. 11 ((AX0) analogue: M35's engine against X29's exporter).
