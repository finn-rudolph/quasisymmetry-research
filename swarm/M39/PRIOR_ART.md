Last updated 2026-11-18 13:10 by the prior-art checker of M39 (Claude Opus 5.5)

# M39 prior-art check: the shared library `qslib`

Checks run (cores 16-19, scratch copies; nothing written in the repository except this file): cross-lane import graph;
M31 `slices.py` and M35 `ax1.py --vac 1` at two (AX)(i) slices; M36 `jetsys` on `runs/real_jet9_a.json`; M38
`v2_known_jets.py`; M35's referee check `review_checks/cart8.py`; the three `src/test_*.py`; msolve 0.11.0 on about 25
hand-made inputs; a 60-line strict lint of the 473 tracked `.ms` files.

## Closest earlier attempts

- No earlier library. Shared code grew by path imports: `M16/vj.py` (14 lanes, last M32 and M38), `M19/cart.py` (9),
  `X13/model.py` -> `X29/*_model.py` -> `M22/line_model.py` (M22-M34), `M25/pjet*.py` (via `M27/m27lib.py`),
  `M36/jetsys.py` (M37, M38). `m27lib.py` (msolve write / run with RSS watchdog / parse) was copied verbatim into
  `M32/m32lib.py` (cores changed); the other `*lib.py` (m2lib, m12lib, m15lib, plib, jetlib, ...) are lane-private. The
  55 `TOOL` lines of rounds 1-7 announce scripts, none a library.
- msolve writers: at least 12 (M21, M22, M25, M27/M32, M31 x2, M32 qad/gx1, M35 ax1, X13, X29, X30 ...); one scan
  (`M31/scan_ms.py`, coefficients >= 2^31 only). `m27lib.ms_is_unit('')` and `M31/core_ms.py` ("non-unit / no answer")
  read an empty output as non-unit; `M31/slices.gb_info` returns None correctly.
- Cluster: `ORCH/cluster/msolve_job.sbatch` and `gen_then_solve.sbatch` are already generic (sha256, `time -v`, answer
  head); the 13 `*_job.sh` are per-lane copies of "generate, loop over targets". All exit 0 whatever the answers (K37).
- Acceptance: `src/qsdiag.py` works as is. `System.killing_defect` acts on a jet in pjets' own `PAlg` layout; no
  converter from a closed-form candidate exists, so item 2 is a port plus a new jet extractor, not a copy.

## What is new

Consolidation, a strict linter and a regression suite. Cross-engine checks exist only as one-off scripts (M31
`cmp_m27.py`, M38 `v2_known_jets.py`, M35 `cart8.py`). No new mathematics, as intended.

## Findings that bear on the brief

1. msolve silently misreads more than `rules/LANE.md` lists (rc 0 each time): a rational coefficient in char p
   (`2/3*x-1` read as `2*x-1`); a variable missing from line 1 (`x-1,z-2` over `x,y` gives `[1]`); `x**2`; parentheses
   (`(x-1)*(y-2),x-1` gives `[1]`; `sat*(-12*x)-1` is read as `sat-1`); an empty generator list (rc 0, no output).
2. The strict lint (6 s) finds real defects that `scan_ms.py` missed. X13 `runs/line3_L{9,10}_msolve_p*_slice0*.ms` and
   `fixed2_L8_msolve_p32003_slice0.ms`: rationals in char p; the four `_sat` files also guard as `sat*(-12*k3v0)-1`.
   So X13 `result.md` l. 55-64 ("unit over F_32003, F_32009, F_65521", from `runs/solve_line3_*.txt`) is unsupported
   (not used in STATUS). X28 `runs/circular_parametric_linear{,_reduced}.ms` contain `(w-1)` (never solved). 30 files
   have coefficients >= p (22 >= 2^31, X13/X30, known); 9 declare unused variables (shifts `dim`, not `[1]`).
