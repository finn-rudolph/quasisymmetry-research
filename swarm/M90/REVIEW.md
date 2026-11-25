Last updated 2026-11-24 20:27 by the referee of M90 (Claude Opus 5.5)

# Review of M90: qslib after round 10 (P1-P5, F1-F3, exit status)

Referee: Claude Opus 5.5, fresh context, 24 Nov evening (finished 20:30), cores 12-15. Read: `MISSION.md`, `result.md`,
`NOTES.md`, `rounds/R11/qslib_check/PROPOSALS.md`, the whole qslib diff (`git diff qslib/`, the new `singular.py`,
`lanes.py`, `test_singular.py`, `test_lane_engines.py`), `gen_solve.patch`, `check_patch.py`, `apply_check.py`,
`swarm/ORCH/cluster_out.py` (gen_solve parser) and its tests, the consumers of the changed API (grep below), M85's
`frecon.py` and M83's `trecon.py` / `recon_gb.py` / `recon5.py` (the (G'1)-(G'3) code `check_basis` replaces), the facts
the README cites. My scripts and their output: `swarm/M90/review/` (`ref_log.txt`; `referee_fixes.diff` is my change to
the lane's working tree). A library lane: no mathematical statement; the verdicts grade code.

Runs: the full suite `MALLOC_ARENA_MAX=2 swarm/sw run M90 -m pytest -q qslib/tests` on the lane's tree: **322 passed in
168 s** (reproduces `result.md`); on the final tree (with my fixes) **323 passed in 168 s**;
`swarm/ORCH/test_cluster_out.py`: 21 passed; my scripts: about 11 s in all; the patch check: 7 s.

## Verdicts

1. **P1 `qslib.singular`** (`run`, `emit`, `ring`, `poly`, `ideal`, `from_msolve_input`, `check_basis`,
   `singular_version`, CLI). **ACCEPTED (exact, as a tool; one engine, Singular), after the referee's fixes; as
   delivered it had an error that silently falsifies a check (Errors 1).**
   - `run` is fail-closed as claimed. Read line by line; besides the lane's 47 tests I probed (`review/ref_run.py`):
     an error inside a proc, an unclosed brace, comment or string at the end of the script, a `quit;` in a branch,
     a script that prints a `?` line itself: all not ok. The end marker is derived from the script's hash and must be
     the last stdout line and occur once; `?` lines and fatal texts are searched in stdout and stderr, values
     included; a killed run (timeout, RSS watchdog, output limit), a non-zero exit or a signal is not ok;
     `Run.values` raises unless ok; `check_basis` returns None fields when the run is not ok and `holds` raises.
     No path from a failed or partial run to `ok` was found. What it cannot see: Singular's warnings, which `--no-warn`
     hides (Errors 3).
   - `check_basis` tests what its name says. is_gb = `reduce(lead(G), lead(std G)) = 0` and
     `reduce(lead(std G), std(lead G)) = 0`: the leading ideals of G and of std(G) agree, i.e. G is a Groebner basis
     of (G) (the first inclusion always holds; the second is the condition); F_in_G reduces F modulo std(G), exact
     membership whether G is a basis or not; G_in_F reduces G modulo std(F). With G mod q, F mod q and `char=q` this
     is M85's (G'3) (a), (b), (c). Over Q(t): with `params` the ring is `(0,t)`, so the check is over the FIELD Q(t):
     `(t*x) = (x)` holds there although not at t = 0 (`review/ref_qt.py`). That is a correct reading of "over Q(t)",
     but the docstring did not say it; I added it (docstring and README).
   - Converters: `poly` writes rationals as `(a/b)*monomial`, integers in full; the round trips through Singular's
     own printing pass (lane's tests, rationals and coefficients above 2^64, char 0 and p). Singular reads primes up
     to 2^31 - 1 correctly and refuses 32-bit and 62-bit primes with an error (fail-closed; checked).
   - Missing for nothing more: it is a tool; its use in a decisive claim still needs the referee's own mathematics
     (K40, K57).

2. **P2 multi-modular reconstruction in `qslib.exact`** (`primes_below`, `crt`, `reconstruct`, `Reconstruction`,
   `heights`, `height_profile`, `rational_function`). **ACCEPTED (exact for the arithmetic; its output is a CLAIM
   validated at the hold-out primes, as the docstring says).** CRT basis, rational reconstruction (bounds
   sqrt(M/2), unique), hold-out comparison, the "non-zero at a hold-out prime only" check, the structure majority
   (strict; ties fail) and the required-prime logic (dropped, missing, not given) read line by line. My own test
   (`review/ref_recon.py`): 300 random rationals of 120 bits back exactly from 8 CRT primes; too few primes, a wrong
   residue at a hold-out or a CRT prime, 65521 absent / without data / with another structure, no majority, a key
   only at a hold-out prime, a hold-out prime in a denominator, no hold-out prime: all `ok` False with the reason;
   an unlucky CRT prime is dropped and the rest stays exact; 65521 as a CRT prime counts as present. A wrong
   reconstruction can be `ok` only if it agrees at every hold-out prime: probability about (keys at risk)/prod(q);
   with 20000 too-large keys and the single hold-out 65521 none passed (and the run was not ok anyway). No minimum
   number of hold-out primes is enforced (one is allowed): a caller's choice, stated in the README. Padé: a known
   function back, a wrong fitting or hold-out sample refused, too few samples None. numpy integer residues are refused
   loudly (OverflowError / TypeError), not silently (minor).

3. **P3 msolve provenance** (`Run.input_sha256`, `executable_path`, `executable_id`, `version`, `summary()`,
   `display_path`, `_capture`, `run_msolve(elim_drl=)`, the CLI `version` subcommand and the `msolve:` line).
   **ACCEPTED, after one fix (Errors 2).** The memo is keyed by (real path, inode, size, mtime_ns): one probe per
   binary file per process (three runs and four reads: one `-V` and one `-h`); a binary replaced by `mv` or rewritten
   in place gives `version` None for the old runs and the new build for a new run; a symbolic link is resolved
   (`review/ref_prov.py`). The lint path now hashes and lints the same bytes (equivalent to `lint_file`, which opens
   with `newline=""`); without lint the file is hashed separately. `elim_drl` is refused for 0.11.0, without `elim`
   and outside {0, 1, 2} (tests). The probe is bounded (20 s, 1 MB, process-group kill; tests with a spinning and a
   flooding stub).

4. **P4 `-P 1` parametrisations** (`Answer.raw`, `Answer.parametrization()`, `Parametrization`, `coordinates()`,
   `Orbit`, `galois_orbits`, the nested-output reader). **ACCEPTED (exact for msolve 0.11.0 on the systems tested),
   after one small fix (Errors 4).** The sign x_i = -v_i(theta)/(c_i den(theta)), the reordering and the added
   variable `A` are handled: my own check (`review/ref_param.py`) substitutes the points into the equations with my
   own evaluation, independent of `galois_orbits`, on five systems: in characteristic 65521 every rational root of w,
   in characteristic 0 every complex root of w at 50 digits (residuals below 1e-48): added `A` with three input
   variables, reordering (`['y', 'x']`), a generic system, an input variable named `A` (`['x', 'A', 'A']`), a system
   where only an added form separates. The flipped sign fails the lane's substitution test. Reading of the printed
   linear form: it is the added linear equation lf . (x, A) = 0, which explains theta = A = -(lf_1 x_1 + ...)/lf_n
   (the lane's "unexplained" convention, `result.md` Sec. 7). The reader is strict (separators, brackets, counts,
   degrees); truncated or malformed outputs raise NoAnswerError (canned and live tests). `Orbit.multiplicity` is 1 in
   characteristic p (w is squarefree); multiplicities show only as `degree > n_points`, as documented.

5. **P5 pins and `qslib.lanes`**. **ACCEPTED.** README prefixes = file hashes = test pins for all seven engines; each
   engine loads through `lanes.load(path, sha256=prefix)` from another working directory; a wrong prefix is refused
   (LaneHashError); a file edited after its import in the process is refused (`review/ref_lanes.py`, lane's tests).
   Caveat (README, minor): `lanes.load` hashes the file it imports, not its imports, and a file that imports another
   engine through `sys.path` gets its own instance: loading `m40_engine.py` and `m56_qmodel.py` gives two
   `m40_engine` modules (`Model` classes differ). The importer count of `m40_point.py` was 13 files in 4 places; it is
   31 in 5 (M40 10, M70 13, M73 5, M63 2, R10 1): corrected in the README. The facts the table cites exist and say
   what the table says.

6. **F1-F3 and the exit status (item 7)**. **ACCEPTED.** No `KNOWLEDGE.md` pointer is left in `qslib/`; K19, K26,
   K29 and K38 are in `knowledge/methods.md`. Suite time measured as stated. `python -m qslib.engines.axis` exits 3
   when no condition is left: no script in the repository runs that command line (the library function `lin_elim` is
   used by M41, unchanged). README corrections of mine: Errors 5.

7. **The gen_solve patch** (`swarm/M90/gen_solve.patch`). **ACCEPTED; deploy it with or after the qslib commit.**
   Checked with `git apply` on fresh copies, not with the lane's applier (`review/ref_patch.py`): it applies cleanly;
   the patched `test_cluster_driver.py` passes (8) against the patched driver when the copy's qslib is imported; the
   trap is real: the same test with the repository's qslib first runs the unpatched driver and fails (loudly);
   `usage()` now prints the whole comment block. Header with the working-tree qslib: `... msolve 0.11.0
   /usr/bin/msolve`, parsed by `cluster_out.parse_gen_solve` (host, end line, target, no notes). With HEAD's qslib
   (the wrong order) the header reads `msolve usage: python -m qslib.msolve [-h] {lint,answer,run} ...`: harmless for
   the job, wrong as provenance. So: the qslib commit first (or in the same commit). On timing: `rules/CLUSTER.md`
   says git replaces a file (new inode), which running bash processes do not see, so a `git pull` on the cluster is
   safe for running jobs; only an in-place edit is not. The brief's wait for M61's 30237132 is therefore stricter
   than needed, provided the patch reaches the cluster only through git. Note that the qslib commit alone already
   changes running gen_solve jobs after a pull: each later target's block gains the `msolve:` line and two short
   msolve probes (bounded); `cluster_out.py` ignores the line (read; its 21 tests pass).

8. **Backward compatibility of `qslib.msolve`**. **ACCEPTED.** Consumers grepped (213 Python and shell files outside
   `qslib/` reference qslib): no file constructs `Run` or `Answer`, uses `dataclasses.asdict` / `astuple` / `replace` on
   them or calls `msolve_version`; `Run` gained three trailing fields with defaults and a property; `Answer.raw` is
   `compare=False` (equality and hash unchanged); `run_msolve` gained a keyword; the `run` block gained one line, and
   the only parsers of that block are `gen_solve.sh` (`^   answer:`) and `cluster_out.py` (ignores unknown lines).
   `msolve_version` returns the same values (stdout and stderr now merged, bounded). Cost per run: a PATH lookup and a
   stat; the probe is lazy.

9. **The test suite**. **ACCEPTED.** The new tests test failure modes, not only the happy path: fault injection for
   every fail-closed condition of P1, planted faults for every failure reason of P2, stubs for master and replaced
   binaries in P3, truncated / malformed / flipped-sign outputs in P4, wrong and changed hashes in P5. Gaps found by
   this review, now covered by tests: identifiers that shadow ring variables (Errors 1), a symlinked `$HOME` (Errors
   2), an empty `check` (Errors 4). Not covered (Errors 3): Singular warnings hidden by `--no-warn`.

**The qslib diff can be committed as it stands now in the working tree, with the referee's fixes** (list below). The
lane's version should not be committed without the fix of Errors 1.

## Errors and overstatements

1. **`check_basis`, `ideal`, `from_msolve_input` misread variables named like the script's identifiers, silently**
   (`qslib/singular.py`, lane's `check_basis` l. 461-471, `ideal` l. 395-399, `from_msolve_input` l. 402-413). In
   Singular `ideal G = <generators>;` declares G before the right-hand side is read, so a ring variable G in it (or in a
   later ideal) is read as the new, empty ideal. With variables x, G the lane's `check_basis(["x"], ["x", "G"])` gave
   `holds` True for (x) = (x, G); the same with F; `from_msolve_input` on a file with variables I, x gave the ideal (-1,
   x - 2), i.e. the unit ideal, with `run.ok` True (`review/ref_log.txt`, section "before the fix"; reproduced on the
   lane's code). Fixed: `check_basis` names everything `QSLIB_...` (and refuses such variable names); `ideal()` refuses
   a name that occurs as a variable of its generators; `ring()` refuses a ring name that is a variable;
   `from_msolve_input` refuses an `ideal_name` among the file's variables. Test
   `test_variables_named_like_the_scripts_identifiers`. Past lanes are not affected: M83's and M85's (G'1)-(G'3) scripts
   use G, G0, G2, Gq, J, N, S, L1, L2, L1s, zgval, r, r1, r2 and their variables are Q, U, Up, V, Vp, R, W, Z, T, zg, t,
   m, n, mp, a2, a3, sig (checked).
2. **`display_path` printed a resolved path under a symbolic-link `$HOME` in full** (`qslib/msolve.py`, lane's l.
   1196-1202). `executable_path` is `realpath`ed, `display_path` compared it with `$HOME` only: with `$HOME` a link
   the header and `Run.summary()` showed the real home path, which on a cluster contains the user name
   (`review/ref_prov.py`). Whether the cluster's home is a link could not be checked (ssh did not answer);
   `cluster_out.py` would strip home paths anyway, but lanes copy logs by other means too. Fixed: the resolved home is
   tried as well; test added.
3. **`singular.run` cannot see two warnings that change a script's meaning** (`qslib/singular.py` l. 214, `--no-warn`;
   not fixed). `ring r = 65520, (x), dp;` computes mod 32003 with `ok` True (Singular's warning "65520 is invalid as
   characteristic of the ground field. 32003 is used" is hidden), and `reduce` modulo an ideal without the
   standard-basis attribute is no normal form (`ok` True; a zero remainder still proves membership, a non-zero one
   proves nothing) (`review/ref_run.py`). `ring()` refuses non-primes, so the library's own scripts are safe; a
   hand-written script is not. Documented in the README; a fix (drop `--no-warn`, add the two texts to FATAL, a test)
   is I74.
4. **`galois_orbits(par, check=[])` reported `verified` True with nothing checked** (`qslib/msolve.py` l. 1090).
   Fixed: `verified` stays None when there is no polynomial; test line added.
5. **README** (`qslib/README.md`): the example `run_msolve(..., executable="~/opt/msolve-master-v3/bin/msolve")`
   cannot work (neither `shutil.which` nor `subprocess` expands `~`; with `elim_drl` it raises "not a runnable
   msolve"): now `os.path.expanduser(...)`. The `m40_point.py` importer count (verdict 5). The `qslib.singular`
   section did not say that `params` means the field Q(params), nor name the pitfalls of Errors 1 and 3: added.
6. Overstatement in the brief, not the lane: "do not edit gen_solve.sh in place: running cluster jobs read it lazily"
   is right for an edit on the cluster, but a deployment through `git pull` replaces the file (verdict 7).

## Fixes made by the referee

All in the working tree, listed in `swarm/M90/review/referee_fixes.diff` (lane version -> now):
- `qslib/singular.py`: `check_basis` with `QSLIB_` identifiers and a refusal of `QSLIB_` names; `ideal()` refuses a
  name that is a variable of its generators; `ring()` refuses a ring name that is a variable or parameter;
  `from_msolve_input` refuses an `ideal_name` among the variables; `check_basis` docstring: the field Q(params).
- `qslib/msolve.py`: `display_path` also hides the resolved home; `galois_orbits`: `verified` None for an empty
  `check`.
- `qslib/README.md`: the `expanduser` example; the `m40_point.py` count; the Q(params) and pitfall sentences in
  "Usage: `qslib.singular`"; its first line.
- Tests: `test_singular.py::test_variables_named_like_the_scripts_identifiers` (new);
  `test_msolve_live.py::test_display_path_hides_the_home_directory` (a symlinked `$HOME`) and one line in
  `test_rational_points_and_a_quadratic_orbit` (`check=[]`).

## Graph changes

- New tool fact **2a76debd "qslib.singular"** (group Checkers, status proved): one evidence entry, exact, ACCEPTED
  (verdict 1), depends on Singular [8940ea6a].
- **8940ea6a "Singular"**: body points to `qslib.singular` [2a76debd] and the new pitfalls (K31); `updated`.
- **cf2727dc "msolve"**: body adds K81 (build and binary: `Run.summary()`, `python -m qslib.msolve version`) and K85
  (`-P 1` answers); `updated`.
- `swarm/sw facts check`: 0 errors, 1 warning (the known one on 0e3b3ff8). Note for the orchestrator: the fact cites
  `qslib/singular.py` and `qslib/tests/test_singular.py`, which are untracked until the qslib diff is committed.

## Knowledge changes

- **K31** (`methods.md`, Local tool pitfalls) rewritten: run Singular through `qslib.singular.run`; the silent traps
  of Errors 1 and 3 (an identifier that shadows a ring variable; an invalid characteristic replaced by 32003 under
  `--no-warn`); index line rewritten.
- **K40** (A shared library is a common-mode failure) rewritten: `qslib.singular` is part of the common mode; referees
  may run Singular through `qslib.singular.run` (the user, 24 Nov) but write their polynomial text and check with
  their own code; index line.
- **K81** (msolve master) rewritten: how the build is recorded now (`Run.summary()`, the CLI, gen_solve's header after
  the patch) and `run_msolve(elim_drl=0)`.
- **K85** (new, `methods.md`): msolve's `-P 1` parametrisations: the sign, reordered variables, the added variable
  `A`, the radical; read them with `Answer.parametrization()` and `galois_orbits(check=)`. Index line; next free K86.
- `INDEX.md` tool pitfalls: the Singular bullet (shadowing, invalid characteristic) and the msolve bullet (`-P 1`).
- `review_log.md`: section "Review of M90". `attempts.md`: nothing (no open statement).

## Ideas and unexplained observations

Added to `rounds/R11/IDEAS.md` ("Tools and infrastructure"):
- I72: `cluster_out.py` reads the per-target `msolve: <build> <binary>` line into the OUT row (M90 `result.md` Sec.
  7; about 20 min).
- I73: M86 and later lanes move their copies of M85's `frecon.py` (G'1-G'3, CRT, `ratrec`, prime lists) to
  `singular.check_basis` and `exact.reconstruct` (M90 `result.md` Sec. 5, 7; about 1 h); P7 shrinks to the chart
  transforms.
- I74: `singular.run` fails on the warnings that change a script's meaning (Errors 3; 15 min and a test).
Not added: the lane's "unexplained" sign of the added variable (explained in verdict 4); the lane rule O1 (exit 3
without an answer) is already in `rules/COMMON.md`, Setup.

## Open ends

- Orchestrator: commit the qslib diff (with the referee's fixes) together with this review's files; then apply
  `git apply swarm/M90/gen_solve.patch` (in the same commit or later, never before), commit, and deploy on the
  cluster by `git pull` only. Optionally update `rules/COMMON.md` (suite "about 3 min"; Singular through
  `qslib.singular.run`).
- The cluster's `$HOME`: check once whether it is a symbolic link (`cd ~ && pwd -P`); the fix covers it either way.
- Tool facts for `qslib.msolve` (the runner and the `-P 1` reader) and `qslib.exact.reconstruct` do not exist; the
  referee of the first decisive result that rests on them should add them.
- `swarm/M90/scratch/` (git-ignored) holds an old qslib copy; it can be deleted.
