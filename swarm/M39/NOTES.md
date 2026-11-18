Last updated 2026-11-18 16:13 by M39 (Claude Fable 5.2)

# M39 notes: the shared library `qslib`

Status (16:13): FINISHED. All six items delivered in `swarm/M39/qslib/`; 235 tests pass in 143 s
(`MALLOC_ARENA_MAX=2 swarm/sw run M39 -m pytest -q swarm/M39/qslib/tests`). Final account: `result.md`; linter
output on the 473 tracked inputs: `lint_473.txt`. Nothing is running; no cluster request. A fresh agent has nothing
to continue; follow-ups (move to `qslib/`, remove `src/`, rules pointers, cluster test of the driver) are for the
orchestrator and listed in `result.md` Sec. 6.

## Done so far (files in `swarm/M39/qslib/`)

- `exact.py`: to_fraction, mod_p, rational_reconstruction, is_prime, poly_terms, sympy_to_flint, flint_to_sympy.
  Tests `tests/test_exact.py` (13).
- `msolve.py`: parse_input / lint_text / lint_file / parse_polynomial; format_input / write_input / extend_input;
  parse_answer / read_answer / vdim; run_msolve; CLI `python -m qslib.msolve lint|answer|run`. Tests
  `tests/test_msolve_format.py` (104, no binary), `tests/test_msolve_live.py` (85: Singular round trips, 38 pitfalls
  of msolve 0.11.0, runner), shared tables `tests/msolve_cases.py`.
- `acceptance.py`: make_diag, make_diag_map, force_residual, qs_surface_metrics, killing_defect, evaluate. Tests
  `tests/test_acceptance.py` (12) on helical (screw, pitch 1/k found), Solov'ev (rotation), Landreman family 1
  (exact, not QS: two-term 0.11-0.15 at eps = 0.1, Killing defect 0.085), coordinate map = Cartesian to 1e-9.
  JAX under 3 GiB without MALLOC_ARENA_MAX=2 aborts every time (4 of 4); the module now caps the arenas itself
  (mallopt) at its first JAX use: 3 of 3 pass without the variable.
- `cluster/gen_solve.sh`: tests `tests/test_cluster_driver.py` (7).

## msolve 0.11.0 parser facts found by hand (14:33-14:40; each is now a test in `qslib/tests/test_msolve_live.py`)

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

## Linter over the 473 tracked `.ms` files (final run 16:00; output `lint_473.txt`; analysis `result.md` Sec. 2)

40 files with errors, 32 with warnings only, 401 clean.
- PRIOR_ART finding 2 reproduced: rational-in-char-p 6 files (X13 `fixed2_L8_msolve_p32003_slice0`, `line3_L10_*` x4,
  `line3_L9_*_sat`), parenthesis 6 files (the four X13 `_sat` files, X28 `circular_parametric_linear{,_reduced}`),
  coefficient >= 2^31: 17 X30 files (+ the 5 X13 files, where the big numbers are numerators of fractions).
- NEW: X36 `runs/RgenericQ_p0_L{7..12}_cylinder_cone.ms`, `RcubicG_p0_L10_G003.ms` (7 files, char 0) write `+-`
  (e.g. `+-59/15*k3v1^3`). msolve 0.11 inserts a constant term 1 at each `+-` (`2*x+-3*y` is read as `2*x+1-3*y`, both
  characteristics; the 1 is dropped only if a constant term follows later in the polynomial). Checked: these seven
  files have no answer file and X36's result cites only its char-p inputs, so no recorded result rests on them.
- NEW: X13 `fixed2_L{3..6}.ms`, `line3_L{3..6}.ms` are placeholders `dummy / 0 / 0` (zero polynomial; no output).
- warnings: duplicate polynomials 24 files (M22 20, X29 2, X30 2); unreduced coefficients (>= p, < 2^31) 7 more X30
  files; unused variable 1 (X30 `scope_eta_mode2_e1`).

## Dead ends

- Running another lane's engine from its own directory (writes there): not allowed; use copies.
- A JAX arena guard that only acts before `import jax`: useless, user code imports JAX first. Acts at first use now.
- `Singular -v` without stdin redirected waits for input for ever (always pipe a script ending in `quit;`).
- argparse: negative parameter values need `--g0=-9/4`.

## Item 5 (engines), done 15:20-16:05

- `qslib/engines/`: `pline.py`, `pcross.py` (M35, copied by a script with asserted textual edits; source sha256 in
  each header), `axis.py` (M35 `ax1.py` as functions + CLI; exports at stages 7, 8 identical to the original's),
  `jetsys.py` (M36). Second engines stay in their lanes and are imported by the tests (M31 `qexp` + `slices.passes`;
  M16 `vj`); the referee's `cart8.py` runs unchanged against the copies (sys.modules aliasing, asserted).
- Regressions (all pass): (AX)(i) stage 9 degree 536 / 535 and stage 10 unit by both engines; (AX_p)(ii-b) stage-9
  slices; symbolic h0 (guards h0, h0 + g0/16 found; targets unit; stage-8 specialisation = numeric slices);
  Cartesian level 8 ALL OK; M36 jet 1.6e-59; X3 / X12 jets and q10.
- Mutation check by hand: `sc(2)` -> `sc(3)` in the C equation of a scratch copy of `pline.py`: Cartesian check
  FAILED (so the regression sees the copy and discriminates).
- One-off validation of the writer / parser on real inputs: 433 of 433 error-free tracked files unchanged by
  parse -> canonical -> parse; msolve -g 1 same on original and canonical form for 37 of 40 small files (3 not
  finished in 20 s, 0 different).

## Next steps

None for this lane (stopped). For the orchestrator: `result.md` Sec. 6.