3. Environment traps. msolve started without `OMP_NUM_THREADS` under `ulimit -v` segfaults at 3-3.5 GiB (empty output
   file, rc 139) and spins at 100 % CPU without end at <= 2.5 GiB, on any input; with `OMP_NUM_THREADS` set (as
   `swarm/sw run` does) it runs at 2 GiB. `swarm/sw run` sets the HARD limit, so `m27lib._nolimit` fails silently.
   JAX under 3 GiB on 4 cores (M39's planned block): 2 of 3 `src/test_*.py` segfault or raise `bad_alloc` (flaky);
   on 2 cores, with `MALLOC_ARENA_MAX=2`, or at 4 GiB they pass. Unconstrained they take 13-74 s, 0.4-1.0 GB RSS.
4. Known results for item 5. (AX)(i) stage 9 reproduced: `slices.py i point 4 -9/4 -3/2` -> degree 536, `point 1 6 1`
   -> 535 (3-4 s, 110 MB); independently, M35 `ax1.py --vac 1 --mode i --L 9` + `msolve -g 2` + degree of the leading
   ideal gives 536 and 535 at the same slices (21 s each). The statement is "degree (vdim, mod 65521) of the stage-9
   ideal": 536 at generic slices, 535 on h0 = s0, lower on 4h0+5g0 = 0, g0 = 2h0, 2h0+s0 = 0 (M31 `theorem.md` Sec. 5);
   that the points are distinct is shown only at (1,6,1) (irreducible eliminant of degree 535). M36 `jetsys` on
   `real_jet9_a.json`: max residual 1.6e-59 over 765 equations (0.8 s); the file's `max_residual 9e-67` is not
   reproducible from its 62 stored digits. M38 `v2_known_jets.py` (0.4 s): X3's and X12's certified centres through
   vj and jetsys, q10 maxima 2244.73059 and 3.3557e-6 (= X13's direct values): a ready cross-engine test, no converter
   to write. `cart8.py 1 9`: ALL OK in 15 s (level 10: 56 s). (AX_p) stage-9 slices: 25 s; stage-11 results need a
   generator of more than 15 min. M18's stage-10 jets are vj `Stage` vectors (`M18/runs/inv_s*_L10*`); jetsys needs
   a converter (the route of M38's script).
5. Path traps. The cluster drivers put only `src` and `swarm/<lane>` on PYTHONPATH (no repo root): `import qslib` fails
   there, as in scripts run from the plain shell. Copied engines keep bare intra-imports (`pjet2`->`pjet`,
   `ax1`->`pcross`->`pline`, `jetlib`->`jetsys`): unless made relative, a lane's own module of that name (first on
   PYTHONPATH) silently replaces the library's. `plib.run_engine` caches pickles in its own `runs/`, keyed by variable
   names only. python-flint mpoly contexts live for the whole process (M31: about 40 MB per slice).

## Expected failure mode

Item 5 eats the lane: engine copies clash with the policy (printing, caches, path constants), need import rewrites,
and each regression datum needs a layout converter (vj / jetsys / PAlg; stage vs level numbering, K29). Item 2 is
underestimated (no jet extractor). Items 1, 3, 4 are small and low-risk; 1(b) pays at once (finding 2).

## Cheapest decisive first test (first hour)

(a) A whitelist lint over the 473 files flags exactly the X13 and X28 files of finding 2 and nothing else of that
kind; (b) writer round trip on the defect cases of finding 1 (big, rational, product guard) against Singular `std`,
two primes; (c) the runner returns NO ANSWER for the segfault, the spin (timeout) and the empty-generator case;
(d) both line engines, run unchanged from their directories, give 536/535 (under a minute). If (d) cannot be wrapped
cleanly in the first hour, cut item 5 to a regression suite that imports the lane modules by path.

## Recommendation

Launch with the changes below.

## Corrections to the brief

1. Item 1(b): add the pitfalls of finding 1; the linter is a whitelist grammar (term = [sign] integer [* var[^int]]...,
   declared variables only, integers only in char p), not a list of known bad patterns; report the files of finding 2.
2. Item 1(c): the parser knows the mode (`-g 1` leading ideal, the cluster default; `-g 2`; solve mode `[-1]:` and
   `[1, n, -1, []]:`; `-P`; `-e`) and returns unit / basis / NO ANSWER; the runner sets `OMP_NUM_THREADS` for the child,
   always uses a timeout, records the inherited `RLIMIT_AS`.
3. Test command: `MALLOC_ARENA_MAX=2 swarm/sw run M39 -m unittest ...` (or `SW_MEM_GB=4`); JAX tests on small samples.
4. Item 2: allow the pointwise no-symmetry test (Lie derivative of B and psi under k = a + w x (x - x0), linear in
   (a, w), SVD over sample points; closed forms are not truncated, so K26 does not apply) in place of porting the jet
   version; test on `src/helical.py` (screw, defect ~ 0), a Solov'ev field (rotation) and Landreman family 1 (non-zero).
5. Item 5: state the counts as in finding 4. Reference engines: M35 `pline`/`pcross`/`ax1` (vacuum and pressure, no
   inverse, so g0 = 0 allowed; Cartesian-checked to level 10) and M36 `jetsys` (numpy only); M31 `qexp` only as the
   cross-check (divides by g0). Use M38's `v2_known_jets.py` for X3/X12; M18's jets optional. Copy the data (50-95 KB)
   into `qslib/tests/data`; relative imports; no disk caches; one subprocess per flint-heavy slice test.
6. Follow-ups for the orchestrator: repo root on PYTHONPATH in `shell_job.sbatch` / `gen_then_solve.sbatch` (and
   `src` out of it and of `swarm/sw`); removing `src/` breaks round-1 scripts (C2-C8, P1, L5, X11; git keeps them); a
   note on X13 `result.md` l. 55-64.
