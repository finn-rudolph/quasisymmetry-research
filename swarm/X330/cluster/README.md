# X330 cluster checks

## jets

Measure the lower jets of 23H in the same setup as X328/jets. On
the X330 branch use
`git archive 5f15a65e5211dc6430936917f55671ed630a6fcf lean-pressure`
as `../in/ORCH-X330-5f15a65e5211dc6430936917f55671ed630a6fcf.tar`.
Stage the driver from current X330 (donor log fix as in 649ca1a). Run from the repository root

```bash
bash swarm/X330/cluster/build.sh 5f15a65e5211dc6430936917f55671ed630a6fcf
```

One node, 2 cores, 192 GiB, 3 h, preemptible. A retry reuses its own
private project. The job copies the build of 33884030, runs cached Lake,
profiles the data module separately and audits the three checks and
general implication. The workstation rehearsal
`bash swarm/X330/cluster/build.sh --small` passed on the first column.

Expect `X330 <rev> passed` with the standard three axioms. Please return
the Slurm log and `X330-*.log` under `../out/X330/jets/run-<rev>/`,
and keep this project to supply the cache for the proof stage.
