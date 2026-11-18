Last updated 2026-11-18 16:13 by M39 (Claude Fable 5.2)

# M39 result: the shared library `qslib`

Status: all six items of the brief are delivered in `swarm/M39/qslib/` (item 5 in the clean form: engine copies inside
the package, no cut-back). 235 tests pass in 143 s on cores 0-3 under 3 GB:
`MALLOC_ARENA_MAX=2 swarm/sw run M39 -m pytest -q swarm/M39/qslib/tests`. No new mathematics. Nothing in the
repository outside `swarm/M39/` was written. Usage, the pitfall table and the test list: `swarm/M39/qslib/README.md`.

Evidence levels: the library's own statements are tests (exact comparisons, or numerical at round-off). The known
results it reproduces are CLAIMs modulo one prime on slices, or numerical, exactly as in their sources.

## 1. What is in

| Module (lines) | Purpose | Tests | Checked against |
|---|---|---|---|
| `msolve.py` (1130) parser / linter | whitelist grammar; 19 error codes, 5 warning codes; `parse_input`, `lint_file`, `parse_polynomial`; CLI `python -m qslib.msolve lint` | `test_msolve_format.py` (104): every code, 21 tolerated variants | msolve 0.11.0 itself (`test_msolve_live.py`): 38 inputs the linter rejects are shown to be misread silently (30) or to give no answer (8); the 21 tolerated variants give the answer of their canonical form; 433 of 433 error-free tracked inputs survive parse -> canonical text -> parse; on 40 small tracked inputs msolve gave the same leading ideal for the original and the canonical form in 37 cases, a different one in 0 (3 unfinished within 20 s) |
| `msolve.py` writer | `write_input`, `format_input`, `extend_input`: flint / sympy / dict / strict-text polynomials; reduction mod p or clearing to primitive integers; guards, Rabinowitsch target, appended equations; coefficient first, no signs in char p; re-parses its output and compares | format tests incl. 60 random round trips and fault injection of the self-check (a formatter that writes `x*3*` or another coefficient is refused) | Singular `std` (reduced basis, given the unexpanded system) = msolve `-g 2` on the written file: four systems (coefficients >= 2^31 / 2^63 / 2^64; fractions; product guards and target; a target in the radical) at 65521 and 32003, one over Q |
| `msolve.py` runner | `run_msolve`: required timeout, kills the process group, sets `OMP_NUM_THREADS`, records `RLIMIT_AS`, peak RSS, exit status; lints first; removes a stale output; drains msolve's messages through a pipe (a spinning msolve wrote 75 MB to stderr in 3 s) | `test_msolve_live.py` (runner part): fake executables (segfault, late segfault after a complete output, spin, child process, flood, truncated, empty, missing) and the real trap | msolve 0.11.0 without `OMP_NUM_THREADS` under `ulimit -v`: NO ANSWER at 2 GiB (spin) and 3 GiB; with the variable (as the runner sets it) the answer under 2 GiB |
| `msolve.py` answers | `parse_answer`, `read_answer`, `Answer` (UNIT / BASIS / SOLUTIONS / NO_ANSWER), `vdim`, `elimination_ideal`; modes g1, g2, solve; `-P`, `-e` recognised from the output | 17 not-an-answer cases (truncated, header only, count mismatch, mode mismatch, unbalanced, ...); `Answer.is_unit` raises on NO_ANSWER, `bool(answer)` is an error | outputs recorded from msolve 0.11.0 in char p and 0; `vdim` against brute force on random monomial ideals and against M31's Singular degree (536, 535) |
| `exact.py` (204) | `to_fraction`, `mod_p`, `rational_reconstruction`, `is_prime`, `poly_terms`, `sympy_to_flint`, `flint_to_sympy` | `test_exact.py` (13) | flint (`is_prime` on 2300 numbers incl. strong pseudoprimes), round trips |
| `acceptance.py` (269) | port of `src/qsdiag.py` (`make_diag`, `force_residual`, `qs_surface_metrics`), the same for a coordinate map (`make_diag_map`), the pointwise Killing test (`killing_defect`), all verdicts (`evaluate`) | `test_acceptance.py` (12) | helical equilibrium (residuals <= 2e-14, Killing defect 2e-16, screw axis = z, pitch 1/k to 1e-8); Solov'ev (defect 1e-16, rotation); Landreman family 1 at eps = 0.1 (force 6e-15, two-term 0.11-0.15, defect 0.085) and eps = 0 (symmetric); the coordinate-map path = the Cartesian path to 1e-9 on Landreman's field-aligned map; synthetic fields with known symmetry groups, also after a rigid motion |
| `cluster/gen_solve.sh` (99) | generator, then msolve per target through `python -m qslib.msolve run`; exit status 0 / 1 (a target without answer) / 2 (generator failed) / 64 | `test_cluster_driver.py` (7), `test_engines.py` (end to end with the library generator) | run without `PYTHONPATH` from another directory; a wrapper `msolve` that spins or crashes on chosen targets; stale, missing, rejected and empty targets |
| `engines/` (1250) | `pline`, `pcross` (M35, copies), `axis` (M35's script `ax1.py` as functions and CLI), `jetsys` (M36, copy) | `test_engines.py` (14) + `engine_checks.py` (subprocesses) | section 3 |
| `README.md` | policy, usage per module, pitfall table, tests, how to add | - | - |

Reference numbers of the JAX memory trap: without `MALLOC_ARENA_MAX=2` the acceptance tests aborted 4 of 4 times under
3 GiB on 4 cores; `qslib.acceptance` now caps the malloc arenas itself (`mallopt`) at its first JAX use: 3 of 3 runs
pass without the variable, and a subprocess test pins this.

## 2. The linter on the 473 tracked msolve inputs

`python -m qslib.msolve lint -q <473 files>`: 5.2 s. 40 files with errors, 32 with warnings only, 401 clean. Full
output: `swarm/M39/lint_473.txt`. (476 `.ms` files are on disk; the 3 untracked ones in `swarm/M37/runs` are clean.)

| Class | Files | Which | Status |
|---|---|---|---|
| rational-in-char-p | 6 | X13 `runs/fixed2_L8_msolve_p32003_slice0.ms`, `line3_L10_msolve_p32003_slice0.ms`, `line3_L10_msolve_p{32003,32009,65521}_slice0_sat.ms`, `line3_L9_msolve_p32003_slice0_sat.ms` | PRIOR_ART finding 2: reproduced |
| parenthesis | 6 | the four X13 `_sat` files (`sat*(-12*k3v0)-1`), X28 `runs/circular_parametric_linear{,_reduced}.ms` (`(w-1)`) | PRIOR_ART finding 2: reproduced |
| coefficient-ge-2^31 | 17 | X30 `runs/probe_*`, `resume_*`, `solve_*` (list in `lint_473.txt`) | known (M31 `scan_ms.py`); with the 5 X13 files whose large numbers are numerators of fractions this is PRIOR_ART's 22 |
| double-sign | 7 | X36 `runs/RgenericQ_p0_L{7..12}_cylinder_cone.ms`, `RcubicG_p0_L10_G003.ms` | NEW, see below |
| zero-coefficient | 8 | X13 `runs/fixed2_L{3..6}.ms`, `line3_L{3..6}.ms`: placeholders `dummy / 0 / 0` | NEW, harmless (msolve gives no output) |
| warnings | 32 | duplicate polynomial: 24 (M22 20, X29 2, X30 2); coefficient in [p, 2^31): 7 X30 files (25 with the files above); unused variable: X30 `scope_eta_mode2_e1.ms` | read correctly |

By lane (files / with errors): M22 21/0, M25 2/0, M27 34/0, M31 5/0, M32 3/0, X13 20/14, X27 2/0, X28 2/2, X29 24/0,
X30 231/17, X33 10/0, X34 10/0, X35 13/0, X36 96/7. Files with a coefficient >= p: 29 by this count (PRIOR_ART: 30;
the linter stops at the first error of a polynomial, so a fraction hides a large coefficient behind it).

The new class `+-`: msolve 0.11.0 inserts a constant term 1 at every `+-` (`2*x+-3*y` is read as `2*x+1-3*y`, in
both characteristics, also before a fraction); the 1 is lost only when a constant term is written later in the same
polynomial, and it replaces a constant written earlier (`7+x+-2*y` is read as `x+1-2*y`). In the six X36 files at
L >= 8 this would change 1, 7, 9, 16, 23 (and 9 in `RcubicG`) polynomials. These seven files have no answer file next
to them and X36's `result.md` cites only its char-p inputs (clean), so no recorded result rests on them; regenerate
them before any use.

Further silent misreadings found by probing msolve 0.11.0 (none occurs in a tracked file; all in the README table and
pinned by tests): like terms are not combined (`x+x-2` = `x-2`); a variable twice in a term (`x*x` = `x`); a zero
coefficient (`0*x` = `x`); `2x-4`, a blank or comment first line, a `#` line in the body give `[1]`; `1.5*x`, `1e3*x`
= `x`; exponents are 16-bit; a composite characteristic is accepted; `x/2-1` in characteristic 0 gives `[1]`.

## 3. Engine choice (item 5)

Copied into the package, with every change stated at the top of each file and the sha256 of the source:
- `engines/pline.py`, `engines/pcross.py` from `swarm/M35/` (changes: relative import, `verbose=False`, `__main__`
  and path constant removed). Reason: vacuum and pressure in one engine; no division by g0 (K29); the referee checked
  it against Cartesian residuals through level 10 (K38); it is the engine of the pending (AX_p) requests.
- `engines/axis.py`: `swarm/M35/ax1.py` turned into functions (`axis_system`, `lin_elim`, `write_axis_inputs`) and a
  CLI with the same flags plus `--out`; msolve files through `qslib.msolve` (so guard variables are `zg0, ...`, the
  target variable `zt`); `--symcheck` not ported. The exports at stages 7 and 8 are polynomial-for-polynomial
  those of the original script.
- `engines/jetsys.py` from `swarm/M36/` (changes: the `M36_THREADS` environment hook and `__main__` removed; its two
  self-tests are now tests). Reason: numpy only, written from the definition, independent of the others.
- NOT copied: M31 `qexp` (divides by g0) and M16 `vj`: they are the second engines; the regression suite imports
  them from their lane directories (found by walking up from the test file, so the move of the package changes
  nothing). M35 `plib.py` (pickle cache), M36 `jetlib.py` (not needed by the regressions).

Regression suite (`tests/test_engines.py`; flint-heavy checks each in its own process):

| Known result | Library | Second engine | Time |
|---|---|---|---|
| (AX)(i), vacuum, stage 9, mod 65521: degree 536 at (4, -9/4, -3/2), 535 at (1, 6, 1) | 536, 535 | M31 `qexp` + `slices.passes`: 536, 535 (other unknowns, 294 instead of 293 basis elements) | 13 s + 0.5 s each |
| (AX)(i), stage 10 at (1, 6, 1): unit ideal | unit (28 raw conditions) | M31: unit | 31 s |
| (AX_p)(ii-b), stage 9: (1, 6, 1/2, -1/3): s1, nr3, ni3 in the radical; (1, -16, 0, 0) on 16 hh + g0 = 0: none | as M35 `result.md` | - | 28 s |
| (AX)(ii-b), g0 = 6, h0 symbolic, stage 9: targets in the radical; guards `h0`, `h0 + g0/16` found by the elimination | unit x 3; guards as expected | stage 8: the symbolic export specialised at h0 = 1, 5/3 has the reduced basis of the numeric slice (K29) | 16 s + 3 s |
| Cartesian residuals, level 8, seed 1 (K38) | - | the referee's `swarm/M35/review_checks/cart8.py` run UNCHANGED against the copies (module aliasing, asserted): ALL OK | 4 s |
| M36 `runs/real_jet9_a.json`: 765 equations | exact residual of the stored decimals 1.600e-59 | - | 0.3 s |
| X3 / X12 certified centres; q10 maxima 2244.73059, 3.3557e-6 | `jetsys` residual 8e-14 / 4e-15 | M16 `vj` residual; both reject a perturbed jet | 0.5 s |

Mutation check (by hand, not in the suite): with one constant changed in a copy of `pline.py` (`sc(2)` -> `sc(3)` in
the C equation) the Cartesian check prints FAILED. Not in the suite: stage 11 (generation > 15 min); M18's stage-10
jets (need a converter); symbolic stage 10.

## 4. Candidates left out (for a later lane, if two lanes need them)

- Engines: M31 `qexp` and M16 `vj` as library modules; M36 `jetlib` / `cert9` (Newton in coefficient space, Krawczyk:
  K21); M19 `cart.py`; the line-model lineage X13 `model.py` -> X29 -> M22 `line_model.py`; M25 `pjet*.py`;
  `ax1.py --symcheck`; a converter for M18's jets.
- msolve / Singular: parsing the solve-mode parametrisation and real roots (only status, dimension flag and degree
  are read); a Singular wrapper (`std` cross-check as in the test helper `singular_basis`, `lift` certificates K23,
  the RSS watchdog `msrun.sh`); F_p-span comparison of exporters (K29); exact rank tools (K22).
- Acceptance: the surface-free test T (K30); the "any surfaces" collinearity test and the N-field-period families of
  `src/test_vacuum_closed_line_qs.py`, `src/test_nfp_families_qs.py` (the map template is Landreman's family); a
  40-digit mpmath re-evaluation for a FOUND; a test that the surfaces are compact nested tori.
- Cluster: sbatch templates and the watcher (only the driver was asked for).

## 5. What failed, and limits

- Running a lane's engine from its own directory was denied (it writes into the lane's `runs/`): all engine runs use
  copies inside `swarm/M39/` or pure functions imported from the lane.
- A guard on JAX memory that acts only before the first `import jax` is useless (a user's field module imports JAX
  first); it now acts at the library's first JAX use. A script that runs JAX computations before calling the library
  still needs `MALLOC_ARENA_MAX=2`.
- The engine copies keep the lanes' internal interfaces (objects `SB`, `LS`); only `axis` has a documented interface.
- `vdim` enumerates the standard monomials (fine for 536; meant for at most about 10^6).
- The pitfall tests pin msolve 0.11.0; for another version they are skipped and the probes must be repeated.
- `gen_solve.sh` was tested locally only (no cluster access).

## 6. Follow-ups for the orchestrator

1. Move: `git mv swarm/M39/qslib qslib` (nothing in the package refers to `swarm/M39`; `swarm/M39/conftest.py` is
   then unused). Check: `MALLOC_ARENA_MAX=2 swarm/sw run ORCH -m pytest -q qslib/tests` (235 tests, 2.5 min).
2. `PYTHONPATH`: add the repository root in `swarm/ORCH/cluster/shell_job.sbatch` and `gen_then_solve.sbatch`
   (`gen_solve.sh` adds it for its own children already); drop `$ROOT/src` there and in `swarm/sw`.
3. Remove `src/`: `qsdiag.py` is ported (`qslib.acceptance`), the helical and Landreman fields live in
   `qslib/tests/qs_test_fields.py`; `System.killing_defect` is replaced by the pointwise test. Not ported:
   `pjets.py`, `test_nfp_families_qs.py`, `test_vacuum_closed_line_qs.py` and the round-1 scripts (git keeps them;
   C2-C8, P1, L5, X11 scripts that import `src` stop working).
4. `PROBLEM_STATEMENT.md`, "Testing a candidate": `qslib.acceptance` (`make_diag` / `make_diag_map`, `evaluate`,
   `killing_defect`); templates `qslib/tests/test_acceptance.py` and `qslib/tests/qs_test_fields.py`.
5. `rules/LANE.md`: replace the msolve section by a pointer to `qslib/README.md` ("msolve format pitfalls") and the
   rule "write inputs with `qslib.msolve.write_input`, run with `run_msolve`, lint anything else". `rules/COMMON.md`
   (Setup) and `INDEX.md`: `qslib/` exists; test command. `KNOWLEDGE.md` K31: JAX aborts 4 of 4 times without the
   arena cap; `mallopt(M_ARENA_MAX, 2)` at run time works; Singular reads `x^2/3` as `x^(2/3)`.
6. Cluster: run `qslib/cluster/gen_solve.sh` once on a tiny input (K37), e.g.
   `sbatch -p mit_preemptable -c 2 --mem=4G -t 00:10:00 swarm/ORCH/cluster/shell_job.sbatch M39 'qslib/cluster/gen_solve.sh -g "python -m qslib.engines.axis --L 8 --vac 1 --mode iib --h0=1 --g0=6 --tag t8 --out /tmp/t8" -t 60 -- /tmp/t8/t8_s1.ms /tmp/t8/t8_nr3.ms /tmp/t8/none.ms'`
   Expected: `t8_s1.ms: UNIT`, `t8_nr3.ms: BASIS`, `none.ms: NO ANSWER (missing)`, exit status 1 (job FAILED), and a
   second run without `none.ms` exits 0. New requests (M35's S2, S3) can then use this driver with
   `python -m qslib.engines.axis` as the generator instead of a per-lane `*_job.sh`.
7. Notes for other lanes' files: X36's seven char-0 exports (section 2) should be regenerated before use; X13
   `result.md` l. 55-64 is already marked unsupported.

No cluster request is pending.
