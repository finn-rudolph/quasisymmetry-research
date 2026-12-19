Last updated 2026-12-19 08:35 by the orchestrator

# Pressure verification between rounds

R24 is the last research round. This log continues its [pending work](../R24/LANES.md)
on the [pressure proof](../../lean-pressure/README.md) independently of a new round.
See [jobs and logs](JOBS.md). The last integrated Lean audit at
`1210782` checked 32 main proofs and 34 witnesses without admissions in
their dependencies. The public theorem still had 25 open dependencies.

## Work awaiting integration

The pressure changes from the following R24 lanes are staged for joint verification.

X257, X245, X254, X262, X263, X272, X273, X274, X271, X280, X281, X270, X286, X292, X290, X291, X289, X295, X293, X294, X304, X305, X306, X296, X298, X299, X300, X302, X303, X301, X297, X307, X308, X309, X310.

The [timing review](../R24/formalization/check_times.md) records the two
deletions selected from X310. Its private branch includes them at
`9de681f`. X261 and X263 supply the remaining regrouped inputs.
Before merging the selected combination, verify all 44 proofs and
44 witnesses at their frozen types and check every axiom list.

## Continuing lanes

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| X261 | grouping the transverse calculations for 13 | worktree, Astra xhigh, 2-3, 5 GB | 2026-12-16 14:26, 5 h | ENDED 12-19 08:44 after the join repair at `621db2e` (its `swarm/X261/result.md` on join261; rerun 33707756). Resumed 08:32 in worktree join261: the [joint audit](cluster_out/ORCH_checkX261/checkX261_33701935.txt) failed in six trial modules that use names X261's 2e3e3c4 removed. Before: ENDED. Integration complete on branch X261 at `458f73c` (its `swarm/X261/result.md`): [stage 1](cluster_out/X261_combined/combined_33577967.txt) and [stage 2](cluster_out/X261_stage2/stage2_33677465.txt) passed, 290 superseded Proofs modules retired, exactly five inherited obligations remain. No referee needed under the pressure check workflow. Lane 54,205,085 tokens. |
