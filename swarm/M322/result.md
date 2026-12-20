# M322 result: J2's `meridian_closure` and `profile_row_middle`

Lane M322 (proof writer). Targets in `lean-pressure/QS/Proofs/IsodynamicJoinShearGeometry.lean`
(M306): `QS.JoinShear.meridian_closure` and `QS.JoinShear.profile_row_middle`.
Revision: see the commit that adds this file (last code commit `0df3c5d`; branch M322, with
`origin/swarm` merged at `79fea43`).

**No GAP.** Both statements are proved with no `sorry` and no new named lemma.

## Per statement

| statement | status | `#print axioms` |
|---|---|---|
| `QS.JoinShear.meridian_closure` | **proved** | `[propext, Classical.choice, Quot.sound]` |
| `QS.JoinShear.profile_row_middle` | **proved** | `[propext, Classical.choice, Quot.sound]` |

The supporting lemmas have the same three axioms: `closureIntegral_of_curve`,
`profile_rows_geom`, `first_integral_jet`, `fderiv_fderiv_fluxRemainder`, `kappa_force_jet`,
`kappa_rotation_jet`, `kappa_normal_const_of_jets`. The same holds for the J1 lemmas I touched:
`QS.IsodynamicJoin.meridian_curve`, `rot_eq_on_join`, `gradient_eq_deriv_smul`, and
`QS.IsodynamicJoinGeometry.proof`.

**Obligations.** New obligations: none. Inherited: `QS.JoinShear.shear_formula` (M306's named
lemma, lane M323) is still `sorry`, so `QS.IsodynamicJoinShear.proof` still shows `sorryAx`. In the
rebuilt modules it is the only `declaration uses 'sorry'` warning.

## Files

New modules (mine):
- `IsodynamicJoinShearClosure.lean`: `cubic_vieta`, `closureIntegral_of_curve` (the closure
  integral from a meridian curve).
- `IsodynamicJoinShearFlux.lean`: L0. `fluxRemainder` (`@[expose]`), and `Dr = 0`, `D²r = 0` on the
  join.
- `IsodynamicJoinShearKappa.lean`: Step A (A.1–A.5). `kappa` (`@[expose]`), `kappa_force_jet`,
  `kappa_rotation_jet`, `kappa_normal_const_of_jets`, and helpers.
- `IsodynamicJoinShearProfile.lean`: Step A's A.3 and A.6 (`first_integral_jet`), and B.1–B.3
  (`profile_pointwise`, `profile_rows_geom`).

Changed files of other lanes. No frozen statement or file is touched. `git diff origin/swarm...HEAD`
on `QS/Statements`, `QS/Defs`, `QS/Data` and `QS/Lib` is empty.
- `IsodynamicJoinShearGeometry.lean` (M306): the two proofs, three imports, and the docstring.
  Statements unchanged.
- `IsodynamicJoinGeometry.lean` (J1, M305): the curve part of `meridian_two_graphs` is now
  `public theorem meridian_curve`. It gives the meridian curve `t ↦ (x, z)` with `x' = 2q`,
  `q' = c'(x)`, `z' = -U`, `q² = c(x)`, `x > 0`, `z` bounded, and image = the meridian.
  `meridian_two_graphs` is proved from it. `rot_eq_on_join` is now public.
- `IsodynamicJoinGeometryLocal.lean` (J1): new `gradient_eq_deriv_smul` (the constant of
  `exists_gradient_const` made explicit). `exists_gradient_const` is now a one-liner from it.
- `IsodynamicJoinShearClaimD.lean` (M306), as the INBOX asked at 16:51: at `shear_pointwise`
  (Lemma T), `set_option maxHeartbeats 4000000` is now `400000`. The line before it has a
  comment saying why: the `field_simp` steps time out at the default 200000 (measured at
  `IsodynamicJoinShearClaimD.lean:1499`). 1000000 and 400000 pass; 200000 fails. The module
  builds in about 105 s with a peak of 2.0 GB.

