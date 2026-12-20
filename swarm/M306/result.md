# M306 result: J2 `QS.IsodynamicJoinShear`

**GAP: none found.**

## Statement

`QS.IsodynamicJoinShear` (frozen, `lean-pressure/QS/Statements/IsodynamicJoinShear.lean`) is
**proved except for named `sorry` lemmas**. The proof is `QS.IsodynamicJoinShear.proof` in
`QS/Proofs/IsodynamicJoinShear.lean`.

It uses one inherited obligation and three new ones, all geometric. Claim D is fully proved.

**Inherited.** `QS.IsodynamicJoinGeometry.proof` (J1, lane M305). The brief says to take it as given.

**New and open.** Each has an exact statement and the full J2 hypotheses.

1. `QS.JoinShear.meridian_closure` (`IsodynamicJoinShearGeometry.lean`) is closure of the
   meridian, `∫ (K - P x/2)/√(x - x₀) dt = 0`. This is M280 J1.6.4 in the variable `t`.
   *Open because* it needs the field-line geometry at the join: the meridian section closes and
   returns. That is the content of J1.6.4 and is not among J1's frozen conclusions. It needs L0 and
   Step A on the actual field.
2. `QS.JoinShear.profile_row_middle` (same file) is the `q₁` row of the profile equations (B),
   with the jets `Φ₁ = strengthJet`, `A₁ = pairingJet` and `K₁, P₁` solved from the other rows.
   This is M286 §§1–3 (L0, Lemma Cl, Steps A–B). The rows `q₂` and `q₀` are proved
   (`profile_rows`). *Open because* L0 and Step A need the actual field: a flux polynomial with a
   flat remainder from `HasFluxStrengthJet`, and the first integral to first order.
3. `QS.JoinShear.shear_formula` (same file) says `∃ κ ≠ 0`, shear `= κ · (C_Φ)`. This is M286 §4
   (Step C, Lemma FV, transfer 7.1–7.5, C.4 in `t`). *Open because* it is the geometric
   derivation of the shear from the rotation matching on the actual field. The generic tools are
   ready in `QS/Lib`: the azimuth lift, Lemma Cl and Chebyshev.

**Proved.** Step C′ (unit strength), the orientation lemma, and all of Claim D:
* 6.1: `exists_shapePath`, by the inverse function theorem. Vieta gives (V) at the roots
  (`unitJoin_shape`), the kernel of `D𝒱` is trivial with `det = 16 e m² (1+v-e)(1+v+e)`
  (`shape_kernel`), and Mathlib's `ContDiffAt.localInverse` on `ℝ × ℝ × ℝ` lifts the line;
* D0: Chebyshev, in `QS/Lib`;
* D1: `closureShape_deriv_v_pos`;
* D2/D3: `returnShape_eq_angle`, the D3.1–D3.3 lemmas and `shape_jacobian_pos`;
* Lemma T with D4(i): `lemmaT_closure`;
* Lemma T with D4(ii): `lemmaT_shear`, including its algebraic core `shear_pointwise`;
* D5: `deriv_e_ne_zero`;
* the assembly: `claimD_core`, `claimD_unit` (orientation) and `claimD` (C′);
* the J2 assembly in `QS/Proofs/IsodynamicJoinShear.lean`.

## Proof checks (lean-pressure README)

* Target: `swarm/sw lean-pressure M306 lake build QS.Proofs.IsodynamicJoinShear`, a cached
  build. It completed successfully (5751 jobs) at revision `ba55e0b`.
* `#print axioms` (run from a scratch file that imports the module):
  * `QS.IsodynamicJoinShear.proof`: `[propext, sorryAx, Classical.choice, Quot.sound]`.
    Its `sorryAx` comes only from J1 and the three geometric lemmas.
  * `QS.JoinShear.claimD`, `exists_shapePath`, `lemmaT_shear`, `lemmaT_closure`,
    `shape_jacobian_pos` and `closureShape_deriv_v_pos`: `[propext, Classical.choice, Quot.sound]`,
    with no `sorryAx`.
* Remaining `sorry` warnings:
  * `IsodynamicJoinShearGeometry.lean:25, 63, 119` (the three geometric lemmas);
  * none in `IsodynamicJoinShearClaimD.lean`;
  * the inherited `IsodynamicJoinGeometry.lean:5` (J1).
