Last updated 2026-11-18 16:40 by the referee of M39 (Claude Opus 5.5)

# M39 review (round 8): the shared library `qslib`

Read in full: MISSION.md, PRIOR_ART.md, result.md, NOTES.md, README.md, `msolve.py`, `exact.py`, `acceptance.py`,
`cluster/gen_solve.sh`, `engines/axis.py`, all tests and `msolve_cases.py`. I diffed the engine copies against
`swarm/M35/{pline,pcross,ax1}.py` and `swarm/M36/jetsys.py`. Everything ran on cores 16-19 under 3 GB; msolve always
ran with `OMP_NUM_THREADS=1` and a kill timeout. Scratch files (temporary) are in
`/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/ref_M39/`. No process is left
running.

- Suite: `MALLOC_ARENA_MAX=2 swarm/sw run ORCH -m pytest -q swarm/M39/qslib/tests`: **235 passed in 245 s** (2 cores),
  peak RSS 0.66 GB. The repository was unchanged afterwards (git status).

## Verdicts

1. **Writer** (`format_input`, `write_input`, `extend_input`): **ACCEPTED.**
   - On every input that passes the linter (433 of the tracked `.ms` files), `format_input` rewrote the file; the
     self-check passed and the polynomials are the same up to a scalar.
   - 48 random systems (2-3 variables; coefficients up to 2^40 over denominators up to 2^33+1; a guard in every third
     system) at 65521 and 32003. The vdim from msolve `-g 1` and `-g 2` on the written file equals Singular's
     `vdim(std)` read from text written by separate code: 48/48 (40 of them zero-dimensional, vdim 2-23).
   - In characteristic 0 a guard or target is written as `(c*g)*zg - 1` with a constant c > 0 (the primitive form).
     The ideal is the same up to rescaling zg.
2. **Linter** (`parse_input` / `lint_*`): **ACCEPTED, with one contrived hole.**
   - Rerun over the 473 tracked files: the same result file by file (40 with errors / 32 with warnings / 401 clean).
   - 30 new msolve 0.11.0 probes, where linter and msolve always agreed:
     - leading zeros in a coefficient, an exponent or the characteristic are read as decimal;
     - variable names declared in either order or nested (`x1,x`; `x10,x1,x`; `sat,s`; `ab,a,b`), and the names
       `_a`, `A`, `e`, `E`, `inf`, `nan`, and one of 300 characters;
     - in characteristic 0: unreduced and large rationals, two rationals in one polynomial, a rational constant
       written first;
     - a polynomial split over lines at `^`, `*` and a sign;
     - a negative unreduced first coefficient.
   - Hole: a characteristic line written in non-ASCII digits (`６５５２１`, `٦٥٥٢١`) passes as 65521, because the
     check uses `str.isdigit` and `int`. msolve computed in characteristic 0. `²` makes `parse_input` raise.
   - I found no ASCII input that the linter accepts and msolve misreads. The linter does reject some inputs msolve
     reads correctly (`x^0`; a later coefficient in [2^31, 2^63)); that only costs convenience.
3. **Runner and answer parser** (`run_msolve`, `parse_answer`, `vdim`): **ACCEPTED.** Every crash, timeout, kill,
   empty output or partial output tried gave NO ANSWER.
   - Real msolve outputs were classified correctly in every mode tried:
     - solve mode in characteristic 0: real roots, no real roots, and `-P 1`;
     - solve mode in characteristic p;
     - `[-1]` (no solution) and `[1,n,-1,[]]` (positive dimension);
     - `-e 1 -g 2` in characteristic p and 0;
     - `-g 1`;
     - unit ideal and positive dimension.
   - Fake executables:
     - a header that announces 2 elements with only 1 printed: NO ANSWER;
     - a `-g 1` output when `-g 2` was asked: NO ANSWER;
     - a process that kills itself with signal 40: `run_msolve` RAISES `ValueError` at `signal.Signals(-rc)`
       (l. 1002). This is not silent: the command line exits 1 and `gen_solve.sh` counts the target as having no
       answer.
   - The `OMP_NUM_THREADS` trap is reproduced. Without the variable msolve spins at 2 GiB (killed after 5 s) and
     segfaults at 3 GiB; with `OMP_NUM_THREADS=1` both runs finish.
4. **`qslib.exact`**: **ACCEPTED.** Hole: a sympy `Poly(..., modulus=q)` comes back with modulus None and its
   symmetric integer coefficients, so writing it at a prime p != q is silently wrong. (A flint nmod polynomial is
   guarded against this.)
