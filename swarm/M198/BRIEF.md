# Lean proof lane M198 · Smooth dependence of local flows

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in the independent package
`lean-pressure/` using `swarm/sw lean-pressure M198`. Keep `lean/` intact.

## Assignment

Take assignment E in the [implementation plan](../../rounds/R24/formalization/implementation.md#flows-and-action).
The immediate application is `HasJointAtlas.local_family` in the frozen
[companion 01](../../lean-pressure/statements/JointBoozerAtlas.md),
[5a3f3149](../../knowledge/graph/5a3f3149.md). See X162/geometry §1,
X145/surface §1, S6, Q5 §1, X172/result and REVIEW. See also the
[extension to the axis](../../lean-pressure/statements/CoreActionExtension.md)
and references there.

See [the precise request from M196](flow_request.md), including the application.
The target is now the named open lemma `QS.JointBoozer.flow_smooth` in
`QS/Proofs/JointBoozerFlow.lean`. See [M196's report](../M196/result.md)
and [its review](../M196/REVIEW.md). Close this lemma with your library,
and verify the status of 01 and its witness in the package audit.

Prove a reusable smooth local flow theorem with time and initial data
varying jointly for a smooth vector field on an open set. Aim to include
finite-time continuation along compact trajectory segments and the variational
equation as in the plan. Favor an early complete local result. Check the
applications in regular bands, and prove the first useful application if
time permits. State exactly what remains to pass from the flows to 01.
M196 handles changes of charts, period markings and the assembly of 01.

Keep this library in `QS/Lib/` with module prefix `SmoothFlow`. Besides the
library, edit only the imports, proof of the open lemma and associated
comments in `JointBoozerFlow.lean`. Keep all frozen files intact.
All small proofs in this assignment are allowed. Keep to the plan's
selective port policy. If progress is partial, isolate each remaining
step as a precise lemma and explain the obstacle in the report. Identify
useful lemmas by name and include a concrete test of the hypotheses.

Run `swarm/sw lean-pressure M198 check.sh`, commit named files and
use `swarm/sw sync M198` for the lane files.

## Setup

Opus xhigh, 4-7, 4 GB, worktree `~/Code/mhd_wt/M198`. Time limit
5 hours from 2026-12-14 04:36 EST.