* Other checks:
  * No frozen file was changed. This lane changed only `QS/Proofs/IsodynamicJoinShear*.lean`,
    three new `QS/Lib` files and `swarm/M306/`.
  * No `native_decide` is used.
  * No proof module imports `QS.Proofs.AngularRigidity`.
* Not run: `check.sh`. Step 3 of the README gives it to the orchestrator.
* One option is raised: `shear_pointwise` needs `set_option maxHeartbeats 4000000` and takes
  about 50 s to elaborate. The whole module takes about 100 s.

## Where the route departs from the source (M286 `J2_leanready.md`, M280)

1. **Geometry and analysis are split.** `shear_transfer` is assembled from the three named
   geometric lemmas. The jets are explicit:
   * `Φ₁ = d/dt|∇s|²…/w` (`strengthJet`);
   * `A₁ = d/dt⟨…⟩/w` (`pairingJet`);
   * `K₁` and `P₁` are solved from the rows `q₀` and `q₂`.

   Only the middle row `q₁` is geometric input.
2. **All integrals are in the variable `t`**, with `x = (a+b)/2 + (b-a)/2 cos t`, as M286 REVIEW
   Important 3 asks. There are no improper integrals. For Θ̃, the half-angle variable `θ` is also
   used.
3. **Claim D is stated through the Jacobian ∂(Θ̃, Ĉ)/∂(e, v)** and partial derivatives. No
   function `v(e)` and no implicit function for the closure locus is needed. If the shear
   vanished, `(e₁, v₁)` would lie in the kernel of a matrix with positive determinant (D3), so
   `e₁ = 0`, which contradicts D5.
4. **Lemma T is proved in shape coordinates, not through M286's transport operator 𝒯 and `Q_g`
   in `ρ`.**
   * (V) is written in polynomial form: `4K = Pm(2-v)`, `P²m²(v²+4v+4e²) = 16`,
     `4A² = P²m³v(1-e²)` (`shape_poly`). It is differentiated along the shape path by eventual
     equality and `HasDerivAt.unique` (`shapePath_lin`).
   * Together with the unit rows (B′), this gives three relations. The coefficients come from
     computer algebra and are checked by `linear_combination`:
     * `m v e₁ + e(2+v) m₁ = 0`;
     * `m v₁(2+v) + m₁ v(1+v) - 2m e e₁ - 2e² m₁ = 0`;
     * `P m²(v² - 4e²) e₁ = 8e(v+2)`.
   * The pointwise identities then have explicit boundary terms:
     * *Closure* (`closure_pointwise`):
       `∂_e f·e₁ + ∂_v f·v₁ + (m₁/2m) f = d/dt[r sin t/√(1+v+e cos t)]` with
       `r = 2e₁ + 2e m₁/m`. Integrating gives `DĈ = -(m₁/2m) Ĉ`, which is `0` on the locus.
     * *Shear* (`shear_pointwise`, in the variable `θ`):
       `(shear integrand)·dt/dθ = P/2(∂_e R·e₁ + ∂_v R·v₁) + d/dθ[shearBoundary]`, where
       `shearBoundary = e₁(-(P³m²v²/8) sin θ/(√v(U-α)W) + P/(2(e²-1)) √v sin θ/W)`,
       `α = A²/m` and `W = √(v+U)`. The second summand comes from the `e`-dependence of the
       substitution `t(θ; e)`.
   * The proof of `shear_pointwise` solves for the jets and writes `m = sm²`, `v = sv²`,
     `U = W² - v`, with `cos θ` expressed through `U`. The identity is then polynomial modulo the
     single relation `P²m²(v²+4v+4e²) = 16`. The cofactor is one line, computed by
     `check/shear_pointwise_cert.py` from the goal Lean prints (`check/shear_pointwise_goal.txt`).
5. **D1 needs only the non-strict** weighted Chebyshev inequality.
6. **D3.1** is proved by a pointwise identity with `q* = 1 + v/2` and positivity on `(0, π/2)`.
   No strict Chebyshev is needed.
7. **D3.2** uses the arccos substitution with `integral_comp_mul_deriv''`. It is generalized as
   `integral_halfAngle`, which holds for any integrand in `cos t`.
