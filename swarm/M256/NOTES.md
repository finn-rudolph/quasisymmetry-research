STATUS 19:28 | now: refining the three open lemmas of 38 | since last: 38 assembled from (13) proved, U/V flat proved, period step proved; open: (14), short paths, (15)-(17) | next: split or close parts of the open lemmas, then check.sh

# M256 notes

Target: `QS.BinormalKernelRotation.proof` in `lean-pressure/QS/Proofs/BinormalKernelRotation.lean`.
Helpers in `lean-pressure/QS/Proofs/CoreBinormal*.lean`.

## Structure (commit 6ff27f1)

| step | Lean | module | status |
|---|---|---|---|
| setting near core | `QS.CoreVariation.exists_setting_near_core` | M247 | proved |
| U, V flat on Γ | `flat_variations` | CoreBinormalFlat | proved |
| (13) core algebra | `isKernelFrame` / `IsKernelFrame` | CoreBinormalFrame | proved |
| (14) estimate | `jet_estimate` / `HasJetEstimate` | CoreBinormalEstimate | open |
| short paths | `short_core_paths` / `HasShortCorePaths` | CoreBinormalPaths | open |
| (15)-(17) | `varU_eq_zero_of_estimates` | CoreBinormalLimit | open |
| U = 0 ⇒ K = R | `matchesRotationNearCore_of_varU` | CoreBinormalPeriod | proved |

Build: `SW_MEM_GB=4 swarm/sw lean-pressure M256 lake build QS.Proofs.BinormalKernelRotation` (run without `cd` in the command).
