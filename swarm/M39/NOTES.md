Last updated 2026-11-18 15:53 by M39 (Claude Fable 5.2)

# M39 notes: the shared library `qslib`

Status (15:53): items 1-4 and 6 done and tested (211 tests, 32 s). Item 5 in progress and working: engines copied
into `qslib/engines/` (pline, pcross from M35; axis = port of M35 ax1.py as functions + CLI; jetsys from M36);
regression suite `tests/test_engines.py` + `tests/engine_checks.py` (subprocesses): (AX)(i) 536 / 535 by the library
copy (13 s each) AND by M31's engine imported from its lane (0.5 s); (AX_p)(ii-b) stage-9 slices; the referee's
cart8.py run unchanged against the library copy: ALL OK; symbolic h0 export = numeric slices (stage 8) and stage-9
targets unit; M36 jet 1.6e-59; X3 / X12 through vj (by path) and jetsys, q10 = 2244.73059 / 3.3557e-6.
Next: finish test_engines (one toy test to fix), README section for engines, result.md, clean scratch.

## Done so far (files in `swarm/M39/qslib/`)

- `exact.py`: to_fraction, mod_p, rational_reconstruction, is_prime, poly_terms, sympy_to_flint, flint_to_sympy.
  Tests `tests/test_exact.py` (13).
- `msolve.py`: parse_input / lint_text / lint_file / parse_polynomial; format_input / write_input / extend_input;
  parse_answer / read_answer / vdim; run_msolve; CLI `python -m qslib.msolve lint|answer|run`. Tests
  `tests/test_msolve_format.py` (97, no binary), `tests/test_msolve_live.py` (82: Singular round trips, 38 pitfalls
  of msolve 0.11.0, runner), shared tables `tests/msolve_cases.py`.
- `acceptance.py`: make_diag, make_diag_map, force_residual, qs_surface_metrics, killing_defect, evaluate. Tests
  `tests/test_acceptance.py` (12) on helical (screw, pitch 1/k found), Solov'ev (rotation), Landreman family 1
  (exact, not QS: two-term 0.11-0.15 at eps = 0.1, Killing defect 0.085), coordinate map = Cartesian to 1e-9.
  JAX under 3 GiB without MALLOC_ARENA_MAX=2 aborts every time (4 of 4); the module now caps the arenas itself
  (mallopt) at its first JAX use: 3 of 3 pass without the variable.
- `cluster/gen_solve.sh`: tests `tests/test_cluster_driver.py` (7).

## Plan (order of the brief)

1. `qslib/msolve.py` (strict grammar: parser shared by writer, linter; runner; answer parser) + tests.
2. `qslib/exact.py` (rational parsing, mod p, rational reconstruction, sympy <-> flint) + tests.
3. `qslib/cluster/gen_solve.sh` + local test.
4. `qslib/acceptance.py` (port of `src/qsdiag.py`, pointwise Killing defect) + tests.
5. `qslib/README.md`.
6. Item 5 (engines) only after the above; engines are run from COPIES inside `swarm/M39/` (a run of
   `swarm/M31/slices.py` from its own directory was denied: it writes into `swarm/M31/runs`).

## msolve 0.11.0 parser facts found by hand (14:33-14:40, `scratch/ms.sh`; each becomes a test)

Silent misreadings (rc 0) beyond `rules/LANE.md`:
- like terms are not combined: `x+x-2` is read as `x-2`, `2*x+3*x-5` as `3*x-5` (the later term wins);
- a variable repeated in a term: `x*x-4` and `x^2*x-8` are read with exponent 1;
- a zero coefficient not first: `y-1+0*x` is read as `y-1+x` (first: rc 1, no output; char 0: spins);
- `2x-4` (no `*`) gives `[1]`; `1.5*x` and `1e3*x` are read as `x`; `x--1` as `x-1`; `2*-x` wrong; `x^-1` wrong;
- a blank or comment line before the variable line gives `[1]`;
- exponents are 16-bit: `x^65536` is read as `x^0`;
- characteristic not prime (65520): runs and prints a "basis";
- char 0: `x/2-1` gives `[-1]`; `2/3*x-1` and `x-1/2` are read correctly (rationals allowed in char 0 only as
  leading coefficient of a term).
Not silent: leading `+` segfaults (rc 139); coefficient = 0 mod p gives rc 1, no output; duplicate variable rc 1.
Read correctly (tested): spaces and tabs between tokens, implicit coefficient 1, negative coefficients with
|c| < 2^31, c in [p, 2^31) not first or first, non-first c in [2^31, 2^63), variable names that contain one another
(`x`, `x1`, `x10`; `s`, `sat`; `v`, `k3v0`), `x^1`, `x^0`, terms of 4000 characters, several polynomials per line,
a polynomial split over lines, trailing comma, CRLF, no final newline.
Confirmed from LANE.md: coefficient not first; fraction in char p; undeclared variable; `**`; parentheses; empty
list (rc 0, no output); first-written coefficient >= 2^31 truncated to 32 bits; >= 2^63 saturates anywhere.
Environment: under `ulimit -v` 3 GiB without OMP_NUM_THREADS rc 139 and an EMPTY output file; under 2 GiB it spins
(no output file); with OMP_NUM_THREADS=1 fine.
Output formats recorded for -g 1, -g 2, solve mode, -P 1/2, -e k in char p and char 0 (char 0 `-e k -g 2` prints only
the elimination ideal; char p prints the whole basis in the block order).

## Linter over the 473 tracked `.ms` files (first run, 14:55; list `scratch/lint_q.txt`)

40 files with errors, 32 with warnings only, 401 clean.
- PRIOR_ART finding 2 reproduced: rational-in-char-p 6 files (X13 `fixed2_L8_msolve_p32003_slice0`, `line3_L10_*` x4,
  `line3_L9_*_sat`), parenthesis 6 files (the four X13 `_sat` files, X28 `circular_parametric_linear{,_reduced}`),
  coefficient >= 2^31: 17 X30 files (+ the 5 X13 files, where the big numbers are numerators of fractions).
- NEW: X36 `runs/RgenericQ_p0_L{7..12}_cylinder_cone.ms`, `RcubicG_p0_L10_G003.ms` (7 files, char 0) write `+-`
  (e.g. `+-59/15*k3v1^3`). msolve 0.11 inserts a constant term 1 at each `+-` (`2*x+-3*y` is read as `2*x+1-3*y`, both
  characteristics; the 1 is dropped only if a constant term follows later in the polynomial). To check: are X36's
  char-0 results affected (TODO for result.md).
- NEW: X13 `fixed2_L{3..6}.ms`, `line3_L{3..6}.ms` are placeholders `dummy / 0 / 0` (zero polynomial; no output).
- warnings: duplicate polynomials 24 files (M22 20, X29 2, X30 2); unreduced coefficients (>= p, < 2^31) 7 more X30
  files; unused variable 1 (X30 `scope_eta_mode2_e1`).

## Dead ends

- Running another lane's engine from its own directory (writes there): not allowed; use copies.

## Next steps

Write `qslib/msolve.py` and its tests; run the linter over the 473 tracked `.ms` files (476 on disk; the 3 in
`swarm/M37/runs` are untracked).
