# X315 cluster requests

## bench

At the repository root with `swarm/X315/cluster` from this branch in conda env `qs`, run

```bash
bash swarm/X315/cluster/bench.sh
```

**Resources** are one node, 16 physical cores (`--hint=nomultithread`), 80 GiB,
3 h. Expect about 45–80 minutes. Resume a preempted job with the same command.
If the node changes, mark the affected pairs. All Lean inputs except the
current module come from the verified `run-33707756-0`, read only. The driver
checks its pass lines and both baseline file hashes. It uses M273's direct Lean
flags and four threads per process. Each worker runs its own baseline and
variant on the same cores. Other workers can finish at different times.

**Question.** Compare unmodified and typed `RawTangent`, its ten definitions
alone, the single definition `Jet.vW40`, and the whole `Mid` module.
The typed version changes only literal powers to `^ (n : ℕ)` and numeric
coefficients to `(c : F)`. For the single definition also time powers alone.
Lean profiles include imports. Record GNU time wall, user, system and
maximum resident KiB. Typeclass time close to the whole module's in the
definitions alone points to the definitions. A drop in both module CPU
and typeclass counters with untouched proofs warrants changing the generator.
If only the definitions speed up, look into proof elaboration. A nonzero
exit or timeout leaves the corresponding comparison open.

**Return** the Slurm log and `../out/X315/bench/bench.tgz` (results/*.json
and logs). On failure return the available files under `../out/X315/bench/results/`.
No build products needed. A local rehearsal `bash swarm/X315/cluster/bench.sh --small`
tested the original source hashes, transformations, timing, pinning and
profile parser on one core with a stand-in. Actual small Lean runs used
[pilot.py](../pilot.py) via `swarm/sw lean-pressure` because this workstation
does not have the full pressure cache.
