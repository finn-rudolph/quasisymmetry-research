# M323 result (session 2)

**GAP: none.**

Target (session 2): `QS.JoinShear.advance_first_variation_frame` in
`lean-pressure/QS/Proofs/IsodynamicJoinShearTransfer.lean`. This was the one named `sorry` lemma left
by session 1 (see `result_1.md`): M286 Lemma FV 7.4–7.5 with C.1, plus C.2 (F3).

## Per statement

* `QS.JoinShear.advance_first_variation_frame`: **proved**. Its statement is unchanged from
  session 1.
* So `QS.JoinShear.shear_formula` (M306's named lemma, frozen statement unchanged) is now
  **proved**, with no named lemmas left. `QS.IsodynamicJoinShear.proof` has no `sorryAx`.
* New named `sorry` lemmas: none. Inherited obligations: none.

I did not split the frame lemma into FV and (F3). Both parts are proved, so a split with my own
`T` and `k` was not needed. (F3) appears only as a 1D identity along the loop (`curv_point`),
whose orientation is fixed by `meridian_loop` (see route departure 2).

## Proof (all in `IsodynamicJoinShearTransfer.lean` unless noted)

The loop `γ_t(ϑ) = X t (u₀ + ϑk')` is written in the meridian half-plane:
`Γ(t, ϑ) = γ_t(ϑ)`, `φ₁ = ρ∘Γ` (`fvRho`), `φ₂ = ⟨Γ - o, e⟩` (`fvHeight`) and
`Ω = ω∘Γ` (`fvOmega`).

1. `fv_plane` (new module `IsodynamicJoinShearFV.lean`, together with `mixed_partials`): for any
   `Ω` and `C²` functions `φ₁, φ₂` of `(t, ϑ)`, the `t`- and `ϑ`-derivatives of `Ω|∂_ϑφ|` and of
   `Q = Ω⟨∂_tφ, ∂_ϑφ⟩/|∂_ϑφ|` (`fvQ`). It uses the symmetry of second derivatives.
2. `meridianSpeed_eq`: `|π_⊥ v| = √((⟨r⊥, v⟩/ρ)² + ⟨v, e⟩²)`, from the frame expansion
   `join_frame_expand` in `(r⊥, R, e)`. So `|π_⊥ γ'| = |∂_ϑφ|`. `fv_partials` gives the first
   partials of `φ₁, φ₂, Ω` through `DΓ`.
3. `fv_point` (pointwise Lemma FV at `t₀`):
   `∂_ϑ Q = ∂_t(Ω|∂_ϑφ|) - w (Xω - ℓk ω)|π_⊥ γ'|`. The facts used along the loop:
   * from `meridian_loop`: `∂_ϑφ₁ = μg/ρ`, `∂_ϑφ₂ = -μU`, `∂²_ϑφ₁`, `∂²_ϑφ₂ = μ²Pg`, with
     `g = ⟨G, e⟩`, `g' = μc'(x)`, `x' = 2μg`, `g² = cubic(x)` (`fv_loop_partials`);
   * `⟨G, ∂_tγ⟩ = w` (`leaf_alpha`, expanded in the frame);
   * Lagrange `|G|² = xF₀ - A² = (ρU)² + g²`;
   * `Dω(∂_tγ) = β̃ Dω(γ') + (w/|G|²) Dω(G)`. The remainder lies in the frame and is orthogonal to
     `r⊥` and `e`, so it is a multiple of `R`, and `Rω = 0` (`leaf_Romega`, `eq_zero_of_frame`);
   * `decomp_2d`: with `∂_ϑφ = l(-G_z, G_r)`, `l = -μ/ρ`, `G_r = ⟨r⊥, G⟩/ρ = ρU`, `G_z = g`;
   * (F3) `curv_point` / `curv_identity`: `G_r ∂²_ϑφ₁ + G_z ∂²_ϑφ₂ = |G|² ℓk |∂_ϑφ|²` with
     `ℓk = Px/G² + A²U/G⁴` (`field_simp; ring` after substituting `g² = cubic(x)`).

   `fv_algebra` closes the identity.
4. `fvQ_periodic`: `Q(t₀, 2π) = Q(t₀, 0)`. `X t` is `2π`-periodic along `k'` for every `t ∈ I`
   (`fv_periodic`, from the chart fibres). Then use `EventuallyEq.fderiv_eq` and
   `fderiv_comp_add_right`.
5. Assembly in `advance_first_variation_frame`: FTC for `Q` (`integral_eq_sub_of_hasDerivAt`).
   * Integrability of the left integrand: `advance_hasDerivAt_integral`, whose conclusion now
     also gives it.
   * Integrability of the right integrand: continuity. By `leaf_Xomega` and `meridian_loop` it
     equals `shearDensity(x) · |μ|√(xF₀ - A²)/√x`.

## Checks (branch M323, Lean revision `ef86feb`; origin/swarm has no `lean-pressure/` changes since the merge base)

* Cached build: `SW_MEM_GB=4 ../swarm/sw lean-pressure M323 lake build QS.Proofs.IsodynamicJoinShear`
  succeeded (5903 jobs), with no `sorry` warning.
* `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for:
  * `QS.IsodynamicJoinShear.proof`, `shear_formula`, `shear_formula_of`;
  * `advance_first_variation`, `advance_first_variation_frame`, `advance_hasDerivAt_density`,
    `advance_hasDerivAt_integral`;
  * `fv_point`, `fvQ_periodic`, `fv_plane`;
  * `meridian_loop`, `meridian_closure`, `profile_row_middle`, `leaf_Xomega`, `leaf_Romega`,
    `leaf_alpha`;
  * the session-1 list in `result_1.md`;
  * `QS.IsodynamicJoinGeometry.proof`.

## Route departures (from M286 7.4–7.5, Lemma FV, C.2)

1. There is no 3D frame `N, T, E` and no `dN_T`. Lemma FV is reduced to the meridian half-plane
   `(ρ, z)` with the parameters `(t, ϑ)`. The `β`-term is the `ϑ`-derivative of `fvQ`, the
   `E`-component (along `R`) drops out of `Dω` because `Rω = 0`, and `α = w/|G|` enters as
   `⟨G, ∂_tγ⟩ = w`.
2. (F3) is not derived from (N) `∇_B B = P G N_⊥`. On the loop it is the 1D identity `curv_point`,
   which uses `meridian_loop`'s ODE `x' = 2μg`, `g' = μc'(x)` and `g² = cubic(x)`, together with
   `z' = -μU`. The orientation is fixed in Lean: `∂_ϑφ = (-μ/ρ)(-G_z, G_r)` (`decomp_2d`), so no
   sign convention for `T` or `k` is needed.
3. Session-1 lemmas changed (own, non-frozen lemmas, all strengthened):
   * `meridian_loop` also exports `g = ⟨G, e⟩`, `z' = -μU` and `DX k' = μB + νR`.
   * `advance_hasDerivAt_integral` also exports integrability of the derivative integrand.

## Changes outside `IsodynamicJoinShearTransfer.lean`

* New module `QS/Proofs/IsodynamicJoinShearFV.lean`. It imports only Mathlib (not
  `AngularRigidity`). `IsodynamicJoinShearTransfer` imports it privately.
* No other files changed this session. `QS.contDiff_rotationField` (PropagateFlat) is reused.
  The lemmas whose statements mention `IsodynamicJoin.rperp` (imported privately) are
  `private`.

## Proposed changes to frozen statements

None.

## Observations

* `fv_point` needs only the data at `t₀` along the loop, plus `C²` of `Γ` near `t₀`. The
  hypotheses `hP`, `hA`, `hx₀`, `hroots` and `himg` of the frame lemma enter only through
  `meridian_loop` and through integrability (`A² < aF₀`).
* `DX k' = μB + νR` (the constant time change) is not needed for Lemma FV.
* Reusable lemmas:
  * `fv_plane` and `mixed_partials` (first variation of any weighted planar length);
  * `join_frame_expand` and `meridianSpeed_eq`;
  * `fvQ_periodic` / `fv_periodic`.
* Session 1 estimated about 100+ lines per part. The whole of session 2 is about 1100 lines,
  including the generic plane lemma.
* The lane ends at 18:15, about 2.5 h before the limit, because no named lemma remains.
