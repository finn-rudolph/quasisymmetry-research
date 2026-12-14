STATUS 18:45 | now: 17 depends only on exists_local_disk (IsBoozerChart: chart, action, fibers, base, smoothness of beta, G, J, omega, p and the field rows); check.sh PASS; result.md written | since last: derived g > 0 (freeness + rescaling) and S > 0 (B != 0, axis value, connected domain) | next: final check, sync, return

## Modules (all `QS/Proofs/DefiniteDisk*`, namespace `QS.DefiniteDisk`)
- `Raw`: `IsRawDisk` (IsBoozerDisk in the original units: `db(0) = κ du`, no normalization), `RawCovers`, `RawCore`.
- `Equilibrium`: `IsEquilibrium` under `x ↦ e x`, `B ↦ B/m`, `p ↦ p/m²`.
- `Scale`, `Normal`, `Cover`: the change of units `scaled d m e r` with `m = b(0)`, `e = κ/√m`, `r = κ/m`;
  `isBoozerDisk_scaled`, `coversCore_scaled`.
- `Levels`, `Topology`, `Leaves`: flux functions, rotations, open image, compact levels; the complete small leaves
  by shrinking the flux interval (`exists_leaves`), using the signed label of 06.
- `Local`: `IsLocalDisk` and the derived clauses (axis smooth/closed, core, curvature, b > 0 and smooth, β periodic,
  Jacobian, generator, primitive, sign).
- `Orient`: `g ≠ 0` (freeness), rescaling `l` by `g`, `S > 0`: `IsBoozerChart → IsOrientedChart`.
- `Chart`: rescaling of `l` (arclength), `b = |B∘X|`, `I = 2hJ`: `IsLocalChart → IsLocalDisk`.
- `Transverse`: `ε w(0) > 0` from the definite Hessian (06), then a smaller flux interval: `IsOrientedChart → IsLocalChart`.
- `Rotate`: constant rotation of the disk; `db(0) ≠ 0` from 04 (`∇|B|² = 2F₀κ`) and 05 (`κ ≠ 0`); `exists_linear`.
- `Construction`: the open `exists_local_disk`; `exists_raw_core`.
- `DefiniteBoozerDisk`: assembly.
