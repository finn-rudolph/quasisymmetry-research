Last updated 2026-11-25 09:21 by M91 (Claude Opus 5.5)

# M91 cluster requests

## SUITE: the master suite on the three cluster builds (one job per CPU type)

**Before submitting:** commit and pull M91's uncommitted diff (the referee reviews it first, or the orchestrator
decides to run it before the review): `qslib/msolve.py`, `qslib/msolve_suite.py`, `qslib/data/msolve_suite/`,
`qslib/tests/msolve_cases.py`, `qslib/msolve_passes.jsonl` (the workstation's pass), `qslib/README.md`, and the job script
`swarm/M91/cluster/suite_job.sh`. The driver edits (`swarm/ORCH/cluster/*`, `swarm/M84/cluster/*`,
`qslib/cluster/gen_solve.sh`) are not needed by this request (it names both binaries explicitly); with them committed,
`shell_job.sbatch` prints "msolve: none admitted on this node" until these passes are in the registry, which is
expected.

What: `python -m qslib.msolve suite` with the node's 0.11.0 build as reference and the node's master build under
test (~/opt/msolve-{0.11.0,master}-<cpu>/bin/msolve), on a node of each CPU type, so that each master build is
exercised on the CPU it is built for. The job refuses (exit 2, "WRONG NODE TYPE") if it lands on another type.

Commands (from the root of the orchestrator's checkout; one job each; pin the node type, e.g. with --nodelist on a
node of that type, or --constraint if the partition has CPU features; nodes seen so far: v3 = node1922 (EPYC 7513),
node1375-node1398 (Xeon Gold 6230); spr = node5001 (Xeon Platinum 8580), node4504, node3600 (8562Y+), node5203
(Xeon 6767P); znver4 = EPYC 9xx4 (Genoa/Bergamo) compute nodes, none used by us yet: `sinfo -N -o '%N %f'` or
`scontrol show node | grep -i epyc` to find one):

    for T in v3 spr znver4; do
      sbatch -p mit_preemptable -c 4 --mem=16G -t 01:00:00 -J M91-suite-$T -o ../out/M91/suite_$T.slurm.out \
        --nodelist=<a node of type $T> \
        swarm/ORCH/cluster/shell_job.sbatch M91 "bash swarm/M91/cluster/suite_job.sh $T ../out/M91"
    done

Resources: 4 cores, 16 GB, 1 h each. On the workstation the suite took 65-72 s on 4 cores; its msolve runs are
capped per case and together held under 1.5 GB by its scheduler (`--mem-mb`, default 1500; largest single peak
183 MB); the Python process adds about 150 MB. 16 GB is ample; 4 GB would do.
Priority: high (until the passes are in the registry, master runs on the cluster are refused by the new
tooling once it is committed).

Expected answer and meaning:
- `RESULT: PASS` and a line `suite_job: registry line:` followed by one JSON line (also in
  `../out/M91/passes_<T>.jsonl`): the build of type T passed. **Copy that JSON line, unchanged, into
  `qslib/msolve_passes.jsonl`** (append; one line per build; it holds `~` paths and the node name only) and commit
  it: from then on qslib and the drivers run that build by default on nodes of type T. Also copy the slurm log
  (stripped, `cluster_out.py`) to `rounds/R11/cluster_out/M91_SUITE/` for the pass table.
- `RESULT: FAIL` (exit 1): the master build of type T disagrees with 0.11.0 or with a known answer on the cases the
  `FAIL` lines name. That is the lane's main finding: do not add any line to the registry; resume M91 with the log
  (it isolates the smallest failing input). The per-run log `../out/M91/suite_runs_<T>.jsonl` (one JSON line per
  msolve run, a few hundred KB) is useful then: copy it too.
- exit 2 "WRONG NODE TYPE": resubmit on a node of type T. exit 3: a binary is missing or cannot run on the node
  (e.g. the znver4 build on a node without AVX-512): report it.
