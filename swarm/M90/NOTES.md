Last updated 2026-11-24 19:34 by M90 (Claude Opus 5.5)

# M90 notes

Status: P3 and P1 done (uncommitted in qslib/; tests pass); next P2.

## Done
- P3: qslib/msolve.py: Run.input_sha256, executable_path, executable_id, version (lazy property, memoised per
  binary file; None if the binary was replaced), Run.summary(); display_path(); bounded probe _capture();
  run_msolve(elim_drl=) (dev builds only, needs elim); CLI `version` subcommand, `run --elim-drl`, a
  `   msolve: <build> <path>` line in the run block (cluster_out ignores unknown lines). Tests: test_msolve_live.py
  section 4. gen_solve.sh: swarm/M90/gen_solve.patch (header via `python -m qslib.msolve version`; usage() range fixed;
  header test in test_cluster_driver.py); verified: swarm/M90/apply_check.py applies it to the live files and gets the
  tested copies (swarm/M90/scratch/gs/b, 8 driver tests pass there; cluster_out parses its header; ORCH tests 21 pass).
- P1: qslib/singular.py (run, emit, ring, poly, ideal, from_msolve_input, check_basis, singular_version, CLI);
  qslib/tests/test_singular.py (47 tests, 6 s).

## Plan
P3 (msolve provenance) -> P1 (qslib.singular) -> P2 (exact: CRT, reconstruct, Pade) -> P4 (-P 1 parametrisations)
-> P5 (lane engine pins) -> F1-F3 -> item 7 (exit status of qslib entry points) -> full suite -> result.md.
qslib/ changes stay uncommitted; gen_solve.sh only as swarm/M90/gen_solve.patch.

## Facts found while probing (workstation, msolve 0.11.0, Singular 4.4.1)
- msolve -P 1 (char p): `[0, [p, nv, deg, vars, lf, [1, [w, den, [[v_1], ...]]]]]:`; char 0 adds `[[v_i], c_i]` and a
  second list `[1, [real root boxes]]` with dyadic numbers `a / 2^k`. Sign: x_i = -v_i(theta)/(c_i den(theta)).
  msolve may REORDER variables (`['y','x']`) and ADD a last variable `A` (lf not e_last; e.g. lf [1,1,1,1] for
  x,y,z,A); then theta = -(x+y+z) numerically (theta = value of A). An input variable named A gives `['x','A','A']`.
  In char p, w is squarefree (the radical); `deg` counts with multiplicity (x^2, y-1: deg 2, w = theta).
  Solve mode in char p prints the parametrisation even without -P.
- msolve -V under `ulimit -v 2G` without OMP_NUM_THREADS spins (the probe needs a timeout); probe costs 17 ms.
- Singular: errors go to STDOUT as `   ? ...` lines, exit status 0, it carries on; a script without `quit;` waits on
  stdin (use stdin=DEVNULL); `short = 0` is per ring (set after each ring; `if (defined(basering)) {short = 0;}`);
  big integer literals are read correctly in char p and 0; `Singular --dump-versiontuple` prints 4.4.1.
