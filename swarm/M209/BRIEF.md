# Lean proof lane M209 · Time and memory for pressure input identities

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M209`. Keep the vacuum project intact.

## Assignment

Optimize the Lean proof of a costly input equality in
`QS.PressureRowModel.InputIdentification`. Start with
[M205](../M205/result.md), its measured bottlenecks and its existing proofs.
Target the degree-three stages
of the actual C₃₂ and Q₃ input identities. M205 reports a 4 GB failure of
the original check and a split proof taking up to 45 s per module. Test
whether a different representation, decomposition or mathematical
simplification improves the total and peak costs. Assess reuse at degree
four. M213 will work independently on the missing quartic inputs.
See the M205 brief for the
exact sources of [19](../../lean-pressure/statements/PressureRows.md),
[M201](../M201/result.md), [M200](../M200/result.md),
[benchmarks](../../rounds/R24/formalization/benchmarks.md) and
[certificate policy](../../rounds/R24/formalization/implementation.md#certificate-policy-and-size-reduction).

Look for an algebraic simplification or smaller verifiable computation.
Check the approach on a real input, including the link to the frozen
recurrence and all recombination costs. Preserve M201's hypotheses,
guard obligations, signs and conclusion. Work in new `PressureFast*`
modules. Keep the proof independent of the unproved physical existence
in 19. Supply reproducible generators for new data, obey the register
rules and include a negative control. Check the statement fingerprints.

The user wants to know when using more memory makes these checks
faster. Optimize total verification time, treating 4 GiB as a previous
measurement point. Compare to M205 on the same input with a larger
working set allowed. Include a coarser split if feasible. Distinguish
a change to the cap from a change to the algorithm. Check for actual
resident memory limits versus address space. Request ORCH replays if
a virtual memory limit or concurrent jobs distort the comparison.
For larger runs use the cluster via ORCH.

Report peak RSS, wall and CPU times,
largest individual kernel cost, generation, export and comparator replay
separately. Distinguish a partial check from the complete equality.
Propose a replacement only where justified. See M193 and M200 for replay
methods and for treatment of runs that hit a cap. Ask ORCH for larger
comparisons if needed. Leave the existing proofs intact for comparison.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M209 check.sh`, commit named
files and use `swarm/sw sync M209` for the lane files.

## Larger tests

The user requests that larger tests run on the cluster. Provide a
reproducible matched comparison of the original unsplit or coarser
calculation with the current split proof and your preferred variant.
Prioritize an early test of whether more memory buys speed. For heavy
runs, prepare the exact commands, commit and resources as in the Cluster
section of `rules/LANE.md`, write the request to your lane directory
and flag it in your status line. ORCH can provide the matched Lean
toolchain and cached Mathlib in an isolated cluster checkout. Avoid
large local runs while the other five lanes are active.

## Setup

Opus xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/M209`. Time limit
5 hours from 2026-12-14 07:45 EST.
