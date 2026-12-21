# X328 cluster checks

## jets

Measure the lower jets of 26C. From the X328 branch use
`git archive ba5dd32077dde673e253b46e90917dd1897f7812 lean-pressure`
as the input archive `../in/ORCH-X328-ba5dd32077dde673e253b46e90917dd1897f7812.tar`.
Use the current driver. The staged driver for 33925534 came from
ba5dd32 with the donor log path corrected by the orchestrator before
execution. The pass log lives under `../out` and only the project
is in the donor pool. From the repository root run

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

## proof

After X328/jets succeeds (Slurm `afterok:33925534`), check the
26C application with M330's arithmetic. From the X328 branch use
`git archive 09e82f37ca4450252229b9e854b665c5793cf878 lean-pressure`
as `../in/ORCH-X328-09e82f37ca4450252229b9e854b665c5793cf878.tar`.
Stage the driver from that same revision. From the repository root run

```bash
bash swarm/X328/cluster/build.sh 09e82f37ca4450252229b9e854b665c5793cf878 proof
```

One node, 2 cores, 16 GiB, 30 min, preemptible. Copy the build
cache of X328/jets into a new private project, let Lake check freshness
of each target, profile the pivot file and run the axiom audit including
`QS.ThirdSpeedExclusion.proof`. The two stages use identical lower jets.
The local rehearsal `bash swarm/X328/cluster/build.sh --small proof`
passed with the first column and the arithmetic chain.

Expect `X328 <rev> passed`, with only the three standard axioms.
A nonzero exit leaves the proof unverified. Please return the Slurm log
and `X328-*.log` under
`../out/X328/proof/run-09e82f37ca4450252229b9e854b665c5793cf878/`.
