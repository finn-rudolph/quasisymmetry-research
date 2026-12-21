# X337 pressure proof check

## top

Use X337 revision `713cbdfaf6242eceb662106d947e594ced81fa9b` for both
the driver and `git archive "$rev" lean-pressure`. The two proofs are at
`13b9d13`. Stage the driver `swarm/X337/cluster/top.sh` and archive as
`~/orcd/pool/orch/in/ORCH-X337-top-$rev.sh` and
`~/orcd/pool/orch/in/ORCH-X337-$rev.tar` respectively. From the cluster
checkout root run

```sh
rev=713cbdfaf6242eceb662106d947e594ced81fa9b
bash "$HOME/orcd/pool/orch/in/ORCH-X337-top-$rev.sh" "$rev"
```

One node, 2 cores, 128 GiB, 90 minutes on mit_preemptable, standard
exclusions. One Lean thread. Use pool for staging, logs and outputs.
The driver locks and uses X334/merge1/project in place. A restart can
reuse that cache. The full X334 build was at 689a874, before 19π, 23F
and 23H were merged. Its later joint job populated 26C. The reservation
covers missing 19π and speed checks if they are still uncached (M332/build,
33952899, before phase peak 82.2 GB). No second project is needed.

This builds the six targets from the pressure guide and prints axioms
for them, 29′ and 30. The two intermediate proofs have explicit imports
in the axiom file. Expect `X337 <rev> passed` and only propext,
Classical.choice and Quot.sound at all eight roots. Return job output
including the Lake and axiom lines, and any errors. On failure keep
the project and return the relevant `.build` and `.axioms` logs from
`~/orcd/pool/orch/out/X337/top/`. Distinguish a build failure, an axiom
report mismatch and a resource stop. The local smoke check
`bash swarm/X337/cluster/top.sh --small` passed on the statement modules.
