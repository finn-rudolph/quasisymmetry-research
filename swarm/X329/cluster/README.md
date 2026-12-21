# X329 cluster checks

## jets

Measure the lower P5 rows of 23F as in M1 of the plan. Same procedure
as X328/jets. On branch X329 use
`git archive 80b662a41afab174fce90ffa47ae982ed83fe276 lean-pressure`
as `../in/ORCH-X329-80b662a41afab174fce90ffa47ae982ed83fe276.tar`.
Stage the updated driver on X329 (adapted from X328 at ba5dd32,
with the donor check.log correction of 649ca1a).
Run from the root of the repository

```bash
bash swarm/X329/cluster/build.sh 80b662a41afab174fce90ffa47ae982ed83fe276
```

One node, 2 cores, 192 GiB, 3 h, preemptible. A retry reuses its own build
cache. Read-only donor 33884030. The driver runs Lake, the Lean profiler on
the data module, and the axiom audit. The workstation rehearsal with
`bash swarm/X329/cluster/build.sh --small` passed (first column, general lemma).

Expect `X329 <rev> passed`, three kernel checks through P5, three standard
axioms only. Nonzero exit leaves a check unverified. Please return the Slurm log
and X329-*.log under
`../out/X329/jets/run-80b662a41afab174fce90ffa47ae982ed83fe276/`.
Keep the private build for the pivot and proof check.

## proof

Request afterok:33926464 (jets). This stage copies the jets run's private
cache. Keep that run until this one succeeds. Stage the driver and archive
of `lean-pressure` at 572441ccb912b8aa1e5139d4c76efc21376a8592 as for jets.
Run from the root of the repository

```bash
bash swarm/X329/cluster/build.sh 572441ccb912b8aa1e5139d4c76efc21376a8592 proof
```

One node, 2 cores, 16 GiB, 30 min, preemptible. Workstation test with
`bash swarm/X329/cluster/build.sh --small proof` passed (first column
and library, chain and 19π axiom reports). A separate rehearsal in scratch
compiled the remaining argument including all the pivot checks, with the
three large column checks as explicit hypotheses.

Expected result is `X329 <rev> passed`. Lake should reuse the six lower
columns. The driver also profiles FullSpeedPivots. The axiom report for
`QS.FullSpeedTest_of` must only use the three standard axioms. The
inherited `sorryAx` of `QS.ConicFifthSlots.proof` is expected in
`QS.FullSpeedTest.proof` at this revision. A nonzero exit means the proof
still needs verification. Return the Slurm log and X329-*.log under
`../out/X329/proof/run-572441ccb912b8aa1e5139d4c76efc21376a8592/`.

## Local rehearsal at 572441c

Run `bash swarm/X329/cluster/rehearse.sh` from the workstation root in
X329's pressure worktree. This checks Q₂, the pivot combinations,
the arithmetic, and the proof with explicit extra hypotheses for
degrees 3 and 4 in one scratch module. It prints the resulting
conditional type and axiom lists. See [rehearsal.txt](rehearsal.txt)
for these and the command's timing with
`/usr/bin/time -f 'wall %e user %U sys %S peak KiB %M'`. Only the cluster
builds above can complete the jet checks with this allocation.
