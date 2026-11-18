Last updated 2026-11-18 12:38 by the orchestrator (Claude Opus 5.5)

# M39: the shared library `qslib` (round 8) — DRAFT brief, not launched

You are lane M39 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (in particular K18, K19, K21, K23, K29, K31, K37, K38), and `PRIOR_ART.md` in
this directory.

## Goal

Build a small, essential, well-tested Python library that future lanes import instead of rewriting the same
infrastructure. No new mathematics. The library is a tool; its value is that it is correct, documented and boring.

Why: the de-facto shared code lives in lane directories and is imported by path (`swarm/M16/vj.py` from 65 files,
`X13/model.py`, `M22/line_model.py`, `M36/jetsys.py`, `M25/pjet*.py`); about ten lanes wrote their own msolve writer
(M21, M22, M24, M25, M26, M27, M31, M32, M35) and two input defects (a first coefficient >= 2^31 truncated; a
coefficient not written first) had to be found separately and every input rescanned; about ten lanes wrote their own
stage-L condition generator; module names collide across lanes (`model.py`, `solve.py`, `seeds.py`, `tower.py`,
`vac.py`); cluster drivers are written per lane and have failed in their wrappers (K37). `src/` (rounds 1-2) is
unused since 12 Nov except for the acceptance-test tools named in `PROBLEM_STATEMENT.md`.

## Where to write

Develop the package in `swarm/M39/qslib/` (package `qslib`, tests inside it in `swarm/M39/qslib/tests/`, so that
package and tests move together); your own scratch,
notes and logs in `swarm/M39/` as usual. After the review the orchestrator moves the package to the top-level
`qslib/`; write imports so that this move changes nothing (`import qslib...`, never paths into `swarm/M39`). Do not
edit anything outside `swarm/M39/` (not `src/`, `rules/`, other lanes, `swarm/sw`): list such follow-up changes in
`result.md` for the orchestrator.

## Policy (also the first section of `qslib/README.md`)

- Small and essential: only what at least two future lanes will plainly need, or what prevents a known class of
  silent error. When unsure, leave it out and list it in `result.md` as a candidate.
- Every public function has a docstring and at least one test; the whole test suite runs in a few minutes on two
  cores under 3 GB with pytest: `swarm/sw run M39 -m pytest -q swarm/M39/qslib/tests` (during development put
  `swarm/M39` on the path, e.g. a `conftest.py` in `swarm/M39/`, so that `import qslib` resolves there; after the
  move the command is `pytest qslib/tests`).
- Dependencies: only those pinned in `pyproject.toml` (`uv.lock`; numpy, scipy, sympy, mpmath, python-flint, jax,
  matplotlib, pytest); a new one needs the orchestrator (ask, with the reason); heavy ones (jax) imported
  lazily inside the function that needs them.
- Stable, explicit interfaces; no global state; no printing in library functions; deterministic.

## Scope, in this order (deliver 1-4 before 5)

1. **`qslib.msolve`**: (a) a writer for msolve input files from python-flint or sympy polynomials: coefficients
   reduced mod p (char p) or cleared to integers (char 0), each coefficient written FIRST in its monomial, no
   parentheses, guards (`g*t - 1`) and Rabinowitsch targets (`target*t - 1`) as options, appended equations; it
   re-parses its own output and compares. (b) A linter for existing `.ms` files that flags every known pitfall
   (`rules/LANE.md`, "msolve and Gröbner bases"); run it over the 473 tracked `.ms` files and report (start from
   `swarm/M31/scan_ms.py`). (c) A runner (threads, `-m`, timeout) and an answer parser that distinguishes unit ideal,
   a basis, and NO answer (crash, timeout, empty file); no answer must never look like an answer.
2. **`qslib.acceptance`**: the acceptance tests of `PROBLEM_STATEMENT.md` ("Testing a candidate") ported from
   `src/qsdiag.py` and `System.killing_defect` in `src/pjets.py`, with tests on known fields (the templates
   `src/test_*.py`: a non-QS exact equilibrium must fail, an axisymmetric or helical QS field must pass the QS test and
   fail the no-symmetry test). After this, `src/` can be removed (by the orchestrator).
3. **A generic cluster driver** `qslib/cluster/gen_solve.sh` (run by the orchestrator through `shell_job.sbatch`):
   run a generator command, then msolve on each listed target file with timeout, threads and `-m`; print per target
   the answer head, time, peak memory and exit status; exit NON-ZERO if any target has no answer (so that Slurm's
   `afternotok` fires; today's drivers exit 0 after an internal timeout). Test it locally on tiny inputs; it must
   need no lane-specific code.
4. **`qslib.exact`**: only the helpers that 1-3 and 5 need (rational parsing, reduction mod p, rational
   reconstruction, sympy <-> flint conversion), each tested.
5. **Reference jet engines with a regression suite.** Choose, by reading and testing, at most two existing engines
   to adopt as reference: one for the stellarator-symmetric line / axis crossing (candidates: M31 `qexp.py`, M27
   `ax9_post.py` / `m27lib.py`, M35 `ax1.py` / `pcross.py`, which also covers pressure and was checked against
   Cartesian residuals through level 10 by M35's referee), one for jets at generic points of U (candidates: M36
   `jetsys.py`, used by M37 and M38; M16 `vj.py`). Copy with minimal changes (no rewrite), give them a documented
   interface, and a regression suite of KNOWN results that runs in minutes, for example: the stage-9 (AX)(i) count at
   a fixed slice (536 complex solutions, 535 on h = s; M31, M32), small `[1]` slices of (AX), (AX0), (AX_p) from
   `rounds/R1-R7/JOBS.md` / lanes' `result.md`, M18's stellarator-symmetric stage-10 jets as zeros, X3's certified
   stage-9 jet, M35's Cartesian residual check (`swarm/M35/v3_cartesian.py`, `swarm/M35/review_checks/cart8.py`;
   KNOWLEDGE K38). Justify the choice in `result.md`. A second, independent engine stays the rule for decisive claims
   (`rules/COMMON.md`, Standards): the library does not replace it, it makes the check cheap.
6. **`qslib/README.md`**: purpose and policy, a one-screen usage example per module, the msolve format pitfalls (the
   list that will then be removed from `rules/LANE.md`), how to run the tests (pytest), how to add to the library, and that
   dependencies come from `pyproject.toml` / `uv.lock` only.

Not wanted: new mathematics; refactoring old lanes to use the library; a packaging setup; anything for the cluster
beyond item 3; a catalogue of everything that exists.

## Deliverable and stop criterion

`swarm/M39/qslib/` with all tests passing, `README.md`, and `swarm/M39/result.md`: what is in (per module: purpose,
tests, what it was checked against), the linter's report on the 473 inputs, the engine choice with reasons, candidates
left out, and the follow-ups for the orchestrator (move to `qslib/`, remove `src/`, shorten `rules/LANE.md`'s msolve
section to a pointer, update `PROBLEM_STATEMENT.md`'s tool paths, test the driver on the cluster). Stop when items 1-4
and 6 are done and tested and item 5 is done or explicitly cut back (say how far it got), or when your context is
nearly used up.

## Practical

Model: Fable, effort max (Opus max as fallback). Cores 0-3. Memory cap 3 GB per run (`swarm/sw run`). msolve and
Singular are installed locally; keep test inputs tiny.
