STATUS 18:22 | now: 17 depends only on exists_local_disk, which asks for IsBoozerChart (no arclength, b, I, w != 0, db(0) normalization, Jacobian, generator, primitive, sign, core, curvature, beta periodicity) | since last: derived arclength (rescaling l), strength row (|B| invariant), I = 2hJ, w(0) != 0 from the definite Hessian of 06 then shrink; check.sh PASS | next: result.md update; possibly further splits

## Modules (all `QS/Proofs/DefiniteDisk*`, namespace `QS.DefiniteDisk`)
- `Raw`: `IsRawDisk` (IsBoozerDisk in the original units: `db(0) = κ du`, no normalization), `RawCovers`, `RawCore`.
- `Equilibrium`: `IsEquilibrium` under `x ↦ e x`, `B ↦ B/m`, `p ↦ p/m²`.
- `Scale`, `Normal`, `Cover`: the change of units `scaled d m e r` with `m = b(0)`, `e = κ/√m`, `r = κ/m`;
  `isBoozerDisk_scaled`, `coversCore_scaled`.
- `Levels`, `Topology`, `Leaves`: flux functions, rotations, open image, compact levels; the complete small leaves
  by shrinking the flux interval (`exists_leaves`), using the signed label of 06.
- `Local`: `IsLocalDisk` and the derived clauses (axis smooth/closed, core, curvature, b > 0 and smooth, β periodic,
  Jacobian, generator, primitive, sign).
- `Chart`: rescaling of `l` (arclength), `b = |B∘X|`, `I = 2hJ`: `IsLocalChart → IsLocalDisk`.
- `Transverse`: `ε w(0) > 0` from the definite Hessian (06), then a smaller flux interval: `IsBoozerChart → IsLocalChart`.
- `Rotate`: constant rotation of the disk; `db(0) ≠ 0` from 04 (`∇|B|² = 2F₀κ`) and 05 (`κ ≠ 0`); `exists_linear`.
- `Construction`: the open `exists_local_disk`; `exists_raw_core`.
- `DefiniteBoozerDisk`: assembly.
