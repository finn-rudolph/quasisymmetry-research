Last updated 2026-11-24 19:57 by M90 (Claude Opus 5.5)

# M90 result: qslib after round 10 (P1-P5, F1-F3 and exit status)

Brief: `swarm/M90/MISSION.md`. Assessment it implements: `rounds/R11/qslib_check/PROPOSALS.md`, `INVENTORY.md`.
All `qslib/` changes are in the working tree, UNCOMMITTED, for the referee; `qslib/cluster/gen_solve.sh` and
`qslib/tests/test_cluster_driver.py` are untouched and their change is `swarm/M90/gen_solve.patch`.

## 1. What was added or changed

| Item | Where | What |
|---|---|---|
| P3 | `qslib/msolve.py` | `Run.input_sha256`, `Run.executable_path` (resolved), `Run.version` ('0.11.0' / '0.11.0+dev'), `Run.summary()` (one line: status, input hash, build, binary with `~`, seconds, peak GB); `display_path()`; `run_msolve(..., elim_drl=)` (development builds only, needs `elim`; ValueError otherwise); `msolve_version` now probes through a bounded runner (20 s, 1 MB); CLI: `python -m qslib.msolve version`, `run --elim-drl K`, and a line `   msolve: <build> <binary>` in each `run` block |
| P3 | `swarm/M90/gen_solve.patch` | gen_solve's header names the build and binary through `python -m qslib.msolve version` (master: `0.11.0+dev ~/opt/...`); `usage()` prints the whole comment block (an old off-by-one); a header test in `tests/test_cluster_driver.py` that also matches `swarm/ORCH/cluster_out.py`'s `RE_GS_HOST` |
| P1 | `qslib/singular.py` (new) | `run` (fail-closed: exit 0, not killed, end marker last and once, no `?` line, no `FATAL` text in stdout or stderr, emitted values complete and unique; RSS watchdog `max_rss_gb`, process-group kill at the timeout, output limit, stdin closed, no `ulimit -v`, `--no-rc`; incremental log); `Run.values` raises `SingularError` unless ok, `Run.summary()`; `emit`, `ring` (sets `short = 0`), `poly`, `ideal`, `from_msolve_input`, `check_basis` (is_gb = (G'1), F_in_G = (G'2) via std(G), G_in_F via std(F); `holds` raises if Singular did not finish), `singular_version`; CLI `python -m qslib.singular run SCRIPT --timeout S` (exit 3 if not ok) |
| P2 | `qslib/exact.py` | `primes_below`, `crt`, `reconstruct` -> `Reconstruction` (ok, values, failures, problems, dropped, missing, modulus_bits, max_bits, denominator_lcm, `summary()`, `heights(n)`, `height_profile()`); fails closed on: no reconstruction, a disagreeing hold-out prime, a hold-out prime dividing a denominator, a key non-zero at a hold-out prime only, a `required` prime (default 65521) dropped / missing / not given, no hold-out prime, no strict structure majority; `rational_function` (Pade mod p; every sample, the hold-out ones included, must be reproduced) |
| P4 | `qslib/msolve.py` | `Answer.raw` (solve mode, not compared), `Answer.parametrization()` -> `Parametrization` (char, variables as printed, linear_form, degree, eliminant, denominator, numerators, scales; `added_variable`, `input_variables`, `n_points`, `coordinates()`), `galois_orbits(par, check=, variables=)` -> `Orbit` list (factor, degree, multiplicity, coordinates in F_p[theta]/phi, verified; ValueError if a coordinate fails the check); a strict parser of msolve's nested output (separators enforced; dyadic `a / 2^k` numbers) |
| P5 | `qslib/lanes.py` (new), `qslib/tests/test_lane_engines.py` (new), README | `lanes.load(path, sha256=prefix)`: import by path under a unique name, once per process, refusing another hash (`LaneHashError`); pins of qexp, e50, m40_engine, m40_point, m40_red, m46lib, m56_qmodel, plus what they import from lanes (M21 `gen21.py`, `lib21.py`, M16 `vj.py`, M40 `m40_crt.py`) and the CORE10 data file m46lib reads; README section "Engines outside the library" (what, importers, caveats, second engine, hash) |
| F1 | `qslib/acceptance.py`, `qslib/engines/__init__.py`, `qslib/engines/axis.py`, `qslib/tests/test_engines.py` | `KNOWLEDGE.md K..` -> `knowledge/methods.md K..` (K19, K26, K29, K38 all live there) |
| F2 | `qslib/README.md` | sections for provenance and the CLI, "Reading `-P 1` answers", `qslib.singular`, reconstruction, "Engines outside the library", "Exit status of the command lines"; gen_solve's build line; master and `--elim-drl` in "Reading the answer"; Singular sentence replaced by a pointer to `qslib.singular`; module table; tests table |
| F3 | `qslib/README.md` | suite time: "about 3 minutes", with both measurements (240 tests 172 s on two cores before; 322 tests 168 s on four cores now); `rules/COMMON.md` still says "about 4 min on two cores" (not mine to edit) |
| 7 | `qslib/engines/axis.py` | `python -m qslib.engines.axis` exits 3 (not 0) when no condition is left and nothing is written (test added); the other entry points already exit non-zero without an answer (`qslib.msolve` 3, `gen_solve.sh` 1/2), the new ones too (`qslib.singular run` 3, `qslib.msolve version` 3, `run` with a refused option 3) |
| misc | `qslib/__init__.py`, `qslib/msolve.py` docstring | module list; the msolve docstring named a test file that does not exist (`test_msolve_pitfalls.py` -> `test_msolve_live.py`) |

