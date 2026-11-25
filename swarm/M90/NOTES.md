Last updated 2026-11-24 19:58 by M90 (Claude Opus 5.5)

# M90 notes

Status: DONE (2026-11-24 19:58). P1-P5, F1-F3 and item 7 implemented in qslib/ (uncommitted, for the referee); full suite 322
passed in 168 s; result.md written. Waiting for the referee's review.

## Done
- P3: qslib/msolve.py: Run.input_sha256, executable_path, executable_id, version (lazy property, memoised per
  binary file; None if the binary was replaced), Run.summary(); display_path(); bounded probe _capture();
  run_msolve(elim_drl=) (dev builds only, needs elim); CLI `version` subcommand, `run --elim-drl`, a
  `   msolve: <build> <path>` line in the run block (cluster_out ignores unknown lines). Tests: test_msolve_live.py
  section 4. gen_solve.sh: swarm/M90/gen_solve.patch (header via `python -m qslib.msolve version`; usage() range fixed;
  header test in test_cluster_driver.py); verified: swarm/M90/apply_check.py applies it to the live files and gets the
  tested copies (swarm/M90/scratch/gs/b, 8 driver tests pass there; cluster_out parses its header; ORCH tests 21 pass).
- P1: qslib/singular.py (run, emit, ring, poly, ideal, from_msolve_input, check_basis, singular_version, CLI);
  qslib/tests/test_singular.py (47 tests, 6 s); the log is written as output arrives.
- P2: qslib/exact.py primes_below, crt, reconstruct (Reconstruction, height_profile), rational_function; tests in
  test_exact.py.
- P4: msolve.py Answer.raw, Answer.parametrization(), Parametrization, Orbit, galois_orbits; strict nested-output
  reader; tests in test_msolve_format.py (canned) and test_msolve_live.py section 5.
- P5: qslib/lanes.py (load with sha256 pin), tests/test_lane_engines.py (12 pins incl. transitive lane imports and
  the CORE10 data file); README "Engines outside the library".
- F1 pointers -> knowledge/methods.md; F2/F3 README; item 7: axis CLI exits 3 when nothing is written.
- Patch check: swarm/M90/check_patch.py (PATCH_OK). Trap: pyproject's pytest pythonpath=["."] imports the repo's
  qslib unless the copy is imported first.
- Details, design choices, migration hints: result.md.

## Next steps
Referee review of the qslib diff; then the orchestrator commits it and applies gen_solve.patch (result.md Sec. 3, 8).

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
