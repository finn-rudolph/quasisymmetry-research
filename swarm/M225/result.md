# M225 result — companion 12 (`QS.RankOneDisk.proof`)

No GAP found. The statement is unchanged; no frozen statement change is proposed.

## Per statement

`QS.RankOneDisk.proof` (`lean-pressure/QS/Proofs/RankOneDisk.lean`): **proved except for four named
`sorry` lemmas**, all in the physical half (`QS/Lib/RankDiskPhysical.lean`).

### Second conjunct: the free identities (`FreeIdentitiesOn`)

**Proved, no sorry** (`RankDisk.freeIdentitiesOn`, QS/Lib/RankDiskFree.lean).

- `change`: `RankDisk.change_coeff` (RankDiskChange). It is an exact polynomial identity for every
  `m ≥ 2`.
- `recentered` (R₂₁ for `b = 0`): `RankDisk.recentered_row` (RankDiskRiccati). It builds on
  RankDiskRecenter, RankDiskSources, RankDiskJet and RankDiskOrder.

### First conjunct: the physical implication

The proof assembles `HasRows` in `hasRows_of_isStrengthDisk` for every strength disk in the gauge.

Open lemmas:

1. **`RankDisk.exists_gauged_disk`** (open: the construction).
   - Statement: from the filling of 41, the core data of 05 and the rank-one signature, there are a
     `DiskScale` and a `RankOne.Disk` with `RankOne.Covers`, in the diagonal gauge (`jet H 1 1 = 0`)
     and in one of the two orientations (`InV ∨ InL`).
   - Why open: it is the whole construction of the normalized strength and area chart (units, the
     chart from the action of 41 and 05, the normalization of `B/F`, the profiles `a`, `p`, `Λ`, `q`
     and `ρ`, the gauge and the orientation). It is the only producer of the disk.
2. **`RankDisk.row_one`** (open: the degree-one curl row of the actual disk, `d.data.row 1 0 l = 0`).
   - Used by `riccati` through the proved equivalence `RankDisk.riccatiOn_of_row_one`.
   - Needs the degree-one reconstruction at the axis: `Xl = T`, `Xx = N/k + s k L`, `Xy = k L`, and
     `q = 1 + O(2)`, `Λ = I + O(1)`.
   - Needs the curl of the covariant pairing at the axis, `∂_y⟨B,X_x⟩ - ∂_x⟨B,X_y⟩ = -2Λ(0)`. This
     comes from `covariant_x/y`, since `ρ dH` has zero first jet at the axis.
   - By hand, with `N' = -kT + τL` and `L' = -τN`, these give
     `K s' + K h + b (K s² + 1/K) + 2τ = 2I`. That is the displayed `Ds` and `row 1 0 = 0`
     (`row_one_eq`). This checks the source's tilt law: no GAP.
3. **`RankDisk.reconstructed`** (open: `d.Reconstructed`).
   - It needs an induction on the degree: the Taylor coefficients of the actual chart and of `q`, `Λ`
     solve the same tangent, normal and binormal pivots as `triangular`.
   - The inputs are `velocity`, `strength`, `area`, `normalized` and `force`.
   - The actual `f m` is the coefficient added at degree `m`.
4. **`RankDisk.rows`** (open: `row m i = 0` for `2 ≤ m ≤ 4`).
   - With `reconstructed`, the curl of the actual pairing is `dρ ∧ dH`. It is flat at the axis by
     `bounds`, `transported` and `multiplier_mean`.

Proved from `IsStrengthDisk` alone (RankDiskPhysical, RankDiskAxis, RankDiskFrenet, RankDiskTilt,
RankDiskSelect):

- `central`: `a'(0) = -2I - P`.
- `regular`:
  - `k > 0`.
  - The Frenet data `k` and `τ`, and the tilt `s`, are `C^∞`.
  - The free coefficients `f m` are `C^∞` (`free_contDiff`, through the parametric lemma
    `contDiff_iteratedDeriv_param`).
- `periodic`: one turn of the axis is a period of `k`, `τ`, `s` and every `f m`. The proof uses
  `fibers`, through `X_shift` and `fderiv_X_shift`.
- `free`: each `f m` is `C^∞` and periodic.
- `riccati` from `row_one`, for every `b`:
  `row 1 0 = K (s' + h + b (s² + K⁻²)) + 2(τ - I)`.
- `transverse` (the `V` selection) from `reconstructed` alone.
  - `coeff (shape 4).L m 0 = selectFree m (before m)` for `2 ≤ m ≤ 4` (`coeff_shape_four_L`).
  - `Reconstructed.binormal` then gives `f m = selectFree m (before m)`. `InV` is not needed.
- `binormal` (the `L` time law) from `rows`.
  - For `b = 0`, the free change gives `row m 0 = initial m 0 + m K f'` (`row_zero_of_b`).

## Route

- **Split of the physical half.** It is split into a construction (`exists_gauged_disk`) and the
  equations that hold on *every* strength disk in the gauge (`hasRows_of_isStrengthDisk`).
- **Computing R₂₁.**
  - It is computed coefficient by coefficient with a calculus for degree ≤ 2 (RankDiskJet).
  - The tangent, normal and binormal solves of `before 2` are kept as atoms (RankDiskRecenter,
    `curl_two_one`).
  - The atoms are then moved into the differential ring `smooth J` of M201 (`QS.PressureRowModel`),
    where nested derivatives are `δ`-iterates.
  - With `δ(1/k) = -(1/k)² δk` and `δs = -h - 2(τ-I)/k²`, the identity closes by
    `field_simp; ring`. The third derivatives of `k` cancel.
  - `row 2 1 = initial 2 1`, since the free change has no `z` column for `b = 0`.
- **Tilt law.** It is the vanishing of the degree-one curl row, the `m = 1` case of the rows. This
  is a reformulation of the source's "curl at degree one in the diagonal gauge" in the language of
  `row`.

## Observations

- `change` needs neither `ContDiffOn f J` nor `l ∈ J`, and no regularity or tilt law. It holds for
  every `m ≥ 2`, not only for `m ≤ 4`.
- `recentered` uses from `RegularOn` only `isOpen`, `positive` and the smoothness of `k`, `τ` and `s`
  (not `free`). It holds on every open `J` with these.
- The periodicity in `HasPeriod.free` and `HasRows.free` holds for every `m` and every `b`.
- `HasRows.transverse` holds without `InV`: `f m = selectFree m (before m)` follows from
  `Reconstructed` in both orientations. In `L` it is trivial.
- Reusable lemmas:
  - `RankDiskOrder`: order calculus `HighOrder`/`LowDeg` for `Poly`.
  - `RankDiskJet`: degree ≤ 2 coefficient calculus (`cf_mul_*`, `cf_D`, `cf_degreePart`,
    `cf_integralV_*`, `homog2_eq`).
  - `RankDisk.Rep` and `Rep.deriv`: transfer from functions to `smooth J`.
  - `contDiff_iteratedDeriv_param`: parametric iterated partial derivatives are smooth.
  - Frenet periodicity and smoothness for any smooth periodic curve with `k > 0`
    (`curvature_/normal_/binormal_/torsion_periodic`, `*_contDiff`).
  - `X_shift`, `fderiv_X_shift`: the chart is periodic on the domain.
  - `coeff_shape_four_L`: later degrees do not change the `xᵐ` binormal coefficient.
- An independent symbolic check (sympy) was not possible here: writing `.py` files was denied in
  the sandbox. The Lean proofs are the check. The hand computation of R₂₁ is in `NOTES.md`.
