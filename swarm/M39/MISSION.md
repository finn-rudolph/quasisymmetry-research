Last updated 2026-11-18 13:12 by the orchestrator (Claude Opus 5.5)

# M39: the shared library `qslib` (round 8) — brief, revised after the prior-art check, not launched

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
  cores under 3 GB with pytest: `MALLOC_ARENA_MAX=2 swarm/sw run M39 -m pytest -q swarm/M39/qslib/tests` (JAX
  crashes intermittently under 3 GiB on 4 cores without it; keep JAX tests on small samples; during development put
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
   re-parses its own output and compares. (b) A linter for existing `.ms` files: a WHITELIST grammar (term =
   [sign] integer [* var[^int]]..., declared variables only, integers only in char p, no empty list), not a list of
   known bad patterns; the silent misreadings are in `rules/LANE.md` ("msolve and Gröbner bases") and
   `PRIOR_ART.md` (finding 1). Run it over the 473 tracked `.ms` files; it must flag the X13 and X28 files of
   `PRIOR_ART.md` finding 2 (and say what else). (c) A runner that sets `OMP_NUM_THREADS` for the child, always uses a
   timeout and records the inherited memory limit, and an answer parser that knows the msolve mode (`-g 1` leading
   ideal, the cluster default; `-g 2`; solve mode; `-P`; `-e`) and returns unit / basis / NO ANSWER (crash, spin
   killed by the timeout, empty file, empty input); no answer must never look like an answer.
2. **`qslib.acceptance`**: the acceptance tests of `PROBLEM_STATEMENT.md` ("Testing a candidate"): port `src/qsdiag.py`
   (it works as is). For "no Euclidean symmetry", `System.killing_defect` in `src/pjets.py` acts only on jets in its own
   layout and nothing converts a closed-form candidate into one: implement instead a pointwise test on the closed form
   (Lie derivative of B and psi under k = a + w x (x - x0), linear in (a, w); SVD over sample points; closed forms are
   not truncated, so KNOWLEDGE K26 does not apply). Tests on known fields: `src/helical.py` (screw: defect about 0), a
   Solov'ev field (rotation), Landreman's family 1 (non-zero defect; QS residual not small). After this `src/` can be
   removed (by the orchestrator; round-1 scripts that import it then stop working, git keeps them).
3. **A generic cluster driver** `qslib/cluster/gen_solve.sh` (run by the orchestrator through `shell_job.sbatch`):
   run a generator command, then msolve on each listed target file with timeout, threads and `-m`; print per target
   the answer head, time, peak memory and exit status; exit NON-ZERO if any target has no answer (so that Slurm's
   `afternotok` fires; today's drivers exit 0 after an internal timeout). Test it locally on tiny inputs; it must
   need no lane-specific code.
4. **`qslib.exact`**: only the helpers that 1-3 and 5 need (rational parsing, reduction mod p, rational
   reconstruction, sympy <-> flint conversion), each tested.
5. **Reference jet engines with a regression suite** (the item most likely to eat the lane: start it only after 1-4
   and 6). Reference engines: M35 `pline` / `pcross` / `ax1` for the line and the axis crossing (vacuum and
   pressure; no division by g0; Cartesian-checked through level 10) and M36 `jetsys` for generic points of U (numpy
   only); M31 `qexp` only as the cross-check (it divides by g0). Copy with minimal changes, make intra-package imports
   relative (a lane's own module of the same name must not replace the library's), no disk caches, one subprocess per
   flint-heavy test. Regression data (copy the small files, 50-95 KB, into `qslib/tests/data`): the stage-9 (AX)(i)
   ideal has degree (vdim mod 65521) 536 at the slice (h0, g0, s0) = (4, -9/4, -3/2) and 535 at (1, 6, 1) (M31
   `slices.py` 3-4 s; M35 `ax1.py --vac 1` 21 s; distinct points shown only at (1, 6, 1)); M36's certified stage-9
   jet `runs/real_jet9_a.json` through `jetsys` (0.8 s); X3's and X12's jets through `vj` and `jetsys` as in M38's
   `v2_known_jets.py` (0.4 s); M35's Cartesian check (`swarm/M35/review_checks/cart8.py`, 15 s at level 8; KNOWLEDGE
   K38); small (AX_p) stage-9 slices (25 s). Not in the suite: stage-11 results (generators > 15 min). M18's jets only
   if a converter is cheap. If wrapping cannot be done cleanly within about an hour, cut item 5 back to a regression
   suite that imports the lane modules by path, and say so. Justify the choices in `result.md`. A second, independent engine stays the rule for decisive claims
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

Model: Fable, effort max (Opus max as fallback). Cores 0-3. Memory cap 3 GB per run (`swarm/sw run`; `SW_MEM_GB=4`
for JAX tests if `MALLOC_ARENA_MAX=2` is not enough). msolve and Singular are installed locally; keep test inputs
tiny; run msolve only with a timeout (see `rules/LANE.md`).

First hour (from `PRIOR_ART.md`): (a) the whitelist linter over the 473 files flags exactly the X13 / X28 files of
finding 2 among the defects of that kind; (b) writer round trip on the defect cases of finding 1 (large, rational,
product guard) against Singular `std` at two primes; (c) the runner returns NO ANSWER for a segfault, a spin killed by
the timeout and an empty generator list; (d) both line engines, run unchanged from their directories, give 536 / 535.
