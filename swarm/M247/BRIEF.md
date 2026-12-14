# Lean proof lane M247 · The two variations for rotation near the axis

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure M247`. Keep the vacuum project intact.

## Assignment

Prove the variation identities shared by
[37](../../lean-pressure/statements/BinormalTraceRotation.md), 38 and 39.
See [X184 on sharing the proof](../X184/result.md#37--qsbinormaltracerotation),
its review, X154/continuation §1 (2)–(7) and review, X164/audit §4,
X168/orbit and X185 on the fitted rotation in 39. Use the frozen hypotheses.

Keep the comparison rotation fixed in spatial derivatives. Make the
results available to the three different continuation arguments without
imposing the special trace test from 37. Check applicability to 39 and
explain the interface in your report. Use only new modules prefixed
`QS/Proofs/CoreVariation`, leaving all three consumers unchanged.
Limit this lane to the shared mathematical inputs.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure M247 check.sh`, commit named
files and use `swarm/sw sync M247` for the lane files.

## Setup

Opus xhigh, 8-11, 4 GB, worktree `~/Code/mhd_wt/M247`. Time limit
5 hours from 2026-12-14 17:11 EST.
