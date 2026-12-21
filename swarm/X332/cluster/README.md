# splits

Use branch X332 at the full revision in the REQ row. Stage its
`git archive <rev> lean-pressure` as `../in/ORCH-X332-<rev>.tar` and its
`swarm/X332/cluster/build.sh` as `../in/ORCH-X332-build-<rev>.sh`.
Run from the cluster checkout with 2 cores, 24 GiB, 45 minutes on mit_preemptable
or mit_normal. Replace both placeholders with the full commit hash.

```sh
bash ../in/ORCH-X332-build-<rev>.sh <rev>
```

The workstation check is `bash swarm/X332/cluster/build.sh --small`. The
cluster job also builds each split in dependency order and both old roots
25 and 26, with Mathlib and project oleans from build 33884030. The
workstation lacks 158 modules under Spin alone. Only a few minutes of
rebuilt modules are expected on the cluster. Log paths are under
`../out/X332/splits/run-<rev>/`. Return stdout including individual times,
peaks and the axioms. On failure also return the failing X332-*.log and
X332-axioms.log if present. A pass verifies the moves and the old use
of the generalized field exchange. A failure identifies imports or
proofs to repair before integration. No clean build.
