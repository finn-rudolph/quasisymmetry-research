Last updated 2026-11-21 09:30 by M62 (Claude Opus 5.5)

# M62 notes

Status: 09:30. A1 reproduced from git (same hashes); Singular checker A1, A2 PASS; next: flint checker with stage checks, faults.

Scratch (large files, not in git): /tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m62
(called <scratch> below; sha256 of every file recorded in the logs).

## Done

- A item 1: T3 rerun (`runs/a1_harm_sym.txt`): dump <scratch>/harm_sym.sing sha256 da0bfc68... = prior's. T4 rerun
  (`runs/a1_elim_line.txt`, `runs/a1_cmp_cores_prop.txt`): core sha256 c7592709... = prior's; 18 of 18. Diff of the
  copies (`runs/a1_diff_copies.txt`, `diff_copies.py`): only logging / forced pivots / subst hook (unused in A).
- qexp symbolic dump via qexp's own QEng.dump (`qexp_dump.py`, `runs/a1_qexp_dump.txt`): sha256 d098f96d...
- Singular checker (`chk_sing.py`, `tosing.py`): A1 PASS (54 ratio 1, D[1,1,0] qexp = h0 * e50; `runs/a1_sing.txt`),
  A2 PASS (18 +- matches, C_14 = (2h0-g0) C_2, pivots equal up to sign; `runs/a2_sing.txt`). Exact, Singular.

## Dead ends

(none)

## Next

1. A1: regenerate T3 (harm_sym.py --dump), T4 (elim_line.py, cmp_cores_prop.py); hashes; diff of copied code.
2. A2: Singular checker (json + fractions converter, no flint), faults in both checkers.
3. A4: exact statement in result.md; A5 optional proof.
4. Part B in order: M43 Prop. 1 (p0), M31 iib_L9, M54 line, X37 chart B / h0 = 0, M53, M57.
