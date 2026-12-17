# Lean proof lane X308 · Memory review for 21 and 23

Read `rules/lean/PROOF_LANE.md`, `lean/README.md`, `lean-pressure/README.md`,
and the user's current cluster memory instruction in `swarm/ORCH/WORKING_MEM.md`.

## Assignment

Quickly assess whether an easy mathematical simplification or split
would reduce peak memory in the following calculations. Aim for an
initial answer in five to ten minutes. Do not start a substantial
redesign. If there is no simple fix, report what you considered and
what decision you would recommend to the user. Distinguish the peak
of a parallel build from an individual identity. See the [single
process measurements](timings.txt) and the [job register](../../rounds/R24/JOBS.md).

1. For X229/det 33342476 (325 GB), read [X229](../X229/result.md),
   [PlaceMixtureJCheck](../../lean-pressure/QS/Proofs/PlaceMixtureJCheck.lean)
   and the entries for 21 in the [index](../../lean-pressure/CALCULATIONS.md).
   Implement an easy fix if available, preserving the proven targets,
   direct applications and registration. Request the exact check on
   the cluster with a pin. No heavy runs locally.
2. Assess X254/prod 33337154 (340 GB for the parallel build).
   Use `git show 97d5d8b:swarm/X254/result.md` and the Lean files and
   cluster.sh at that revision. See X240 for the original trials.
   The current main checkout has the older partitioned version. Leave
   23 untouched and send ORCH the exact scheduling or source change if
   one is useful. Ignore retired tests. No changes to the vacuum project.

Report your first assessment to ORCH in NOTES.md. If an implementation
needs a cluster run, stop at PAUSED with your short handoff.
