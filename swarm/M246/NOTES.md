STATUS 17:22 | now: 17 depends only on exists_raw_core (local construction, no leaves) | since last: proved leaf coverage (exists_leaves) and change of units; check.sh PASS | next: split exists_raw_core into precise steps, derive redundant clauses

## Plan
- `QS/Proofs/DefiniteDiskRaw.lean`: `IsRawDisk`, `RawCovers` (the disk in the original units, strength b̄ = |B| on the axis,
  linear strength κ du with κ > 0, arclength l, original flux ψ), and the open lemma `exists_raw_disk`.
- `QS/Proofs/DefiniteDiskScale.lean`: from a raw disk, the normalized disk for `B/b̄`, `p/b̄²` on `d·U`, with d = κ/√b̄,
  flux factor r = κ/b̄ (z ↦ r z), l ↦ d l. Proved, no sorry intended.
- `QS/Proofs/DefiniteDiskEquilibrium.lean`: `IsEquilibrium` under x ↦ d x, B ↦ B/b̄, p ↦ p/b̄².
- `QS/Proofs/DefiniteBoozerDisk.lean`: assembly.
