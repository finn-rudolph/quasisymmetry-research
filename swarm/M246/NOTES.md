STATUS 17:06 | now: 17 assembled; open: exists_raw_disk (geometric construction) | since last: proved change of units (IsBoozerDisk + CoversCore of the scaled raw disk, equilibrium scaling) | next: split exists_raw_disk into precise steps, close what I can

## Plan
- `QS/Proofs/DefiniteDiskRaw.lean`: `IsRawDisk`, `RawCovers` (the disk in the original units, strength b̄ = |B| on the axis,
  linear strength κ du with κ > 0, arclength l, original flux ψ), and the open lemma `exists_raw_disk`.
- `QS/Proofs/DefiniteDiskScale.lean`: from a raw disk, the normalized disk for `B/b̄`, `p/b̄²` on `d·U`, with d = κ/√b̄,
  flux factor r = κ/b̄ (z ↦ r z), l ↦ d l. Proved, no sorry intended.
- `QS/Proofs/DefiniteDiskEquilibrium.lean`: `IsEquilibrium` under x ↦ d x, B ↦ B/b̄, p ↦ p/b̄².
- `QS/Proofs/DefiniteBoozerDisk.lean`: assembly.