8. **The normalization of B4.5 §1(ii)** (this lane's job) is not imposed on the field. J1's numbers
   `w, P, A, F₀, K, x₀, a, b` enter directly, and `w > 0` is not needed. C′ rescales to unit
   strength with `λ = F₀^{-1/2}`. The orientation lemma covers `P < 0` with
   `(K, P, A₁) ↦ -(K, P, A₁)` and `A < 0` with `(A, A₁) ↦ -(A, A₁)`. Under these maps the cubic,
   the rows, the closure integral and the shear integral transform correctly (all proved).

## Proposed changes to frozen statements

None.

## Observations

* **Hypotheses not needed or stronger conclusions.**
  * `lemmaT_shear` needs no closure hypothesis.
  * Lemma T for the closure holds off the locus as `DĈ(e₁, v₁) = -(m₁/2m) Ĉ`.
  * The unit rows (B′) determine `θ₁` uniquely, since the determinant `2A(2K - A²P)` is nonzero.
    So `(m₁, e₁, v₁)` are explicit; for example `e₁ = 8e(v+2)/(P m²(v² - 4e²))`.
  * On the J1 data, `v < 2e` is equivalent to `2K > A²P`, which follows from `A² < a < 2K/P`.
* **`exists_shapePath`.** The Vieta relations `4K = Pσ₁`, `4K² - 4 = P²σ₂`, `4A² = -P²σ₃` come
  from the three root equations by Lagrange interpolation, with multipliers checked by
  `linear_combination` after cancelling the Vandermonde factor. `D𝒱` is shown injective along the
  path `p₀ + t w` with the same linearization (`shape_lin_core`) that gives Lemma T; the
  `LinearEquiv.ofInjectiveEndo` of `fderiv` then supplies the `≃L` that the IFT needs.
* **Reusable lemmas.**
  * `QS/Lib/ChebyshevIntegral.lean`: the Chebyshev covariance inequality, in plain, strict,
    weighted and interval-integral forms.
  * `QS/Lib/ClosureTransfer.lean`: Lemma Cl (iterated derivatives agree on the closure).
  * `QS/Lib/AzimuthLift.lean`: a C¹ azimuth lift of a nonvanishing C¹ curve in ℂ.
  * `QS.JoinShear.integral_halfAngle`.
  * The way the derivatives are extracted (eventual polynomial identity plus `HasDerivAt.unique`)
    avoids the chain rule through `√`.
* **Lean notes.**
  * `HasDerivAt.mul`, `Continuous.mul` and the like now state Pi products. The `fun_mul` and
    `fun_add` variants keep lambda forms.
  * In a non-module scratch file, `fun_prop` inside `Continuous.div (by fun_prop) …` can unfold
    real arithmetic to Cauchy sequences. Explicit `have`s avoid this.

## Evidence (in git, `swarm/M306/check/`)

* `lemmaT_check.py` / `.txt` (sha256 `f854a022…62505`): a 30-digit mpmath check of the
  statements of `lemmaT_shear` and `lemmaT_closure` on and off the closure locus, together with
  the signs in D1, D3.1 and D3 and `e₁ ≠ 0`. Result: `ALL OK`.
* `shear_pointwise_check.py` / `.txt` (`663b3eb0…8b4`): a 40-digit check of `shear_pointwise` and
  of the derivative of `shearBoundary`, with the Lean definitions transcribed literally. Worst
  residual `1.8e-38`; `ALL OK`.
* `shear_pointwise_cert.py`, `shear_pointwise_goal.txt` (`6c62c49a…37a3`) and
  `shear_pointwise_cert.txt` (`1b0812cc…dd6`): the cofactor of the last step of
  `shear_pointwise`, with exact division and remainder 0.
* `ift_cert.py` / `ift_cert.txt` (`63160b7f…32e9`): the Vieta multipliers (expanded, `True`)
  and the determinant and adjugate cofactors of the kernel of `D𝒱` used in `shape_kernel`.
* `lt_poly.py`: the cofactors of `shape_lin` and `shape_lin_e`.
* `lt_shape.py`, `lt_lin.py`, `lt_shear*.py`: the search for the relations and the boundary
  terms.