## Route, and where it departs from the source (M286 `J2_leanready.md`, M280 `B4.5_J1.md`)

1. **`meridian_closure`** (J1.6.4). It uses J1's meridian curve directly. J1's `planar_arc` and
   `planar_close` give an arc `t₁ < t₂` from `x = a` to `x = b` with `q > 0` inside, and
   `z(t₁) = z(t₂)`. The change of variables `θ = arccos((2x - a - b)/(b - a))`, with
   `θ' = -|P|√(x - x₀)` from Vieta (`cubic_vieta`), turns `∫ z'` into `closureIntegral`
   (`intervalIntegral.integral_comp_mul_deriv''`). It needs flux order 1 only, and no L0 or Step A.
2. **L0 in the label `s`**, not in `Ψ`: `r = F - (φ₀ + φ₁ (s - t₀) + φ₂ (s - t₀)²/2)`. No `τ''` term
   appears. Proof steps:
   - the zero 2-jet of `r ∘ γ` along each family curve;
   - `r = 0` on the join kills `Dr` on the tangent plane, and `Dr = 0` kills `D²r(ξ, ·)`;
   - `D²r(γ', γ') = (r ∘ γ)''`;
   - symmetry of `D²r` and `E3 = T S₀ ⊕ ℝ γ'`.
3. **Step A, in the label `s`.** `κ = f/x + Q(s) x/2` with `f = ⟨B × Z, r⊥⟩`. The force profile is
   `Q = H'/w(s)` with `H = p̂ + Φ/2`. Here `p = p̂(s)` because the pressure is constant on leaves,
   and `F = Φ(s) + r`.
   - A.1 (vertical force balance) is proved pointwise on the known side from `Z = R`, without
     cylindrical components:
     - `f = -x ⟨B, e⟩`, from `R × r⊥ = -x e`;
     - `Bx = 2⟨B, r⊥⟩ = 2⟨B × Z, e⟩ = 2 w(s) ∂_z s`, from `R × e = r⊥`;
     - `⟨DB B, e⟩ = ∂_z(p + F/2) = H'(s) ∂_z s + ∂_z r / 2` (`accel_eq`);
     - together these give `Bκ = -∂_z r / 2`.
   - Cl is a limit along `t ↦ X_t u`, `t ↑ t₀` (`fderiv_eq_zero_of_below`), for a `C¹` function
     that vanishes on `O ∩ {s < t₀}`. It is used for `Bκ + ∂_z r/2` (A.2, then `D²r = 0` from L0)
     and for `Zκ`. It replaces `Set.EqOn.of_subset_closure`.
   - A.4 does not need the explicit `μ, ν`. With `m = ∇s/|∇s|²` and `ψ = Dκ m`:
     `Dψ(W) = D(Wκ)(m) + c[Ds(Dm W) - Ds(DW m)]` for `W = B, Z` (symmetric `D²κ`, and `Dκ = c Ds`
     on the join). Also `Ds(Dm W) = Ds(DW m)`, because `Ds m ≡ 1`, `Ds W ≡ 0` and `D²s` is
     symmetric. A vector `ξ ⊥ ∇s` lies in `span(B, Z)` (`smul_eq_comb_cross`). So `Dψ = 0` on the
     tangent plane, and `ψ` is constant through the chart.
   - A.5, "`R(Xκ) = 0`", becomes `D(Zκ) = 0` on the join (`kappa_rotation_jet`). On the known side
     `Zκ = 0`, because:
     - `Df(Z) = 0`, from `B × Z = w(s) ∇s` (a symmetric `D(B × Z)`), `⟨B × Z, Z⟩ ≡ 0`,
       `DZ r⊥ = e × r⊥ = R = Z` and `⟨Z, e⟩ = 0`;
     - `Zx = 2⟨r⊥, R⟩ = 0`;
     - `Zs = 0`.
     Cl then applies.
   - A.3, `κ = K` on the join, is read off J1's `⟨G, ∇ρ⟩ = ρ U`.
   - A.6 comes from differentiating `x κ = f + Q(s) x²/2` at the join, with `Dκ = K₁ w Ds`. So
     `K₁ = Xκ` and `P₁ = Q'(t₀)/w`.
