# Lean proof lane M213 · Quartic sources and rates for the last pressure input

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M213`. Keep the vacuum project intact.

## Assignment

Continue M205 on the last missing input for
`QS.PressureRowModel.InputIdentification` in [19](../../lean-pressure/statements/PressureRows.md).
The target is `QS.PressureInput.c43_input`. Use the [corrections and smaller coefficient check](../M205/REVIEW.md#new-sorry-and-gap)
from the referee to guide which source, variable and rate extensions
are needed from [M205 §3](../M205/result.md). See M205's brief for the sources
and its result for the existing lower stages. Check the actual variable
dependencies of the requested coefficient. Use the earlier M201 smooth
model and the frozen equations, with all necessary guards.

Follow these through to the final proof as far as feasible. Keep the
existing statement of `c43_input`. You may replace its proof in
`PressureInputIdentification.lean` and add `PressureQuartic*` modules.
A separate lane M209 works on lowering the cost of the degree-three
stages. Use the existing library, with new files for any generators or
data. Do not wait for M209. Prove the links even if the final calculation
needs another lane. Keep the data reproducible with negative controls
and measure time, memory, and the checkable portion of any larger run.
Address the referee's minor test weakness in the M205 generator as
a separate commit. Do not change the generated M205 data or their
certificate interface. The [certificate plan](../../rounds/R24/formalization/implementation.md#certificate-policy-and-size-reduction)
applies. Request cluster runs when needed.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M213 check.sh`, commit named
files and use `swarm/sw sync M213` for the lane files.

## Setup

Opus xhigh, 12-13, 4 GB, worktree `~/Code/mhd_wt/M213`. Time limit
5 hours from 2026-12-14 07:46 EST.