Backward compatibility: no public signature lost; new fields have defaults (`Run.input_sha256`, `executable_path`,
`executable_id`; `Answer.raw` with `compare=False`, `repr=False`); `run_msolve` gained the keyword `elim_drl=None`;
`Run.version` is a property. No lane constructs `Run` or `Answer` itself (grep). The `run` block of the CLI only
gained a line; `swarm/ORCH/cluster_out.py` ignores unknown lines in a block (read, and its 21 tests pass).

Design choices the referee may question:
- `Run.version` is probed lazily on first use (memoised per binary file), not in `run_msolve`: a probe costs 17 ms
  per run (censuses call `run_msolve` thousands of times), and `msolve -V` under `ulimit -v 2G` without
  `OMP_NUM_THREADS` spins (measured; wrapper scripts used in tests do exactly that). A binary replaced after the run
  gives `version` None (identity: inode, size, mtime), never the new build's label (M84's referee, Error 3).
- `check_basis` reduces F modulo std(G), not modulo G: exact membership whether or not G is a basis; with is_gb it is
  M85's (G'2).
- `reconstruct(required=(65521,))` by default, as the sketch says; a caller with other primes passes `required=()`
  (the failure message says so).
- msolve's convention as observed (0.11.0) and pinned by tests: x_i = -v_i(theta)/(c_i den(theta)), the last printed
  variable is theta; msolve reorders variables, adds `A` when no variable separates (then theta = -(sum lf_i x_i)/lf_n),
  and parametrises the radical (multiplicities only in `par.degree`).

## 2. Tests and run time

- Full suite: `MALLOC_ARENA_MAX=2 swarm/sw run M90 -m pytest -q qslib/tests`: **322 passed in 168 s** on cores 12-15
  (msolve 0.11.0, Singular 4.4.1; nothing skipped), three times (19:41, 19:49, 19:54); log `swarm/M90/test_run.txt`.
  Before: 240 tests. New: `test_singular.py` 47 (6 s), `test_lane_engines.py` 15 (0.1 s), P2 in `test_exact.py` 6,
  P3 5 and P4 6 in `test_msolve_live.py`, P4 2 in `test_msolve_format.py`, 1 in `test_engines.py`.
