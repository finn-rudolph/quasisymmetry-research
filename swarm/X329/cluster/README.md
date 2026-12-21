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
