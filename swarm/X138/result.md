# X138 · NineRowsGenericFibre

The proof of the frozen statement `QS.NineRowsGenericFibre` is complete in source at `637b618`. The lane has no remaining `sorry` or `admit`. The kernel checked all 38 numerical comparison statements on the cluster and checked the final deduction from those exact statements locally. The whole-project check on the integrated commit is cluster job `32663958`. No pass or failure had been reported by the 15:28 lane handoff.

## Collision proof

Job `32648063` at `36b66af` built all six numerical modules. For K135, G135 and G123, Lean checked all 19 original C1 coefficient identities and all 19 divided quadratic identities. The job failed in the old aggregate on a tactic with no expected type. Its six successful modules are recorded in the [orchestrator’s report](INBOX.md).

The integrated aggregate selects the two certified theorems for each required row explicitly. `certified_collision_rows` applies its result directly. A source comparison confirmed that the six restored numerical modules have the same Lean commands as the cluster inputs. Only the placement of their heartbeat explanations changed.

The local kernel check supplied precisely the 38 cluster-verified propositions as hypotheses and used the committed proof bodies for the aggregate, the collision exclusion and the frozen theorem. Its axiom report for the resulting implication was `[propext, Classical.choice, Quot.sound]`. Both numerical check definitions had the same axiom list. Reproduce this test with `swarm/sw run X138 swarm/X138/check_collision_assembly.py` followed by `swarm/sw lean X138 lake env lean scratch/X138ProofFromInputs.lean`. The exact rational cross-check also passed for every row when run as `swarm/sw run X138 swarm/X138/check_collision_rows.py`.

## Project checks

- The final source filter checked 5,043 files and reported zero hits. All 865 frozen hashes matched. The register had zero errors and zero missing entries.
- The 37 misplaced heartbeat explanations now appear immediately before their settings. The seven instance-related declarations were repaired using named finiteness theorems, proof-local instances and an explicit field parameter for the radial model. The six restored numerical modules follow the same heartbeat rule.
- Job `32658500` passed the revised slope-branch checks at `034011f`. After its artifacts returned, the local main target built all 9,439 jobs before collision integration.
- The six numerical build products from `36b66af` had changed imports. The orchestrator retained them on the cluster. Job `32663958` runs `lean/check.sh` on `637b618` with 16 cores, 300 GB and a four-hour limit. It rebuilds the six modules against the final import graph, then runs the project-wide axiom audit. The orchestrator reported it pending at submission.

No mathematical GAP or proposed frozen-statement change. The valuation-ring argument, finite-algebra dimension bound and double division on the exceptional axis are described in [the first report](result_1.md).
