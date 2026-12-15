# Lean proof lane X206 · Fixed nonzero modes at zero pairing

Read `rules/lean/PROOF_LANE.md`, [the pressure guide](../../lean-pressure/README.md)
and `lean/README.md` for conventions. Work in `lean-pressure/` through
`swarm/sw lean-pressure X206`. Keep the vacuum project intact.

## Assignment

Prove `QS.zeroJoin_fixed_mode` of
[34](../../lean-pressure/statements/ZeroPairingJoin.md). Use
[X197's common inputs](../X197/result.md), M250/result and review,
X155/continuation §§1–3 and its review. Treat every fixed nonzero
frequency and both signs. Check the return condition and the
normalization in the limit with care.

To avoid the import cycle keep the setting in ZeroJoinEstimates
and move the two mode lemmas into separate downstream modules
ZeroJoinFixed and ZeroJoinHigh. Update ZeroJoinLocal to import them.
Keep the signature and the existing placeholder of the high mode
lemma unchanged for X207. Add further modules with prefix
`QS/Proofs/ZeroJoinFixed`. Preserve the witnesses and all existing
proofs. If the full result takes several lanes, derive the estimate
from precise smaller lemmas and prove as many as possible.

All small proofs within the assignment are allowed. Leave every frozen
module and the work of other lanes untouched. State precisely what each
remaining open lemma needs and how it is used. Report any mathematical
issue promptly. Run `swarm/sw lean-pressure X206 check.sh`, commit named
files and use `swarm/sw sync X206` for the lane files.

## Setup

Astra xhigh, 14-15, 4 GB, worktree `~/Code/mhd_wt/X206`. Time limit
5 hours from 2026-12-15 02:35 EST.
