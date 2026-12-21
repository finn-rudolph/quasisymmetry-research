# M332 cluster requests

## axioms

Done: job 33966991 passed at 37eaa6b (ORCH 15:11; 33961583 hung on node1330 first). The pool copy
`~/orcd/pool/orch/out/M332/build` is no longer needed by M332.

Requested at 13:54, after job 33952899 (ORCH 13:52): both Lake stages built and the four roots
and both `_of` implications use only `propext`, `Classical.choice`, `Quot.sound`; the axiom file
then stopped on 12 auxiliary constants that it did not import. The driver now imports their modules
(`QS.Lib.ConicSlots`, `QS.Data.ThirdSpeedLowerJets`, `QS.Data.ThirdSpeedPivots`,
`QS.Data.HalfSpeedLowerJets`, `QS.Data.HalfSpeedPivots`) and has a mode that runs only the after
stage and the axioms on the cached builds.

- **Inputs.** M332's revision `<rev>` = the commit that adds this section (`git log -1 --format=%H --
  swarm/M332/cluster/README.md` on branch M332) as `../in/ORCH-M332-<rev>.tar`. Its `lean-pressure`
  sources are those of 4d6f6cc (only CALCULATIONS.md differs), so Lake should rebuild nothing. Stage
  `build.sh` and `after_targets.txt` from `<rev>`.
- **Command** (from the cluster checkout root): `bash swarm/M332/cluster/build.sh --axioms <rev>`
- **Resources.** One node, 2 cores, 32 GiB, 30 min, mit_preemptable, on the same pool copy
  `~/orcd/pool/orch/out/M332/build/project` (Lake replays the 37 modules; the axiom file loads the
  oleans of the four tests).
- **What it does.** Replaces the sources by `<rev>`'s tree, runs `lake build` of the 37 modules (the
  log should show no `Built` line; `after: 0 modules built`), then `#print axioms` of the 18 names.
  It does not touch the "before" stage.
- **Expected answer.** `M332 axioms <rev> passed`, with every name on `propext`, `Classical.choice`,
  `Quot.sound` (the kernel checks on `propext` alone). A `Built` line in `after.log` means a stale
  trace; report it.
- **Return** under `../out/M332/build/`: the Slurm log and `run-<rev>-<job>-<restart>/` (`after.log`,
  `after.times`, `axioms.log`). After this job the pool copy can be deleted
  (`swarm/ORCH/cluster_rm.sh`) unless ORCH wants it as a cache.

## build

Done: job 33952899 (ORCH 13:52); see `axioms` above for the rerun of its last step.
Resubmitted at 12:46 after job 33950535 stopped in the driver's trace check (the retired
evaluators had no trace in the int-end cache; ORCH 12:44). The private copy can be reused as it is.
The driver changed, and the revision now includes the docstring commits 2a759f0 and 75aeabe.

Lake's per-module times before and after M332's cleanup of 26C, 23F, 23H and 19π, and the axioms
after. The brief asks for both; they also check the regenerated half-speed jets (X333's half shape
in the degree-four columns) and the 37 affected modules on the int-end cache.

- **Inputs.** M332's revision `<rev>` = `4d6f6cc3cd7e5ad1fa4295cd996d61e7f3c6db50` (branch M332; at 1a2dc51 for the first submission) as `../in/ORCH-M332-<rev>.tar`
  (`git archive <rev> lean-pressure`). The "before" tree is int-end's archive
  `../in/ORCH-int-end-fb9f5b2126563aafe04d87ccfaaea5bb6daecbe7.tar` (ORCH/int-end, 33938807); it
  has the same `lean-pressure` tree as M332's base 4f6e39f. Stage `swarm/M332/cluster/build.sh` and
  `after_targets.txt` from `<rev>` (the driver reads the list next to itself).
- **Command** (from the cluster checkout root):
  `bash swarm/M332/cluster/build.sh <rev>`
- **Resources.** One node, 2 cores, 128 GiB, 3 h, mit_preemptable. One Lean thread, so Lake builds one
  module at a time and the per-module times are not shared. The largest single module is the "before"
  `HalfSpeedLowerJets` (82 GB peak in X330's profile, 880 s); "after" it should be about 22 GB and
  340 s (X330/shared). Expected wall: about 35 min before, 25 min after, plus the copy of the cache.
- **Where.** `~/orcd/pool/orch/out/M332/build/project` (pool, never scratch), a private copy of
  `~/orcd/pool/orch/out/ORCH/int-end/project/lean-pressure/.lake/build`; the int-end project is only
  read. A restart reuses this copy (Lake revalidates) and repeats both stages. One copy is about
  74,000 files; delete it after the job (`swarm/ORCH/cluster_rm.sh`) unless ORCH wants it as a cache.
- **What it does.** Before: extracts int-end's tree, removes the `.trace` of the 37 affected modules
  (if present) and builds them with the 3 retired evaluators (`ConicFifthSlotsFull`, `Half`,
  `Eval`), which int-end never built and so build from scratch. After:
  replaces the sources by M332's tree and builds the 37 again. Then `#print axioms` of the four
  roots, both `_of` implications, `p5Rows`, `eval_unitPoint` and the new pivot checks.
- **Expected answer.** `M332 build <rev> passed`; every root with only `propext`, `Classical.choice`,
  `Quot.sound` (the kernel checks with `propext` only); the table `module before after` in seconds.
  A failure in the after stage is a Lean error in M332's tree (the log names it); "rebuilt set
  differs" is a note, not a failure.
- **Return** under `../out/M332/build/`: the Slurm log and the directory
  `run-<rev>-<job>-<restart>/` (`before.log`, `after.log`, `axioms.log`, `*.times`, `compare.txt`).

`bash swarm/M332/cluster/build.sh --dry` rehearses the file handling on the workstation with `lake`
replaced by `echo`. The proofs were checked locally beforehand: the 19π modules that avoid the
shapes and jets were built with Lake (cores 8–9, 4 GB), and 26C, 23H and 23F were checked as single
scratch modules with exactly `checks3` and `checks4` (and at half speed `HalfShape.check`) open
(`swarm/M332/tools/preflight.py`).
