# M323 result

**GAP: none.**

Target (brief): `QS.JoinShear.shear_formula` in `lean-pressure/QS/Proofs/IsodynamicJoinShearGeometry.lean`
(M306's named lemma; M286 `J2_leanready.md` §4 Step C, Lemma FV, transfer 7.1–7.5, C.4).

## Per statement

* `QS.JoinShear.shear_formula`: **proved except for one named `sorry` lemma**,
  `QS.JoinShear.advance_hasDerivAt_density` (`QS/Proofs/IsodynamicJoinShearTransfer.lean`).
  The frozen statement is unchanged; its body is `shear_formula_of ...` (with `κ = ς w³/(π |P|)`).
  * `advance_hasDerivAt_density` (M286 7.4–7.5, Lemma FV with C.1–C.3) is open:
    `Θ'(t₀) = w ∫₀^{2π} shearDensity(x) |π_⊥ γ'| dϑ`. It needs differentiation of `Θ` under the
    integral in `t` (joint C¹ of the integrand near `{t₀} × [0, 2π]`, a tube argument for the
    nonvanishing of `ρ`, `|B × Z|`, `|π_⊥ γ'|`), and then the first-variation computation along
    `∂_t γ = αN + βT + εE` on `S₀` (the `β`-term a `ϑ`-derivative of a periodic function, the
    `E`-term zero by Cl) with the C.2 identities of the J1 data. The C.3 algebra
    (`shearNumerator`) is in place. This is a differential-geometric computation of its own,
    larger than the time left.
  * Everything else is proved, `#print axioms` = `[propext, Classical.choice, Quot.sound]`:
    7.1–7.2 (`hasDerivAt_rotation_quotient`), 7.3 (`advance_eq_rotation`, from
    `advance_known_leaf`, `winding_integral`, `advance_continuousOn`), 7.5 (Lemma Cl in one
    variable, `hasDerivAt_eq_of_eqOn_left`), C.4 (`meridian_integral` from `meridian_loop`,
    `meridian_same_orbit`, `loop_return_height`, `loop_integral`), assembly (`shear_formula_of`).

Inherited obligations (not this lane): `QS.JoinShear.meridian_closure` and
`QS.JoinShear.profile_row_middle` (M322). On branch M322 `meridian_closure` is proved and
`profile_row_middle` is reduced to `first_integral_jet`; M322 is not merged here (its STATUS
did not yet report both done). `QS.IsodynamicJoinGeometry.proof` (J1) has no `sorryAx`.

## Checks (branch M323, after merging origin/swarm)

* Cached builds: `lake build QS.Proofs.IsodynamicJoinShear` (5893 jobs) and
  `QS.Proofs.IsodynamicJoinShearLoop`: success. `sorry` warnings only at
  `IsodynamicJoinShearTransfer.lean` (`advance_hasDerivAt_density`) and M322's two lemmas in
  `IsodynamicJoinShearGeometry.lean`.
* `#print axioms`: `QS.IsodynamicJoinShear.proof`, `shear_formula`, `shear_formula_of`,
  `advance_hasDerivAt`: `[propext, sorryAx, Classical.choice, Quot.sound]`;
  `advance_eq_rotation`, `advance_known_leaf`, `advance_continuousOn`, `winding_integral`,
  `meridian_loop`, `meridian_integral`, `meridian_same_orbit`, `loop_return_height`,
  `loop_integral`, `boozerRow_rotation`, `exists_complement`, `hasDerivAt_rotation_quotient`,
  `hasDerivAt_eq_of_eqOn_left`, `QS.IsodynamicJoinGeometry.proof`:
  `[propext, Classical.choice, Quot.sound]`.

## Route departures (from M286 §4 and §7)

1. Rotation number `q_B = -c(k')/c(k)` in the basis `(k', k)`, `k = (N, M)`, `k' = (i, j)` with
   `iM - jN = 1` (Bézout). Binet–Cauchy gives `c₁c₂' - c₂c₁' = c(k)² q_B'` directly; no first
   row `b`, no `D`, no `y` (M286 7.1–7.2).
2. The advance `Θ(t) = ∫₀^{2π} ω(γ_t) |π_⊥ γ_t'|` with the 3D `meridianSpeed`
   `|π_⊥ v| = √(|v|² - ⟨R, v⟩²/|R|²)` (= `|Γ'|` of the projected curve), no meridian-plane chart.
3. 7.3 without field-line ODEs: on a known leaf `DX(k' + q_B k) = (β/|B|²) B` because the second
   row vanishes on `k' + q_B k`; so `γ_t' = (β/|B|²)B - q_B R` and pointwise
   `|β| ω |π_⊥ γ_t'| = β (⟨γ_t', R⟩/ρ² + q_B)`. The winding `∫⟨γ', R⟩/ρ² ∈ 2πℤ` comes from
   `QS.exists_azimuth_lift` applied to the projection of `γ_t` to the plane `⊥ e`. No
   R-invariance of `A/(|B|²ρ²)` and no `div Z` are needed.
4. On `S₀` the time change is constant: `DX k' = μB + νR` with constants `μ, ν` (Boozer rows and
   J1's `tangent_decomp`), `μ ≠ 0` from `det(k', k) = 1`.
5. C.4 in one variable without ODE uniqueness or a complex lift: the angle `φ = φ₀ + ∫ω` with
   `⟨(C, S), (cos φ, sin φ)⟩ = 1` (`loop_angle`). The first return (the loop covers the oval once)
   is proved, not assumed: the height `z = ⟨γ - o, e⟩` has `z' = -μ(K - P x/2)`, a function of
   the angle, so it returns with `(x, q)` (`loop_return_height`); equal `(ρ, z)` on `S₀` put two
   points on one `Z`-orbit (Rodrigues form of the `R`-flow, `rot_orbit_eq`), and the fibres of
   `X t₀` with `det(k', k) = 1` force `ϑ ∈ 2πℤ` (`meridian_same_orbit`). J1's planar uniqueness
   (`planar_reflect`) is not needed.

## Changes outside the new modules

* `QS/Proofs/IsodynamicJoinShearGeometry.lean`: one `import` and the body of `shear_formula`.
* `QS/Proofs/IsodynamicJoinGeometry.lean` (J1): `public` on `rot_eq_on_join`, `bracket_on_join`,
  `inner_fderiv_G_B`, `tangent_decomp`; statements and proofs unchanged. M322 also makes
  `rot_eq_on_join` public (identical line) and edits the imports of
  `IsodynamicJoinShearGeometry.lean`; merging M322 and M323 needs both import lines kept.

## Proposed changes to frozen statements

None.

## Observations

* `HasFluxStrengthJet B X t₀ 1` suffices for the whole transfer (`shear_formula_of` takes order 1).
* `hA : A ≠ 0` is not used by `shear_formula_of` (linter).
* The time change of the meridian loop is constant on the join (`DX k' = μB + νR`).
* Reusable: `loop_integral` (integral of any continuous `H(x)` over one period of the planar
  system), `loop_return_height`, `meridian_integral` (general `h`), `winding_integral`,
  `rot_orbit_eq`, `axis_frame`, `meridian_same_orbit`, `advance_known_leaf`.
