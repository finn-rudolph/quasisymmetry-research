# M225 result — companion 12 (`QS.RankOneDisk.proof`)

No GAP found. The statement is unchanged; no frozen statement change is proposed.

## Per statement

`QS.RankOneDisk.proof` (`lean-pressure/QS/Proofs/RankOneDisk.lean`): **proved except for named `sorry`
lemmas**, all in the physical half (`QS/Lib/RankDiskPhysical.lean`).

- **Second conjunct, the free identities (`FreeIdentitiesOn`)**: **proved, no sorry**
  (`RankDisk.freeIdentitiesOn`).
  - `change`: `RankDisk.change_coeff` (RankDiskChange). This is an exact polynomial identity for every
    `m ≥ 2`.
  - `recentered` (R₂₁ for `b = 0`): `RankDisk.recentered_row` (RankDiskRiccati), which builds on
    RankDiskSources and RankDiskRecenter.
- **First conjunct, the physical implication**: proved from the following named open lemmas:
  1. `RankDisk.exists_gauged_disk` (**open**). From the filling of 41, the core data of 05 and the rank-one
     signature it constructs one `DiskScale` and one `RankOne.Disk` with `RankOne.Covers`, in the diagonal
     gauge (`jet H 1 1 = 0`) and in one of the two kernel orientations (`InV ∨ InL`). It is open because
     it is the whole construction of the normalized strength and area chart: units, the action-angle
     chart from 41 and 05, the Boozer-type normalization of `B/F`, the pairing `a(H)`, `Λ` and `ρ`, and
     the choice of gauge and orientation. Use: it is the only producer of the disk; everything after it
     holds for every strength disk.
  2. `RankDisk.row_one` (**open**). The degree-one curl row of the actual disk vanishes,
     `d.data.row 1 0 l = 0`. It needs the degree-one reconstruction (the actual linear shape in
     `(N/k, kL, T)` is `(x, z, 0)`, with `q = 1 + O(2)` and `Λ = I + O(1)` matching) and the fact that
     the actual curl of the pairing vanishes at the axis. Use: `riccati` is
     `RankDisk.riccatiOn_of_row_one` applied to it. The equivalence of the tilt law with this row is
     proved for every `b` (RankDiskTilt).
  3. `RankDisk.reconstruction` (**open**). It states the cumulative reconstruction (`Reconstructed`),
     the `V` selection `f m = selectFree m (before m)`, the `L` time law
     `f m' = -initial m 0 / (m K)`, and `row m i = 0` for `2 ≤ m ≤ 4`. It needs an induction on the
     degree: the Taylor coefficients of the actual chart solve the same triangular equations
     (tangent, normal and binormal pivots), the actual curl is flat at the axis because `ρ` is (by
     `bounds`, `transported`, `multiplier_mean`), and `RankDisk.change` selects `f m`. Use: the
     `reconstructed`, `transverse`, `binormal` and `rows` fields of `HasRows`.
  - Proved from `IsStrengthDisk` alone (RankDiskPhysical, RankDiskAxis, RankDiskFrenet):
    - `central`: `a'(0) = -2I - P`.
    - `regular`: Frenet data, tilt and free coefficients are `C^∞`, and `k > 0`.
    - `periodic`: one turn of the axis is a common period.
    - `free`: `f m` is `C^∞` and periodic.

## Route

- The physical half is split into a construction (`exists_gauged_disk`) and the equations that hold
  on *every* strength disk in the gauge (`hasRows_of_isStrengthDisk`).
- R₂₁ is computed coefficient by coefficient (degree ≤ 2 calculus, RankDiskJet). Atoms are kept for
  the tangent, normal and binormal solves of `before 2`. The atoms are then moved into the
  differential ring `smooth J` of M201 (`QS.PressureRowModel`), where nested derivatives are
  `δ`-iterates. The relations `δ(1/k) = -(1/k)² δk` and `δs = -h - 2(τ-I)/k²` reduce the identity to
  `field_simp; ring`. The third derivatives of `k` cancel, as in the hand computation.
  `row 2 1 = initial 2 1` because the free change has no `z` column for `b = 0`.
- Tilt law: `row 1 0 = K (s' + h + b(s² + K⁻²)) + 2(τ - I)` for every `b` (`row_one_eq`, `cfg_*`).
  So `RiccatiOn` is exactly the vanishing of the degree-one row, which turns the tilt law into the
  `m = 1` case of the rows.

## Observations

- `change` needs neither `ContDiffOn f J` nor `l ∈ J`; it also needs no regularity and no tilt law.
  It holds for every `m ≥ 2`, not only for `m ≤ 4`.
- `recentered` uses from `RegularOn` only `isOpen`, `positive` and the smoothness of `k`, `τ` and `s`,
  not `free`.
- In `HasPeriod.free` and `HasRows.free` the periodicity of `f m` holds for every `m` and every `b`.
- Reusable lemmas:
  - `RankDiskOrder` (`HighOrder`/`LowDeg` order calculus for `Poly`).
  - `RankDiskJet` (degree ≤ 2 coefficient calculus: `cf_mul_*`, `cf_D`, `cf_degreePart`,
    `cf_integralV_*`, `homog2_eq`).
  - `RankDisk.Rep` and `Rep.deriv` (function ↔ `smooth J` transfer).
  - `contDiff_iteratedDeriv_param` (parametric iterated partial derivatives are smooth).
  - Frenet periodicity and smoothness (`curvature_/normal_/binormal_/torsion_periodic`, `*_contDiff`).
  - `X_shift`, `fderiv_X_shift` (the chart is periodic on the domain).
- `QS/Lib/RankDiskRecenter.lean` takes about 13 min to elaborate (large `simp` calls of stage 4).
- An independent symbolic cross-check (sympy) was not possible: writing `.py` files was denied in this
  sandbox. The Lean proofs are the check.