- `swarm/ORCH/test_cluster_out.py`: 21 passed.
- The patch: `swarm/sw run M90 swarm/M90/check_patch.py` copies `qslib/` to a temporary tree, applies the patch
  with `swarm/M90/apply_check.py` (no git or `patch` here), runs the patched `test_cluster_driver.py` there (8 passed)
  and parses the patched header with `cluster_out.parse_gen_solve` (PATCH_OK). A trap for anyone repeating it:
  `pyproject.toml` sets pytest's `pythonpath = ["."]`, which imports the repository's `qslib` (unpatched driver)
  unless the copy is imported first; the check script does that.
- Fault injection covered (all internally checked, one engine each, as the library's other tests): Singular errors in
  the middle, every `FATAL` text and X41's recovered log, early `quit`, spin, memory hog, output flood, exit status 1,
  SIGSEGV, missing binary; msolve stub master build, replaced binary, spinning and flooding probes; reconstruction
  with too few primes, a wrong hold-out residue, an unlucky / missing / absent 65521, a key only at a hold-out prime,
  a hold-out prime in a denominator, no majority; Pade with a planted wrong sample (fit and hold-out); truncated and
  malformed `-P 1` outputs, the flipped sign (fails the substitution check).

## 3. The gen_solve patch

`swarm/M90/gen_solve.patch` (91 lines of diff after a 5-line note): `git apply swarm/M90/gen_solve.patch` from the
repository root, AFTER the qslib diff is committed (the new header calls `python -m qslib.msolve version`) and when
no queued or running job executes `gen_solve.sh` (M61's 30237132 until about 11-25 16:45, per the brief). Header
before / after on the workstation: `... msolve 0.11.0` / `... msolve 0.11.0 /usr/bin/msolve`; with master on PATH:
`... msolve 0.11.0+dev ~/opt/msolve-master-<cpu>/bin/msolve`. `cluster_out.py`'s pattern `msolve (.*)$` still
matches (its group 4 is not used). No `-D` option for `--elim-drl` was added: `cluster_out.py` parses gen_solve
command lines with getopt string `g:t:j:m:G:e:l:o:x:nSh` and would lose the targets of a line with an unknown option;
`-x "--elim-drl 0"` works now.

## 4. Left out, and why

- P6-P10 and Sec. 3 of PROPOSALS.md: not in the brief.
- Per-orbit multiplicities: msolve's eliminant is squarefree (it parametrises the radical), so `Orbit.multiplicity`
  is the exponent in w (1 in every test) and the multiplicities show only as `par.degree > par.n_points`; local
  multiplicities would need a local Groebner computation per orbit.
- Characteristic-0 real-root boxes: parsed by the reader, not exposed (no user found); `galois_orbits` is mod p only,
  as proposed.
- `python -m qslib.msolve answer` prints no build (it runs no binary).
- The Singular RSS watchdog watches the Singular process itself, not children it forks with `system(...)`.
- `lanes.load` hashes the file it imports, not that file's own imports (they are pinned by the test instead).
- The lane rule "exit 3 without an answer" (O1) and output paths as arguments (O2): the user's / orchestrator's.
- `rules/COMMON.md` (suite time "about 4 min", the msolve paragraph) and `knowledge/`: not mine to edit.

## 5. Migration hints for lanes (old helper -> new function)

- `singrun.py` (copies in M43, M46, M49, M50, M53, M54, M55, M57, M72), M83 `work/chartlib.singular` (under
  `ulimit -v`), X41 `audit_runtime.run` + `singular_log_audit.fatal_messages` -> `singular.run` + `singular.emit`,
  read `run.values` after `run.ok`.
- `sing_poly` (M46 `m46lib`, M72, M75), M83 `chartlib.pstr5`, `trecon.pstr/qstr`, M85 `frecon.pstr/qstr/pmod`,
  `tests/test_msolve_live.singular_text` -> `singular.poly` / `singular.ideal` (`char=q` for `pmod`).
- `ms2sing.py` (M34, M48, X41 `prior/`) -> `singular.from_msolve_input`.
- (G'1)-(G'3) of M85 `frecon.py` and M83 `trecon.py`, `recon_gb.py`, `recon5.py` -> `singular.check_basis` (G'3:
  call it with G mod q, F mod q, `char=q`). X41's `lift`/`liftstd` cofactor certificates are not replaced.
- `ratrec` + CRT loops (M83 `recon_rows`, `recon_gb`, `recon5`, `trecon`; M85 `frecon`, `fstruct`, `diag_recon`;
  M80 `review/exact_point.crt_rr`; M72 `cert72`; X41 `rur_reconstruct`; M56 `m56_qmodel.crt`; M40 `m40_crt`) ->
  `exact.reconstruct` (`structure=` for the leading monomials; `exact.crt` for a single number).
- M85 `hprofile.py` -> `Reconstruction.height_profile()`.
- Prime lists (M72 `cert72.primes_below`, M40 `m40_crt.primes_below`, M85 `job.sh primes()`, M83 `units.sh`
  literals) -> `exact.primes_below`.
- Pade (M68 `line_degree.pade/reconstruct`, M68 `review/ref_trace_recon`, M83 `prior/recon`, the `padedeg` copies)
  -> `exact.rational_function`.
- M40 `m40_point.parse_param` / the sign loop of `solve_points`, M68 `m68lib.parse_rur`, `parse_elim` and their sign
  loops -> `Answer.parametrization()`, `Parametrization.coordinates()`, `msolve.galois_orbits(par, check=...)`;
  M68 `pattern` ~ `[o.degree for o in galois_orbits(par)]`.
- `sys.path.insert(0, "swarm/M46"); import m46lib` -> `qslib.lanes.load("swarm/M46/m46lib.py",
  sha256="63706a49b4d4c6c1")` (hash prefixes of all pinned engines: README, "Engines outside the library").
- Own hash helpers (M70 `canon_hash`, M72 `sha256_file`, X41 `sha`, M46 `_sha256`) and hand-written provenance
  prints -> `Run.input_sha256` / `run.summary()`, `WrittenInput.sha256`, `singular.Run.script_sha256`,
  `lanes.file_sha256`; `msolve -V` in logs -> `python -m qslib.msolve version`.

## 6. What this says about the structure

Library work; no mathematical statement. Observations, graded:
- exact (tested, msolve 0.11.0): msolve's `-P 1` conventions are not what the two lane readers assumed in full:
  besides the sign, msolve reorders variables and adds `A` with theta = -(lf . x)/lf_n, and it parametrises the
  radical, so a reader that takes `deg w` for the number of solutions with multiplicity is wrong on non-radical
  ideals (x^2, y - 1: degree 2, deg w = 1). M40's `solve_points` would give A the value 2 theta (harmless: A is not
  an input variable). Whether any lane relied on deg w as a count with multiplicity: not checked.
- numerical fact (measured here): `msolve -V` spins under `ulimit -v 2G` without `OMP_NUM_THREADS`, like a real run
  (K31): version probes need a timeout.

## 7. New ideas and unexplained observations

- `cluster_out.py` could read the new `   msolve: <build> <binary>` line of each block into the OUT row, so every
  answer in `JOBS.md` names its build (M84's referee, Error 3). About 20 min for the orchestrator.
- With `singular.check_basis` and `exact.reconstruct`, P7 (family-form GB checks, M86/M87) shrinks to the chart
  transforms; M86 could switch its copies of `frecon.py` to them (about 1 h).
- A lane rule (O1) is now easy to state: "exit 3 when there is no answer", as every qslib entry point does.
- Unexplained: why msolve's added variable carries theta = -(x + y + ...) rather than +(x + y + ...) (a convention;
  pinned, not understood).

## 8. Next steps

- Referee: read the qslib diff (about 2.2k added lines: about 1.3k of code and README, 0.9k of tests); re-run the
  suite (3 min) and `check_patch.py` (10 s).
- Orchestrator: commit the qslib diff; apply `gen_solve.patch` when no job runs `gen_solve.sh`; deploy both on the
  cluster; optionally update `rules/COMMON.md` (suite time; `qslib.singular` for Singular runs) and K31/K39 pointers.
- No cluster jobs were needed or requested.
