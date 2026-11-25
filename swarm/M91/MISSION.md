Last updated 2026-11-25 08:23 by the orchestrator (Claude Opus 5.5)

# M91: the msolve master suite (master against 0.11.0 on systems with known answers)

Library lane. Kind: **target lane**. Model: Opus, effort xhigh. Cores 16-19. No prior-art check (the user): the prior
art is K81, K39, `swarm/M84/` (its comparison runs and `pitfalls_master.py`) and `qslib/README.md`.

## Why

The user's policy (`rules/CLUSTER.md`, "Master is trusted like 0.11.0"): answers of msolve master (commit 0ae16f24)
change facts without a 0.11.0 cross-check, for every build that has passed a **master suite**, run per build (each CPU
type has its own binary), and rerun on any rebuild. This lane writes that suite. Master is 4-6x faster on our inputs
(K81) and ran the same F4 computation as 0.11.0 in every comparison so far (two lines, the (ii-a) chart AN plane at two
primes; `make check` 97/97 on the three cluster builds). The suite is what stands between us and a silent master bug.

## What is wanted

1. **A suite that runs in a few minutes on this workstation** (the user's requirement; aim for under 5 minutes on 4
   cores, both builds together), callable on any binary pair, e.g. `python -m qslib.msolve suite --ref <0.11.0 exe>
   --test <master exe>` plus a pytest wrapper that is skipped when no master binary is found. It exits non-zero on
   any disagreement and prints a short pass table (build, binary path and sha256, CPU model, cases, times).
2. **Cases.** Our own systems with known answers first, then generated ones:
   - **Non-units matter most.** For this project the dangerous bug is a false `[1]` (it would exclude jets wrongly);
     a suite of known units alone would pass a build that answers `[1]` too eagerly. Include known non-units with
     known dimension and degree / vdim: e.g. M61's controls (`swarm/M61/result.md` items 2-3: vdim 338, 5408 = 16 x
     338, 1124, 2248, ...; logs in `swarm/M61/runs/`), systems with a **planted** solution (built so that a known point
     is a zero), positive-dimensional ideals.
   - Known units from our pipeline, small enough for seconds: point specialisations of the plane charts (M61's
     `--at` point runs, `runs/pts61_65521.txt`), small lines, stage-9 / stage-10 systems at rational points.
   - Random dense systems mod p (known Bezout number) and random systems with planted points: cheap, many cases.
   - Inputs in the forms our generators write, including Kummer-weighted ones and an inverse variable (`zt`).
3. **What to compare.** Not only UNIT / not UNIT: the whole **reduced Groebner basis** (unique for a fixed order;
   normalise and compare exactly), and dimension / degree / vdim where the answer is not a unit. Where an output is not
   canonical (e.g. `-g 1`, `-P 1` parametrisations), compare what is (leading monomials, the eliminant up to scaling,
   the solution count), and say so in the table.
4. **Options we use**: `-g 2` and `-g 1`; the pair cap `-m` (e.g. 300); `-l 2` and `-l 44`; `-t 1` and several threads,
   and the same run twice (determinism); `-e` with `--elim-drl 0` (0.11.0's computation) and master's default;
   `-P 1`; primes 65521, 65519, 32003, and one small and one large-ish prime if cheap.
5. **The parser**: pin the master column of the format-pitfall table (`qslib/README.md`, "msolve format pitfalls";
   K39: "one run, not pinned by a test") so a rebuild that reads inputs differently is caught.
6. **Builds.**
   - Workstation: master is not built here (only 0.11.0, `/usr/bin/msolve`). Build commit 0ae16f24 from
     github.com/algebraic-solving/msolve into `~/opt/msolve-master-ws` (the cluster recipe and its flags:
     `swarm/M84/cluster/build_master.sh`; here `-march=native`; record the CPU model). The system has no gmp / mpfr /
     flint headers were missing; the user has installed them and autotools.
   - Cluster: the three master builds `~/opt/msolve-master-{v3,spr,znver4}` next to `~/opt/msolve-0.11.0-*`. Write one
     cluster request that runs the suite once on each CPU type (node type pinned so that each build is exercised;
     the driver picks the build per CPU, see `swarm/ORCH/cluster/shell_job.sbatch` and `swarm/M84/cluster/with_master.sh`),
     small jobs (4 cores, 16G, under an hour). K81 never ran on znver4 nodes.
7. **The pass table** for the workstation build and the three cluster builds, in `result.md`, with what the suite
   cannot detect (scale: the code paths of 100+ GB runs; the policy keeps a second prime for decisive steps).

8. **Master as the tooling's default, fail-closed on the suite** (scope added after launch; the user: master is the
   build for every run, and the tooling, not a rule, enforces it; `rules/CLUSTER.md`):
   - the suite records a pass per binary (sha256, build, CPU model, commit, date) in a small registry in qslib;
   - `qslib.msolve` resolves the master build of the machine by default and refuses a master binary without a pass,
     with an error that says how to run the suite; 0.11.0 stays available explicitly as the reference;
   - the drivers that pick a build (`qslib/cluster/gen_solve.sh`, `swarm/ORCH/cluster/*` that call msolve,
     `swarm/M84/cluster/msolve_ckpt.sbatch`, `with_master.sh`) default to master the same way, provenance lines
     intact. Edit them in the working tree only (uncommitted); queued jobs run some of them on the cluster;
   - one line on whether 0.11's `-S` behaviour (K44, `rules/COMMON.md`) holds for master.
   The toolchain for the local build is installed.

**Stop** when the suite exists, passes or fails on every build with a clear table, and the referee can rerun it in
minutes. If any build disagrees with 0.11.0 on any case, that is the main finding: isolate the smallest failing input
and stop there (do not try to fix msolve).

## Special rules for this lane

- You may write in `qslib/` (a module or CLI subcommand for the suite, tests, small data files, README section),
  `swarm/ORCH/cluster/` and `swarm/M84/cluster/` (item 8) besides `swarm/M91/`. `swarm/sw sync` commits only `swarm/M91/`: leave the `qslib/` changes uncommitted; the
  referee reviews the diff and the orchestrator commits. Do not touch other lanes' directories, `rules/`, `rounds/`,
  `knowledge/`. Data files small (well under 2 MB in total).
- The full qslib test suite must still pass at the end: `MALLOC_ARENA_MAX=2 swarm/sw run M91 -m pytest -q qslib/tests`
  (about 3 minutes), with the new tests in it.
- Run msolve through `qslib.msolve` (`run_msolve`, provenance in `Run.summary()`); lint every generated input.

## Required reading

`knowledge/INDEX.md`; K81, K39, K40, K85 in `knowledge/methods.md`; `qslib/README.md` (msolve sections, format
pitfalls); `swarm/M84/result.md` and `REVIEW.md` (the comparisons; verdict 4 on the pitfalls); `swarm/M84/pitfalls_master.py`;
`swarm/M90/REVIEW.md` (provenance; Errors 1); `qslib/tests/test_msolve_live.py` (how live tests pin builds).

## Standards and resources

- Cores 16-19 (`taskset -c 16-19`). No time limit; the suite itself must stay fast.
- The cluster is free (`rules/LANE.md`, Cluster requests): write the per-node-type request in
  `swarm/M91/cluster/README.md`, register it with `swarm/sw ask`, and pause for the answers if they are all that is
  left.