5. **`qslib.acceptance`**: **ACCEPTED.**
   - On the helical field, Landreman's family at eps = 0.1 and Solov'ev (two surfaces each), the pointwise
     quantities are identical to `src/qsdiag.py` (difference 0). The metrics agree to round-off; `current` differs
     at about 1e-15 (numpy versus JAX least squares).
   - The only deliberate change: for `dpdpsi == 0`, `force_residual` divides by max|B||grad B|. The original gives 1
     identically in that case.
   - Killing defect on Landreman's family 1 (3 surfaces, 300 points): 0.216, 0.085, 0.027, 9.2e-3, 9.2e-4, 9.2e-5 at
     eps = 0.3, 0.1, 0.03, 0.01, 1e-3, 1e-4, and 1.1e-16 at eps = 0. So the defect is about 0.92 eps.
   - Removing the psi row gives the same numbers. No normalisation hides a defect.
   - The threshold `min_defect = 1e-6` corresponds to eps of about 1e-6: read the number, as the README says.
   - Hole: `evaluate` zips the surfaces with the `dpdpsi` list. If the list is shorter, the extra surfaces are
     silently skipped (checked: 3 surfaces with 2 values gave 2 rows).
6. **`cluster/gen_solve.sh`**: **ACCEPTED (local runs).** Exit status 0 / 1 / 2 / 64 as claimed: the 7 tests, plus
   my runs, all as expected:
   - a target name with a space: answered;
   - a stale target: no answer;
   - `-x "-g 1"` together with `-G g2`: NO ANSWER (mode mismatch);
   - `-t 0`: the runner's traceback counts as no answer, exit 1;
   - a missing final newline: only a warning, and the target is solved.

   Quoting is correct. The cluster test is the orchestrator's.
7. **`engines/`**: **ACCEPTED.**
   - The diffs are as each file's header states. pcross also drops `import sys, os, time`, which nothing uses.
   - The sha256 of the sources match the headers, and no name is left undefined.
   - `axis` against `ax1.py`, both run in scratch: stage 8 vacuum (ii-b); stage 7 pressure `all`; stage 8 (ii-b)
     with h0 symbolic, `--pelim 1 --plast 1`; stage 8 (i) at (4,-9/4,-3/2), where both report "no condition left".
     Across 14 files: the same variables and the same polynomials up to a scalar (after renaming `tau` to `zt` and
     `zg100+i` to `zg<i>`).
   - Mutation test: changing `sc(2)` to `sc(3)` at `pline.py` l. 302 in a scratch copy makes `cart8.py` print FAILED,
     and the test requires ALL OK.
   - The regressions test what they claim, with one qualification: in the M31 cross-check only the generator is
     independent. Both legs share `write_input`, msolve and `Answer.vdim`; this is acceptable because the writer and
     `vdim` were checked against Singular separately (item 1). The (AX_p) and M36-jet regressions have no second
     engine, as the lane says.
8. **Claims about the repository**: **ACCEPTED.**
   - The linter report is reproduced exactly.
   - The X36 `+-` finding is reproduced on synthetic inputs, in characteristic 0 and p, also in front of a fraction:
     - `2*x+-3*y, y-5` gives x = 7, where the intended system gives 15/2;
     - `7+x+-2*y` gives x = 9 instead of 3.
   - It is also reproduced on a real tracked file: `RgenericQ_p0_L8_cylinder_cone.ms` gives a different reduced
     basis than the same file with `+-` replaced by `-`. L7 is unchanged, because its polynomial ends with a
     constant term.
   - The X36 results files (`RgenericQ_p0_results.json`, `RcubicG_p0_L10_result.json`) have empty `"tests"`, so no
     recorded result rests on these inputs.
   - README misreadings checked directly against msolve: like terms; `x*x`; a later `0*x`; `2x-4` gives `[1]`;
     `x^65536` reads as 1; a composite characteristic; `x/2-1` in characteristic 0 gives `[1]`.
   - Beyond the lane's scope: 170 inputs are tracked only as `.ms.part*` pieces (X32, X36), plus 3 `.msolve` files
     (X31). I reassembled and linted them: 57 have errors, all placeholders `0` (X32 32, X36 25; msolve prints
     nothing for them); 1 has warnings only; 112 and the 3 X31 files are clean. None has a misreading class.

## Errors and overstatements

- `msolve.py` l. 4 names `tests/test_msolve_pitfalls.py`: the file is `tests/test_msolve_live.py`.
- `msolve.py` l. 292 says the parser "never raises on bad input", but it raises on the characteristic `²`. l. 884
  says `run_msolve` "never raises for a failed run", but it raises when msolve is killed by a real-time signal.
- `extend_input` (l. 589) says "the variables of src are kept in their order". In fact unused variables of src are
  dropped (default `keep_unused=False`), which changes what `-e k` eliminates.
- result.md Sec. 6.7, "X13 result.md l. 55-64 is already marked unsupported": the mark is in
  `swarm/ORCH/referee_round3.md` l. 788-790, not in X13's file.
- MISSION.md says that after the move the command is `pytest qslib/tests`. Bare `pytest` fails at collection
  (`No module named qslib`), because nothing puts the repository root on `sys.path` (checked on a scratch copy).
  `python -m pytest` and `swarm/sw run <ID> -m pytest`, the forms the README gives, work.

