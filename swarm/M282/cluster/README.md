# M282 cluster requests

## build

The cached Lake check of the final module of 45, `QS.Proofs.Rigidity`, which imports 41's proof
(the brief: build it on the cluster only, from the verified cache `run-33707756-0`), and of the two
consumers of 41's proof whose helpers this lane changed: 43 (`QS.Proofs.ForceFreeProfile`, through
`ProfileForceFreeAssembly`) and 44 (`QS.Proofs.PressureRigidity`, through `PreferredHelicity`).

Stage an ordinary Git archive of `lean-pressure` from commit
**c6a979c91354583f151735a9d809247683884605 on branch M282** into
`../in/ORCH-M282-c6a979c91354583f151735a9d809247683884605.tar`, as for `pressure_merged.sh`
(`git archive --format=tar c6a979c9 lean-pressure`). The driver `swarm/M282/cluster/build.sh` runs from
the cluster checkout. From its root in conda env `qs` run

```bash
bash swarm/M282/cluster/build.sh
```

**Resources:** one node, 8 cores, 64 GiB, 2 h, preemptible. Expect 5–20 minutes. Since `621db2e` (the
verified build) the archive changes in `lean-pressure/QS` only the new definitions, statements and stubs of
45 and B1–B5 (merged from M274 and X316), this lane's new `RigidityAssembly`, `QuasisymmetricMarking` and
`Rigidity`, and three helpers (`PreferredAtlas`, `PreferredHelicity`, `ProfileForceFreeAssembly`), none of
them imported by 41's proof. So 41 and its tree should stay fresh: Lake should rebuild only these modules,
their witnesses, 43, 44 and the final module. A rebuild of 41's tree (any `QS.Lib.Clock*` or
`QS.Proofs.Quartic*` line in the logs) is unexpected; please report it. Rerun the same command after a
preemption: the private copy and its traces are reused.

The job checks the verified 33707756 pass lines and the archive's commit, copies the cached build with
`cp -a` into `../out/M282/build/run-<rev>/project`, compares the toolchain, lakefile and manifest with the
cache, links the standard Mathlib packages and lets Lake check freshness. Nothing in the donor project is
written. Build groups are timed with GNU time (wall, user, system, largest-process RSS).

**Answers.**
- `M282 build c6a979c… passed.` (exit 0): every listed module builds; 41, 42, 43, 44, the B5 witness,
  `Rigidity_of`, `QuasisymmetricMarking_of`, `of_charts` and `of_rotation` have exactly `propext`,
  `Classical.choice`, `Quot.sound`; `QS.Rigidity.proof` and `QS.QuasisymmetricMarking.proof` have in
  addition `sorryAx`, inherited from the open stubs of B1–B4 only (no new `sorry` in this lane). This
  verifies the final module and that the refactor leaves 42, 43 and 44 proved.
- Exit 3 with a build log tail: a build error; return the first complete error.
- Exit 1 with `FAIL <name>`: an unexpected axiom set; return `logs/axioms.txt`.

**Return** the Slurm log and `../out/M282/build/run-c6a979c91354583f151735a9d809247683884605/checks.tgz`
(or `logs/` on failure). No build products. Keep the private project for ORCH's integration.

**Workstation rehearsal:** `bash swarm/M282/cluster/build.sh --small` at c6a979c built the helper and
bridge groups through `swarm/sw lean-pressure M282` (no import of 41's proof) and passed its axiom
checks (08:15, 20 Dec).
