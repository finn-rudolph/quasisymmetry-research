# X227 cluster handoff

## End tests

ORCH requested the deferral at 12:19 EST. Please run the pressure build on the cluster. Use proof revision `be732a73c6b9fa0e4a48f8b399a1a42fbe265faf`. Suggested starting allocation is 8 cores, 64 GB, 4 hours, with the pressure Mathlib cache. This is an estimate. The local interruption was due to shared disk traffic.

For the repository's integrated pressure driver, prepare the input at the repository root and stage it in the usual cluster input directory.

```sh
rev=be732a73c6b9fa0e4a48f8b399a1a42fbe265faf
git archive --format=tar -o "/tmp/ORCH-X227-$rev.tar" "$rev" lean-pressure lean/check.py lean/check.sh lean/check_tests
```

With the archive at `../in/ORCH-X227-$rev.tar`, run this command from the cluster checkout in an ORCH shell job. The driver uses the existing pressure cache and makes its own private tree.

```sh
swarm/ORCH/cluster/pressure_merged.sh X227 be732a73c6b9fa0e4a48f8b399a1a42fbe265faf
```

For targeted diagnosis in a private copy with the same Lean toolchain and packages, the exact commands from that copy's root are below. The first resumes the interrupted targets, the second checks the assigned file including the local fast branch. These are cluster commands only. No new local build was authorized after the stop.

```sh
set -eu
cd lean-pressure
export LEAN_NUM_THREADS=8
lake build QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseEndForceLast
lake build QS.Proofs.TransverseInvTests
./check.sh
awk -F '\t' '$1=="AX" && $3 ~ /^QS\.RankTransverse\.V\.Path\.(zero_bounds|bounded_decay|fast_test|linear_test|lift_test)$/ {print; n++; if ($4 ~ /sorryAx/) bad=1} END {exit (n!=5 || bad)}' .lake/check/axioms.out
```

Please return the check log and the five matching lines of `.lake/check/axioms.out`. On a nonzero exit return the failing target and the first complete Lean error from `.lake/check/build.log` or the relevant incremental log. If the process was stopped, return the last target reached, elapsed time and peak memory. The integrated driver puts the run under `../out/ORCH/checkX227/`. A package PASS permits unrelated open lemmas. Check the five axiom closures separately with the last command above, in the checked package directory. A failure there means the requested declaration is absent or still depends on an open proof.
