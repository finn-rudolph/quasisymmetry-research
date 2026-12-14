# Lean proof lane M205 · Identify the input polynomials of the reduced pressure equations

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M205`. Keep the vacuum project intact.

## Assignment

Prove `QS.PressureRowModel.InputIdentification` in the
[model of M201](../M201/result.md) for the [equations of 19](../../lean-pressure/statements/PressureRows.md).
Read [M190 §2](../M190/result.md#2-remaining-derivation-from-physical-inputs),
[X175](../X175/result.md#proof-and-certificate-obligations) and its review,
[the new certificate report](../M200/result.md), [b29712d1](../../knowledge/graph/b29712d1.md),
X162/disk §3 and cartesian.py and the related X151 and X152 reviews.
See the [measurement and certificate plan](../../rounds/R24/formalization/implementation.md).
The Python comparisons are controls only.

Start with the smallest full input Q₂. Seek a reusable derivation for
the three remaining inputs. Prove each equality on the actual domain and
check its application to the downstream lemmas of M201. Include every
factor and sign. Make sure that no hypothesis already assumes the
desired vanishing of any row. Keep the scope of the pilot regime and
distinguish this task from the deduction of 19 from equilibrium data.
Do not rely on 19's unfinished proof to prove the algebraic identities.

Use new modules prefixed `PressureInput`. Retain the original M201
proposition and the current M200 data. Any new data must follow the
register conventions, with a reproducible generator and controls against
corrupted input. Record the largest checks and isolate them for replay.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M205 check.sh`, commit named
files and use `swarm/sw sync M205` for the lane files.

## Setup

Opus xhigh, 12-15, 4 GB, worktree `~/Code/mhd_wt/M205`. Time limit
5 hours from 2026-12-14 05:42 EST.
