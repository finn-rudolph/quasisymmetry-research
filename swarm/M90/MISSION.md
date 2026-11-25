Last updated 2026-11-24 19:15 by the orchestrator (Claude Opus 5.5)

# M90: qslib after round 10 (P1-P5 and F1-F3 of the qslib assessment)

Kind: pipeline lane (library work), with a named deliverable. Model: Opus. The user's go: 24 Nov. No separate
prior-art check: the assessment is the prior art (`rounds/R11/qslib_check/PROPOSALS.md`, `INVENTORY.md`).

## What is wanted

Implement the proposals marked "do now" in `rounds/R11/qslib_check/PROPOSALS.md`, as written there (API sketches,
sources, tests), with the user's decisions:
1. **P1 `qslib.singular`**: a fail-closed Singular runner (no `ulimit -v`; an RSS watchdog and a process-group kill;
   `?` lines and fatal texts make `ok` False), converters (`ring`, `poly`, `from_msolve_input`), `emit`/`values`,
   and `check_basis` ((G'1)-(G'3) in one tested function). Referees may use the runner for running and parsing (the
   user agreed); the mathematics of their checks stays in their own code.
2. **P2 multi-modular reconstruction in `qslib.exact`**: CRT, rational reconstruction, validation at hold-out primes
   that fails closed when a required prime (65521) is dropped or a hold-out disagrees; prime lists; a height profile;
   rational functions from samples if cheap.
3. **P3 msolve provenance**: `Run` records the input's sha256, the resolved binary and `msolve_version`
   ('0.11.0+dev' for master); `Run.summary()`; `run_msolve(..., elim_drl=)` for dev builds only; the CLI prints the
   same. `qslib/cluster/gen_solve.sh`: prepare the header change, but **do not edit gen_solve.sh in place**: running
   cluster jobs read it lazily (M61's 30237132 until ~11-25 16:45, possibly others). Write the change as a patch file
   `swarm/M90/gen_solve.patch`; the orchestrator applies it when no job runs gen_solve.sh. `swarm/ORCH/cluster_out.py`
   must still parse the header (its tests).
4. **P4 `-P 1` parametrisations**: `answer.parametrization()`, `par.coordinates()` with msolve's sign pinned by a
   test, `msolve.galois_orbits(par, check=polys)`.
5. **P5 pin the lane engines where they are** (the user: pin, not copy): the README section "Engines outside the
   library" and `tests/test_lane_engines.py` (sha256 per file, skipped where missing); the optional
   `qslib.lanes.load(path, sha256=)` if it stays small.
6. **F1-F3**: the small fixes of PROPOSALS.md (outdated pointers, README gaps: reading `-P` answers, master's
   `--elim-drl`, the engines outside the library; the suite's run time).
7. **No-answer exit status in qslib's own entry points**: CLIs and drivers in qslib that end without an answer exit
   non-zero (the assessment found lane scripts exiting 0 after "no answer"; a rule for lanes is the user's decision,
   not yours).

Do not do the "do when needed" proposals (P6-P10) or anything in Sec. 3 ("don't") of PROPOSALS.md.

## Constraints

- **Special rule for this lane:** you may write in `qslib/` (new modules, tests, README) besides `swarm/M90/`. Keep
  every existing public API backward compatible (new fields get defaults); `qslib.msolve` is used by 112 files.
  `swarm/sw sync` commits only `swarm/M90/`: leave the `qslib/` changes uncommitted; the referee reviews the diff
  and the orchestrator commits it. Do not touch lanes' directories, `rules/`, `rounds/`, `knowledge/`.
- The full test suite must pass at the end: `MALLOC_ARENA_MAX=2 swarm/sw run M90 -m pytest -q qslib/tests` (about
  3 min), plus `swarm/ORCH/test_cluster_out.py` if P3 touches what it parses. New code has tests as PROPOSALS.md
  lists them.
- Cores 12-15. No cluster jobs are expected; if one helps, request it (`rules/LANE.md`, Cluster requests).

## Result

`swarm/M90/result.md`: what was added or changed (module, function, file), the tests and their run time, the
gen_solve patch, what was left out and why, and the migration hints for lanes (which old helper each new function
replaces). Usual rules for result.md (`rules/LANE.md` item 7).