## STATUS changes

None to the proved, claimed or open lines. In the M39 lane row: "reviewed: all modules accepted (`REVIEW.md`); small
fixes listed there".

## KNOWLEDGE entries

### K39. Whitelist-lint every msolve input
- Lesson: msolve 0.11 silently misreads at least 15 input forms (table in `qslib/README.md`). M31's scan for known
  bad patterns (`scan_ms.py`) missed three classes present in tracked files: fractions in characteristic p and
  guards with parentheses (X13), and `+-` in characteristic 0 (X36: one extra constant 1 per `+-`). Write inputs with
  `qslib.msolve.write_input`, run them with `run_msolve` / `gen_solve.sh`, and lint every other input (split
  `.ms.part*` inputs after reassembly) before trusting an answer.
- Scope: msolve 0.11.0. The linter is conservative, and it cannot see a generator bug that is valid syntax (a
  truncated file, or a missing comma before a negative term; both give only warnings).
- Evidence: exact (probes pinned by tests; the referee reran 30 probes and the full lint). Source: M39 `result.md`
  Sec. 2, `qslib/README.md`, `swarm/M39/REVIEW.md`; added 2026-11-18 by the referee of M39.

### K40. A shared library is a common-mode failure
- Lesson: when two engines both write, run and read msolve through `qslib`, they share writer, solver and answer
  parser, so a bug there confirms itself. For a decisive claim keep one leg off the library: solve at least one
  slice with Singular (`std` / `vdim`) from text written by other code.
- Scope: every claim checked through `qslib`. The writer and `vdim` agree with Singular on random and real systems
  (M39 tests, this review); that lowers the risk but does not remove it.
- Evidence: heuristic (process). Source: `swarm/M39/REVIEW.md`; added 2026-11-18 by the referee of M39.

## Open ends

Nothing has to be fixed before the move. On the inputs real writers produce, I found no silent wrong answer.
Recommended at the move, each a few lines plus a test:
1. `msolve.py` l. 313: accept ASCII digits only (`re.fullmatch(r"[0-9]+", cs)`). Test with `６５５２１` and `²`.
2. `msolve.py` l. 1002: fall back to "signal N" when `signal.Signals` raises. Test with a fake msolve that runs
   `kill -40 $$`.
3. `acceptance.evaluate`: raise `ValueError` unless there is one `dpdpsi` per surface. Optionally return psi from
   `make_diag` too and report `psi_spread` for Cartesian candidates.
4. `exact.poly_terms`: refuse a sympy Poly over a finite field, or return its modulus.
5. The docstring fixes listed under "Errors and overstatements".

Optional:
- Make "polynomial over several lines" and "no final newline" errors. No tracked file has either, and they are the
  signatures of a missing comma before a negative term and of a truncated file.
- Kill the process group after a normal exit as well.
- `gen_solve.sh`: exit 64 for `-t 0`.

At the move:
- Delete `swarm/M39/conftest.py`.
- Keep `python -m pytest` in every instruction, or add `[tool.pytest.ini_options] pythonpath = ["."]` to
  `pyproject.toml`.
- The suite imports lane files (`swarm/M31/qexp.py`, `slices.py`, `swarm/M35/review_checks/cart8.py`,
  `swarm/M16/vj.py`). An edit there changes the regressions; treat those files as frozen.

Pending:
- The cluster test of `gen_solve.sh` (orchestrator; K37).
- X36's seven characteristic-0 exports must be regenerated before any use.
- The K31 update suggested in result.md Sec. 6.5.

## Addendum (orchestrator, 18 Nov): applied at the move

Open ends 1-4 fixed, each with a test (`msolve.py`: ASCII digits only in the characteristic line, real-time signals
give NO ANSWER; `acceptance.evaluate`: one `dpdpsi` per surface; `exact.poly_terms`: refuses a sympy Poly over a finite
field). Package moved to the top-level `qslib/`, `swarm/M39/conftest.py` deleted, `pythonpath = ["."]` in
`pyproject.toml` (bare `pytest qslib/tests` collects). Full suite after the move: 239 passed in 245 s on two cores.
`gen_solve.sh` tested on the cluster (jobs 29573095-96: UNIT / BASIS / NO ANSWER, exit 1 and 0); `shell_job.sbatch` now
propagates the exit status. `src/` removed; repository root on PYTHONPATH in all cluster drivers and `swarm/sw`;
`PROBLEM_STATEMENT.md`, `rules/LANE.md`, `rules/COMMON.md`, `rules/CLUSTER.md`, `INDEX.md` point at `qslib`. KNOWLEDGE K39,
K40 added, K31 updated. The optional items (multi-line polynomial / missing final newline as errors, process-group kill
after normal exit, `-t 0`) are not done.
