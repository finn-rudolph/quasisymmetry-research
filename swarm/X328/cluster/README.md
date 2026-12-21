# X328 cluster checks

## jets

Measure the lower jets of 26C. From the X328 branch use
`git archive ba5dd32077dde673e253b46e90917dd1897f7812 lean-pressure`
as the input archive `../in/ORCH-X328-ba5dd32077dde673e253b46e90917dd1897f7812.tar`.
Stage the driver at the same revision. From the repository root run

```bash
bash swarm/X328/cluster/build.sh ba5dd32077dde673e253b46e90917dd1897f7812
```

One node, 2 cores, 192 GiB, 3 h, preemptible. A retry of the command
reuses its own build cache. The donor is 33884030, read only. The first
pass builds the targets with Lake. A second pass measures the data
module with the Lean profiler. The local rehearsal with
`bash swarm/X328/cluster/build.sh --small` passed on the first column
and the axiom audit of the general implication.

Expect `X328 <rev> passed`, with three kernel checks through P5 and
only the three standard axioms. A nonzero exit leaves the data
unverified. Return the Slurm log and `X328-*.log` under
`../out/X328/jets/run-ba5dd32077dde673e253b46e90917dd1897f7812/`.
Please keep the private project for the follow-up pivot and proof check.
