# M244 result — `QS.RankDisk.row_one`, the physical tilt equation of 12

No GAP. No frozen statement changed, none proposed. `check.sh` PASS on the last Lean commit.

## Per statement

**`QS.RankDisk.row_one` ([RankDiskPhysical.lean:107](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L107)):
proved.** Its axioms are `propext`, `Classical.choice` and `Quot.sound` (`#print axioms`; the check's
axiom audit agrees). The statement is unchanged. Its hypotheses are `IsStrengthDisk` and the diagonal
gauge `jet H 1 1 = 0`. There is no branch hypothesis, so the one theorem covers both kernel
orientations, V and L.

What follows from it:
- `QS.RankDisk.riccati` (the `riccati` field of `HasRows`) is now proved too. The proof is unchanged
  and uses M225's `riccatiOn_of_row_one`.
- `QS.RankOneDisk.proof` now depends only on `exists_gauged_disk`, `reconstructed` and `rows`. So does
  the 12-part of `QS.RankOneCircle.proof`.

`swarm/sw lean-pressure M244 check.sh` on the last Lean commit `9cab4a7`, a clean tree, gave
**PASS**, exit 0. No comparator was run, because statement 12 is not complete.

## Route

`row_one_eq` and M225's `cfg_E₂U₁_10` and `cfg_E₁U₁_01` turn `row 1 0` into a scalar:
`K(h + bs² + s' + τ/K) − I − (−b/K − τ + I)`, with `K = k²`. This vanishes exactly when the physical
tilt equation holds:

  `2Λ(0) = K s' + 2τ + H_xx K + H_yy (K⁻¹ + s² K)`
  ([`tilt_center`](../../lean-pressure/QS/Lib/RankDiskFrameCurl.lean#L156)).

The jets enter as second derivatives: `h = 2·jet H 2 0 = H''(e₁,e₁)`, `b = H''(e₂,e₂)` and
`jet H 1 1 = H''(e₁,e₂)` (RankDiskFrameJet).

I prove the tilt equation directly at the center `(l, 0)` of each slice. I do not use the polynomial
recurrence. Let `W = (1+x)² X_*(Y)` (`chartField`). On the domain, `velocity` says `W = B ∘ X`.

1. **Field and speed on the axis.**
   - `W(l,0) = X_l = T`, using `q(0) = 1` and `dH(0) = 0`.
   - `dq(0) = 0` ([`fderiv_speed_center`](../../lean-pressure/QS/Lib/RankDiskFrameAxis.lean#L136)).
     It comes from `normalized`. The function `a` is only differentiable from the right at 0. But
     `H ≥ 0` near 0 (`H_range`) and `dH(0) = 0`, so the one-sided chain rule
     (`HasFDerivWithinAt.comp_hasFDerivAt`) gives `d(a∘H)(0) = 0`.
2. **Tangency.** `covariant_x` and `covariant_y` at the center give `X_x, X_y ⊥ T`.
3. **Strength.** Differentiating `|W|² = (1+x)²` at the center gives
   `⟪X''(v, e_l), T⟫ = −v_x` ([`inner_second_tangent`](../../lean-pressure/QS/Lib/RankDiskFrameAxis.lean#L246)).
4. **Normal components.** Differentiate `⟪X_x, T⟫ = 0` along the axis, with `T' = kN` and the symmetry
   of `X''`. This gives `⟪X_x, N⟫ = 1/k` and `⟪X_y, N⟫ = 0`.
5. **Binormal components.** `area` at the center gives `⟪X_y, L⟫ = k`. Hence
   [`X_x = N/k + s k L`](../../lean-pressure/QS/Lib/RankDiskFrameAxis.lean#L395) and
   [`X_y = k L`](../../lean-pressure/QS/Lib/RankDiskFrameAxis.lean#L404) on the axis.
6. **Curl at the center**
   ([`curl_center`](../../lean-pressure/QS/Lib/RankDiskFrameCurl.lean#L47)). Take `∂_y` of
   `covariant_x` minus `∂_x` of `covariant_y`, using the symmetry of `X''` and of `H''`. This gives
   `2Λ(0) = ⟪∂ₗX_x, X_y⟫ − ⟪∂ₗX_y, X_x⟫ + h|X_y|² + b|X_x|²`.
   - The `ρ` terms drop out because `ρ(l,0) = 0`. That follows from `bounds` at order 0, power 1
     ([`multiplier_center`](../../lean-pressure/QS/Lib/RankDiskFrameAxis.lean#L128)).
7. **Frenet–Serret for varying curvature** (RankDiskFrame). It gives
   `⟪∂ₗX_x, X_y⟫ = K s' + s k k' + τ` and `⟪∂ₗX_y, X_x⟫ = −τ + s k k'`.

Departure from the plan in M225's docstring: the polynomial degree-one reconstruction ("the actual
linear shape is `(x, z, 0)`, `q = 1 + O(2)`, `Λ = I + O(1)`") is not needed for `row_one`. The scalar
row is compared with the physical identity directly. I proved that reconstruction separately as a
helper (below).

## Frame lemmas for the higher-order reconstruction (new helpers, all proved, no `sorry`)

| File | Content |
|---|---|
| `RankDiskFrame` | Frenet–Serret for a smooth unit-speed curve with `k > 0` that may vary: `T' = kN`, `N' = −kT + τL`, `L' = −τN`. Also the orthonormality of `(T,N,L)`, `frame_sum` and `L × T = N`. The constant-curvature `HasConstantFrenetData.*` did not suffice. |
| `RankDiskFrameJet` | Derivatives along coordinate lines. The order-2 jets `jet G 2 0`, `0 2` and `1 1` as values of `fderiv (fderiv G) 0`. |
| `RankDiskFrameAxis` | Smoothness and symmetry of `X''`. The differential of `B∘X` at the center (`fderiv_chartField_center`). `B∘X = T`, `dq(0) = 0` and `ρ = 0` on the axis. The center derivatives of `strength`, `covariant_x` and `covariant_y`. The first-order frame `X_x = N/k + skL`, `X_y = kL`. |
| `RankDiskFrameCurl` | `curl_center`, the axial derivatives of the frame components, `tilt_center`. |
| `RankDiskFrameLinear` | The sheared derivatives `∂ₓX = N/k` and `∂_zX = kL` at the axis. The degree-≤1 jets of `normal`, `binormal`, `tangent`, `q ∘ unshear` and `Λ ∘ unshear`. |
| `RankDiskFrameMatch` | [`matches_linear`](../../lean-pressure/QS/Lib/RankDiskFrameMatch.lean#L39): every entry of total degree ≤ 1 of `RankOne.Disk.Reconstructed` holds on every strength disk. This covers the three components (from `shaped_shape`), `longitudinal` (from `cfg_q_*`) and `lambda` at degree 0. It is the base of the induction that `reconstructed` needs. |

## The remaining open lemmas (unchanged, preserved with their consumers)

1. **`exists_gauged_disk`** ([RankDiskPhysical.lean:35](../../lean-pressure/QS/Lib/RankDiskPhysical.lean#L35)).
   - Statement: from the filling of 41, the core data of 05 and the rank-one signature, there are a
     `DiskScale` and a `Disk` with `Covers`, `jet H 1 1 = 0` and `InV ∨ InL`.
   - Used by: `QS.RankOneDisk.proof`, which needs a disk.
   - Needs: the whole normalized chart construction. That is the units, the chart from the action,
     the profiles `a`, `p`, `q`, `Λ`, `ρ`, then the gauge and the orientation. See M225's report and
     review §1.
2. **`reconstructed`**: `d.Reconstructed` for a gauged strength disk with a branch.
   - Used by: `reconstruction`, and through it `hasRows_of_isStrengthDisk`, for the fields
     `reconstructed` and `transverse`.
   - Needs: an induction on the degree `m = 2, 3, 4`. The base, degree ≤ 1, is now `matches_linear`.
   - At each degree:
     - tangent `w_m` from `covariant_x/y`, since the `ρ dH` part is flat;
     - normal `n_m` from `strength`;
     - binormal `v_m` from `area`, up to `f_m xᵐ`;
     - then `q_m` from `normalized` and `Λ_m` from `force`.
   - Identifying `f_m` in V needs the trial-column argument of M225's review §3.
3. **`rows`**: `row m i = 0` for `2 ≤ m ≤ 4`.
   - Used by: `reconstruction`, for the `rows` field and the L time law.
   - Needs: `reconstructed`, and the fact that the actual curl `d_⊥E = d_⊥(ρ/F) ∧ d_⊥H` is flat on the
     axis (M225 review §4).
   - `curl_center` is the `m = 1` instance of this argument done by hand. Higher `m` need the Taylor
     coefficients from `reconstructed`.

## What I noticed

- **Hypotheses not needed for `row_one`.** `force`, `covariant_l`, `transported`,
  `multiplier_mean`, `multiplier_periodic`, `fibers`, `closed_axis`, `strict`, `equilibrium`,
  `pressure_*`, `pairing_pos`, `speed_pos` and `strength_pos`.
  - From `pairing_smooth` the proof uses only the right derivative at 0. From `bounds` it uses only
    `ρ = 0` on the axis.
  - `Λ = I + O(1)` is used only as `Λ(0) = I`, which is the definition of `I`.
- **Where the diagonal gauge enters.** It enters once, in `curl_center`. Without it the curl has the
  extra term `−2 H_xy ⟪X_x, X_y⟫ = −2 H_xy s K`, so the tilt law would read
  `Ds = −h − b(s² + K⁻²) − 2(τ−I)/K + 2 H_xy s`.
  - The frozen polynomial `potential` has no `xy` term, so the gauge is genuinely needed for
    `row 1 0` as frozen.
  - This is not a defect.
- **Checks of the tilt law.** It agrees with the source's displayed `Ds`. On the witnesses
  (`k = 1`, `τ = s = 0`, `I = 1/2`) it gives `Ds = −h − b + 1 = 0` in both gauges, V (`h,b = 0,1`)
  and L (`h,b = 1,0`).
- **Reusable lemmas.**
  - Frenet–Serret for varying curvature (`RankDisk.Frame.*`).
  - `Frame.jet_two_zero`, `jet_zero_two`, `jet_one_one`.
  - `fderiv_speed_center`, which shows how to handle a profile that is smooth only from the right.
  - `multiplier_center`.
  - `matches_linear`.
- **Lean pitfall.** `(1, 0, 0)` and `(1, (0 : ℝ × ℝ))` are definitionally but not syntactically equal.
  A `simpa`/`exact` that has to unify them can hit the 200000-heartbeat limit, because `fderiv` is
  not exposed. Rewrite with `show ((1, 0, 0) : ℝ × ℝ × ℝ) = ((1 : ℝ), (0 : ℝ × ℝ)) from rfl` instead.
- **Permissions.** In this session, `swarm/sw` with an environment prefix (`SW_CORES=… swarm/sw …`) and
  heredoc writes were denied. Plain `swarm/sw lean-pressure M244 …` ran on the lane's cores with a
  4096 MB cap.
