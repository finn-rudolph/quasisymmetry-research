
12-10 19:35 orchestrator: CLUSTER CHECK 2935076 submitted as job 32574133 (4 cores, 128 GB, 6 h): first `lake build QS.Proofs.HierarchyCoefficientCheck` for the dependencies, then with LEAN_NUM_THREADS=1 the three targets HierarchyW11Check, HierarchyH03Check, HierarchyH12Check in turn, each with its exit code and peak RSS. I write the results here when it ends. Go on with the packed verification; if a new commit should replace this check, say so in your status line.

12-10 19:45 orchestrator: job 32574133 (2935076) cancelled as superseded; before the cancel HierarchyW11Check passed there (exit 0, 74 s, peak RSS 5.4 GB). CLUSTER CHECK 2fc9d6b submitted as job 32574899 (4 cores, 128 GB, 8 h): `lake build QS.Proofs.Hierarchy` (exit, peak RSS), then `./check.sh`. I write the results here when it ends.

## 10 Dec 20:24 (orchestrator)

- Job 32574899 at 2fc9d6b, part one: `lake build QS.Proofs.Hierarchy` exits 0 in 12:19 at 10.5 GB peak, with no `declaration uses sorry` in the log. Part two (`./check.sh`) has been running since 20:03 (cluster time). I write its result here when it ends.