4. **B.1–B.2** use Lagrange's identity `|Z|² F = ⟨B, Z⟩² + |B × Z|²`, differentiated along `r⊥`,
   with `Z = R` and `DZ = DR` on the join. They also use symmetry of `D(B × Z)` (`G = w(s) ∇s`).
   The source's `Ψ_ρρ` and `Ψ_ρz` formulas are not needed. Divided by `x`, this is `𝓑(x) = 0`.
5. **B.3**: a quadratic that vanishes on `x(S₀) = [a, b]`, with `a < b`, has zero coefficients. Then
   `P₁ = forceJet` and `K₁ = integralJet`, and the middle row is `profile_row_middle`.

## Proposed changes to frozen statements

None.

## Observations

- These are hypotheses of M306's named lemmas that the linter reports as unused (not frozen
  statements):
  - `meridian_closure` does not need `hA : A ≠ 0`.
  - `profile_row_middle` does not need `hx₀`, `ha` or `hroots`. Only `a < b` and `x(S₀) = [a, b]`
    enter, through B.3.
  - In Step A, `kappa_force_jet` does not use `hjet`, `hP`, `hA` or `hF₀`. These are marked `_`.
    `hflat` (L0) carries the order-2 information.
- `meridian_closure` needs only `HasFluxStrengthJet … 1`, and its statement already takes order 1.
  Order 2 enters `profile_row_middle` only through L0 (`D²r = 0`), as M286 says (A.2).
- Lemmas worth reusing:
  - `fderiv_eq_zero_of_below`: closure transfer from the known side along the family, for any `C¹`
    function.
  - `kappa_rotation_jet`'s pattern: `Zg = 0` on the known side gives `D(Zg) = 0` on the join.
  - `fderiv_s_bracket` (tangency of `[m, W]`).
  - `smul_eq_comb_cross`.
  - `inner_fderiv_smul_gradient_comm`.
  - `norm_sq_mul_norm_sq_eq` (Lagrange).
  - `inner_cross_rot_rperp`, `inner_cross_rot_axis`, `cross_rperp`.
  - `quadratic_coeffs_zero`, `cubic_vieta`, `closureIntegral_of_curve`.
  - `fderiv_fluxRemainder`, `fderiv_fderiv_fluxRemainder` (L0).
- Build costs (cached, cores 14–15):
  - `IsodynamicJoinGeometry` (J1) about 290 s; everything downstream of it rebuilds when it
    changes.
  - `IsodynamicJoinShearProfile` about 110 s.
  - `IsodynamicJoinShearKappa` about 2 min.

## Checks (README "Proof checks")

- Cached `lake build QS.Proofs.IsodynamicJoinShear`: OK. The only `sorry` warning is
  `IsodynamicJoinShearGeometry.lean:154` (`shear_formula`, inherited).
- Downstream of the changed J1 files: `lake build QS.Proofs.IsodynamicContinuation_of_witness
  QS.Proofs.FiniteOrderFrontier_of_witness`. This covers `FlatFrontier`, `IsodynamicJoinInputs`,
  `IsodynamicNonzeroPairingJoin` and `IsodynamicContinuation`. Result: OK, 7437 jobs, exit 0.
- `#print axioms`: as in the table, run from a scratch module (`scratch/` is not committed).
  Also: `QS.JoinShear.claimD` is `[propext, Classical.choice, Quot.sound]`.
  `QS.JoinShear.shear_transfer` and `QS.IsodynamicJoinShear.proof` add `sorryAx`. The only `sorry`
  in `IsodynamicJoinShearGeometry` is `shear_formula`.
- No `native_decide`, `axiom`, `maxHeartbeats` or `sorry` in my modules. No import of
  `QS.Proofs.AngularRigidity` in the import closure of `QS.Proofs.IsodynamicJoinShear`.
