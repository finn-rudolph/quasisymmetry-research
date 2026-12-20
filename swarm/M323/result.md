# M323 result

**GAP: none.**

Target (brief): `QS.JoinShear.shear_formula` in `lean-pressure/QS/Proofs/IsodynamicJoinShearGeometry.lean`
(M306's named lemma; M286 `J2_leanready.md` §4 Step C, Lemma FV, transfer 7.1–7.5, C.4).

## Per statement

* `QS.JoinShear.shear_formula`: **proved except for one named `sorry` lemma**,
  `QS.JoinShear.advance_first_variation_frame` (`QS/Proofs/IsodynamicJoinShearTransfer.lean`).
  The frozen statement is unchanged; its body is `shear_formula_of ...` (with `κ = ς w³/(π |P|)`).
  * `advance_first_variation_frame` is open. It is M286 Lemma FV (7.4–7.5, C.1) together with
    C.2 (F3). Statement: `∫₀^{2π} ∂_t[ω(γ_t)|π_⊥ γ_t'|]_{t₀} dϑ =
    w ∫₀^{2π} (Xω - ω(P x/G² + A² U/G⁴))(γ_{t₀}) |π_⊥ γ_{t₀}'| dϑ`, where `X = G/|G|²`,
    `G = B × Z`, `U = K - P x/2`, `G² = x F₀ - A²` and `x = ρ²`. Two things are missing:
    1. The pointwise first variation along `γ_t = X t (u₀ + ϑk')`. This needs the frame
       `N = G/|G|`, `T = E × N`, `E` and the split `∂_t γ = αN + βT + εE`. The term `-αk|σ|`
       comes from `dN_T`. Three ingredients are already proved:
       * `α = w/|G|` (`leaf_alpha`: `⟨G, ∂_t X⟩ = w`);
       * the integral of the `β`-term, a `ϑ`-derivative of a periodic function, vanishes
         (`integral_deriv_periodic`);
       * the `E`-term is `0` because `Rω = 0` on the join (`leaf_Romega`).

       What is missing is the variation of the projected speed `∂_t|π_⊥ γ'|` (second
       derivatives of `X`, the frame and `dN_T`) and putting the pieces together.
    2. (F3) `ℓk = P x/G² + A²U/G⁴`. It comes from (N), `∇_B B = P G N_⊥` on `S₀` (the C.2
       remark), and needs the curvature `k = ⟨D_T T, N⟩` of the meridian level line.

    Each is a differential-geometric computation of its own, roughly 100+ lines (M286 estimates
    about 100 lines for FV with `dN_T`). At 17:22 about 40 minutes remained before the end checks,
    which is clearly too little for either, so the lane stopped there. I did not split the lemma
    into FV and (F3): that would need my own definitions of `T` and `k`, and an orientation slip
    there would make a named lemma false.
  * The rest of FV/C.2/C.3 is proved:
    * `advance_hasDerivAt_integral`: `Θ` is differentiable under the integral sign at `t₀`
      (tube lemma, joint C¹ of the integrand, dominated derivative).
    * `advance_hasDerivAt_density`: `Θ'(t₀) = w ∫ shearDensity · speed`, from FV.
    * `advance_first_variation`: the FV integrand in `x`, from `advance_first_variation_frame`
      and `leaf_Xomega`.
    * `leaf_Xomega`: C.3 on the join. `Xω - ω(Px/G² + A²U/G⁴) = shearDensity(x)`, by the
      quotient rule for `ω = ⟨B,Z⟩/(ρ|G|)` with `X⟨B,Z⟩ = A₁`, `Xρ = ρU/G²` and
      `X|G| = X(G²)/(2|G|)`.
    * `leaf_XG2`: C.2 (F2), `X(G²) = F₀ Xx + xΦ₁ - 2AA₁`, from Lagrange, `DZ = DR` on the
      join, `∇F = λ_F ∇s` and `∇⟨B,Z⟩ = λ_A ∇s`.
    * `inner_gradient_xsq`: C.2 (F1).
    * `leaf_Romega` (`Rω = 0` on `S₀`) and `leaf_alpha` (`⟨G, ∂_t X⟩ = w`): ingredients of FV.
    * `leaf_gradient_pairing`.
    * `shear_algebra`: C.3, `field_simp; ring`.
    * `shearDensity_eq`, `advanceDensity_eq` and `leaf_shear_integrand`.
  * Everything else is proved, with `#print axioms` = `[propext, Classical.choice, Quot.sound]`:
    * 7.1–7.2: `hasDerivAt_rotation_quotient`.
    * 7.3: `advance_eq_rotation`, from `advance_known_leaf`, `winding_integral` and
      `advance_continuousOn`.
    * 7.5: Lemma Cl in one variable, `hasDerivAt_eq_of_eqOn_left`.
    * C.4: `meridian_integral`, from `meridian_loop`, `meridian_same_orbit`,
      `loop_return_height` and `loop_integral`.
    * Assembly: `shear_formula_of`.

Inherited obligations: none remain. M322 is merged (its STATUS 17:01 says done):
`QS.JoinShear.meridian_closure` and `QS.JoinShear.profile_row_middle` are proved there and have no
`sorryAx`. The only obligation left under `QS.IsodynamicJoinShear.proof` is the new named lemma
`advance_first_variation_frame` of this lane.

## Checks (branch M323, after merging origin/swarm and M322)

* Cached build: `lake build QS.Proofs.IsodynamicJoinShear` succeeded (5901 jobs). The only `sorry`
  warning is `IsodynamicJoinShearTransfer.lean:801` (`advance_first_variation_frame`).
* `#print axioms`:
  * `[propext, sorryAx, Classical.choice, Quot.sound]`: `QS.IsodynamicJoinShear.proof`,
    `shear_formula`, `shear_formula_of`, `advance_first_variation`,
    `advance_first_variation_frame` and `advance_hasDerivAt_density`.
  * `[propext, Classical.choice, Quot.sound]`: `meridian_closure`, `profile_row_middle`,
    `advance_hasDerivAt_integral`, `advance_eq_rotation`, `advance_known_leaf`,
    `advance_continuousOn`, `winding_integral`, `meridian_loop`, `meridian_integral`,
    `meridian_same_orbit`, `loop_return_height`, `leaf_Xomega`, `leaf_XG2`, `leaf_Romega`,
    `leaf_alpha`,
    `leaf_shear_integrand`, `shear_algebra`, `inner_gradient_xsq`, `integral_deriv_periodic` and
    `QS.IsodynamicJoinGeometry.proof`.

## Route departures (from M286 §4 and §7)

1. The rotation number is `q_B = -c(k')/c(k)` in the basis `(k', k)`, with `k = (N, M)`,
   `k' = (i, j)` and `iM - jN = 1` (Bézout). Binet–Cauchy gives `c₁c₂' - c₂c₁' = c(k)² q_B'`
   directly, with no first row `b`, no `D` and no `y` (M286 7.1–7.2).
2. The advance is `Θ(t) = ∫₀^{2π} ω(γ_t) |π_⊥ γ_t'|`, using the 3D `meridianSpeed`
   `|π_⊥ v| = √(|v|² - ⟨R, v⟩²/|R|²)` (= `|Γ'|` of the projected curve). There is no
   meridian-plane chart. So `Γ` of Lemma FV is not in a half-plane, and the Lean FV
   (`advance_first_variation_frame`) has the extra `E`-component of `∂_t γ`. It vanishes because
   `Rω = 0` on the join.
3. 7.3 uses no field-line ODEs. On a known leaf `DX(k' + q_B k) = (β/|B|²) B`, because the second
   row vanishes on `k' + q_B k`. So `γ_t' = (β/|B|²)B - q_B R`, and pointwise
   `|β| ω |π_⊥ γ_t'| = β (⟨γ_t', R⟩/ρ² + q_B)`. The winding `∫⟨γ', R⟩/ρ² ∈ 2πℤ` comes from
   `QS.exists_azimuth_lift`, applied to the projection of `γ_t` to the plane `⊥ e`. Neither the
   R-invariance of `A/(|B|²ρ²)` nor `div Z` is needed.
4. On `S₀` the time change is constant: `DX k' = μB + νR` with constants `μ, ν` (from the Boozer
   rows and J1's `tangent_decomp`), and `μ ≠ 0` from `det(k', k) = 1`.
5. C.4 is done in one variable, with no ODE uniqueness and no complex lift. It uses the angle
   `φ = φ₀ + ∫ω` with `⟨(C, S), (cos φ, sin φ)⟩ = 1` (`loop_angle`). The first return (the loop
   covers the oval once) is proved, not assumed:
   * The height `z = ⟨γ - o, e⟩` has `z' = -μ(K - P x/2)`, a function of the angle, so it
     returns together with `(x, q)` (`loop_return_height`).
   * Equal `(ρ, z)` on `S₀` put two points on one `Z`-orbit (the Rodrigues form of the `R`-flow,
     `rot_orbit_eq`).
   * The fibres of `X t₀` with `det(k', k) = 1` then force `ϑ ∈ 2πℤ` (`meridian_same_orbit`).

   J1's planar uniqueness (`planar_reflect`) is not needed.
6. C.3 is applied to `Xω` directly, by the quotient rule (`leaf_Xomega`), not to `X log ω`.

## Changes outside the new modules

* `QS/Proofs/IsodynamicJoinShearGeometry.lean`: one `import` and the body of `shear_formula`. In the
  merge with M322, both sides' imports are kept.
* `QS/Proofs/IsodynamicJoinGeometry.lean` (J1): `public` on `rot_eq_on_join`, `bracket_on_join`,
  `inner_fderiv_G_B` and `tangent_decomp`; statements and proofs unchanged. M322 makes
  `rot_eq_on_join` public too, and the merge was clean.

## Proposed changes to frozen statements

None.

## Observations

* `HasFluxStrengthJet B X t₀ 1` suffices for the whole transfer (`shear_formula_of` takes order 1).
* `hA : A ≠ 0` is used only in C.3 (`leaf_Xomega`).
* The time change of the meridian loop is constant on the join (`DX k' = μB + νR`).
* These lemmas are reusable:
  * `loop_integral`: the integral of any continuous `H(x)` over one period of the planar system.
  * `loop_return_height`, `meridian_integral` (general `h`) and `winding_integral`.
  * `rot_orbit_eq`, `axis_frame`, `meridian_same_orbit` and `advance_known_leaf`.
  * `leaf_XG2` and `leaf_gradient_pairing`: normal derivatives on `S₀` from the 1-jet.
  * `integral_deriv_periodic`.
