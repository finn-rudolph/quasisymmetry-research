module

public import QS.Statements.ZeroHessianCircle
public import QS.Statements.ZeroHessianMoments
public import QS.Statements.PeriodicMomentRigidity
public import QS.Statements.ClosedFrenetCircle
import QS.Proofs.ZeroCircleCore
import QS.Proofs.ZeroCircleFrenet
import Mathlib.Analysis.SpecialFunctions.Sqrt

/-! Lane M217. Companion 11 from 08, 09 and 10 (`statements/ZeroHessianCircle.md`,
X176/result, 11, field units, closure and consumers).

The three companions are hypotheses of `zeroHessianCircle_of`, so this file is independent of
their proofs. With `c = F₀^{-1/2}` the rescaled data `c • B`, `c² p`, `c Ψ`, `c A`, `c a`,
`(1, c A₀, c Ψ₀)` meet 09 at unit strength. The given axis trajectory `γ` of `B` becomes the
arclength trajectory `η(l) = γ(c l)` of `c • B`, of period `L / c`. 09 gives the moment data on
`η` for the initial shear `0`; 10 gives `k' = 0` and `τ = λ₀ / 2`; 08 gives `τ = 0` and the
circle of radius `1/k`. The parallel current and the unit tangent do not change with units.
The flat primitive needs no separate case: 09 and 10 hold for every quartic, zero included. -/

public section

namespace QS.ZeroCircle

open scoped ContDiff

/-- A unit-strength axial point: the rescaled field is its own unit tangent. -/
theorem fieldTangent_eq_of_strengthSq {B : E3 → E3} {x : E3} (h : strengthSq B x = 1) :
    fieldTangent B x = B x := by
  have hn : ‖B x‖ = 1 :=
    (pow_left_inj₀ (norm_nonneg _) zero_le_one two_ne_zero).1 (by rw [← strengthSq, h, one_pow])
  rw [fieldTangent, hn, inv_one, one_smul]

/-- **Companion 11 from 08, 09 and 10.** -/
theorem zeroHessianCircle_of (h08 : ClosedFrenetCircle) (h09 : ZeroHessianMoments)
    (h10 : PeriodicMomentRigidity) : ZeroHessianCircle := by
  intro U Γ B p s I hfill Φ K Ψ A a F₀ A₀ Ψ₀ σ hcore hsig
  have hF := hcore.axial.positive
  obtain ⟨c, hc, hcF⟩ : ∃ c : ℝ, 0 < c ∧ c ^ 2 * F₀ = 1 :=
    ⟨(Real.sqrt F₀)⁻¹, inv_pos.2 (Real.sqrt_pos.2 hF), by
      rw [inv_pow, Real.sq_sqrt hF.le, inv_mul_cancel₀ hF.ne']⟩
  have hfill' := isAngularFilling_smul hc hfill
  have hcore' := hasCoreData_smul hc 0 hcore
  rw [hcF] at hcore'
  have hsig' := hasPrimitiveSignature_smul hc 0 hsig
  obtain ⟨-, -, E, lam, γ, hmom⟩ := h09 _ _ _ _ _ _ hfill' _ _ _ _ _ _ _ _ hcore' hsig'
  obtain ⟨-, γ₀, L, hγ, hrange, hderiv⟩ := hfill.axis
  have hη := isClosedCurve_comp_mul hc hγ
  have hηr : Set.range (fun t => γ₀ (c * t)) = Γ := (range_comp_mul hc.ne' γ₀).trans hrange
  obtain ⟨m, α, β, a₄, b₄, c₄, d₄, e₄, -, hm⟩ :=
    hmom (fun t => γ₀ (c * t)) (L / c) hη hηr (fun l => deriv_comp_mul_eq hderiv c l) 0
  have hfr := hasConstantFrenetData_of_moments h10 hη hm
  obtain ⟨hτ, ⟨o, e, hcirc, -⟩, -⟩ := h08.1 _ _ _ _ hfr
  have hlam : lam = 0 := by linarith
  rw [hlam, zero_div] at hfr
  rw [hηr] at hcirc
  refine ⟨fun x hx => ?_, o, e, _, fun t => γ₀ (c * t), L / c, hcirc, hη, hηr, fun l => ?_, hfr⟩
  · rw [← hηr] at hx
    obtain ⟨l, rfl⟩ := hx
    exact (parallelCurrentCoeff_smul hc.ne' B _).symm.trans ((hm.current l).trans hlam)
  · have hmem : γ₀ (c * l) ∈ Γ := hηr ▸ ⟨l, rfl⟩
    rw [deriv_comp_mul_eq hderiv c l, ← fieldTangent_smul hc B,
      fieldTangent_eq_of_strengthSq (hcore'.axial.strength_eq _ hmem)]

end QS.ZeroCircle
