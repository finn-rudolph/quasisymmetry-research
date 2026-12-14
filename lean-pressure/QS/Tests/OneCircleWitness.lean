module

import QS.Statements.RankOneCircle_witness
import QS.Proofs.RankOneCircle
import QS.Proofs.OneCircleAssembly
import QS.Proofs.OneCircleMain

/-! Lane M226. Companion 16 applied to the witness assumptions of `statements/RankOneCircle.md`.
The witness `RankOneCircle_witness` and the open companions 12–15 enter as parameters where used. -/

namespace QS.OneCircleTest

open FillingExample

/-- A unit control carries its own disk with `k = 1`, `τ = 0` and units `⟨1, 1⟩`, `ε = 1`, so the
physical assembly applies without 12–15 and returns the unit circle along `B/|B|`. -/
theorem unit_circle {Ψ : E3 → ℝ} {n : E3 → E3} {p₀ : ℝ} {d : RankOne.Disk}
    (h : UnitControl Ψ n p₀ d) :
    ∃ (o e : E3) (η : ℝ → E3) (P : ℝ), IsAxisCircle Γ o e 1 ∧ IsClosedCurve η P ∧
      Set.range η = Γ ∧ (∀ l, deriv η l = fieldTangent (rankOneField Ψ) (η l)) ∧
      HasConstantFrenetData η P 1 0 := by
  obtain ⟨W, b, -, -, -, -, -, -, -, cov, -, -, -, data⟩ := h
  obtain ⟨-, o, e, hc, hcl, hr, ht, hf⟩ := OneCircle.physical_circle cov (Or.inl rfl) one_pos
    (fun l => (data l).1) (fun l => (data l).2.1)
  have h1 : (⟨1, 1⟩ : DiskScale).d * 1 = 1 := mul_one 1
  rw [h1, inv_one] at hc
  rw [h1] at hf
  exact ⟨o, e, _, _, hc, hcl, hr, ht, hf⟩

-- Both kernel orientations at positive sign: V (vertical) and L (radial).
example (p₀ : ℝ) (d : RankOne.Disk) (h : VerticalControl p₀ d) :
    ∃ (o e : E3) (η : ℝ → E3) (P : ℝ), IsAxisCircle Γ o e 1 ∧ IsClosedCurve η P ∧
      Set.range η = Γ ∧ (∀ l, deriv η l = fieldTangent (rankOneField verticalPrimitive) (η l)) ∧
      HasConstantFrenetData η P 1 0 :=
  unit_circle h.1

example (p₀ : ℝ) (d : RankOne.Disk) (h : RadialControl p₀ d) :
    ∃ (o e : E3) (η : ℝ → E3) (P : ℝ), IsAxisCircle Γ o e 1 ∧ IsClosedCurve η P ∧
      Set.range η = Γ ∧ (∀ l, deriv η l = fieldTangent (rankOneField radialPrimitive) (η l)) ∧
      HasConstantFrenetData η P 1 0 :=
  unit_circle h.1

/-- The doubled, reflected controls: sign `-1`, `F₀ = A₀ = 4`, `Ψ₀ = 0`. The conclusion is in the
physical units of the doubled solid, along the reflected field `-2B(-u/2)`. -/
theorem doubled_circle (circle : RankOneCircle) {Ψ : E3 → ℝ} {p₀ : ℝ}
    (h : DoubledControl Ψ p₀) :
    ∃ (o e : E3) (κ : ℝ) (η : ℝ → E3) (P : ℝ),
      IsAxisCircle ((fun x : E3 => (-2 : ℝ) • x) '' Γ) o e κ⁻¹ ∧ IsClosedCurve η P ∧
      Set.range η = (fun x : E3 => (-2 : ℝ) • x) '' Γ ∧
      (∀ l, deriv η l =
        fieldTangent (fun u => (-2 : ℝ) • rankOneField Ψ ((-1 / 2 : ℝ) • u)) (η l)) ∧
      HasConstantFrenetData η P κ 0 := by
  obtain ⟨W, b, -, -, fill, core, sig⟩ := h
  exact circle W _ _ _ _ (Set.Ioo 0 b) fill _ _ _ _ _ 4 4 0 (-1) core sig

-- All four witnesses of `statements/RankOneCircle.md` at any `p₀`, with 12–15 as parameters.
example (test : RankOneCircle_witness) (h12 : RankOneDisk) (h13 : TransverseKernelRigidity)
    (h14 : BinormalMixedRigidity) (h15 : BinormalSliceRigidity) (p₀ : ℝ) :
    (∃ o e : E3, IsAxisCircle Γ o e 1) ∧
    (∃ o e κ, IsAxisCircle ((fun x : E3 => (-2 : ℝ) • x) '' Γ) o e κ⁻¹) ∧
    (∃ o e κ, IsAxisCircle ((fun x : E3 => (-2 : ℝ) • x) '' Γ) o e κ⁻¹) := by
  obtain ⟨⟨d, hv⟩, -, hdv, hdr⟩ := test p₀
  have circle := OneCircle.rankOneCircle_of h12 h13 h14 h15
  obtain ⟨o, e, -, -, hc, -⟩ := unit_circle hv.1
  obtain ⟨o₁, e₁, κ₁, -, -, hc₁, -⟩ := doubled_circle circle hdv
  obtain ⟨o₂, e₂, κ₂, -, -, hc₂, -⟩ := doubled_circle circle hdr
  exact ⟨⟨o, e, hc⟩, ⟨o₁, e₁, κ₁, hc₁⟩, ⟨o₂, e₂, κ₂, hc₂⟩⟩

-- The same through the frozen proof `RankOneCircle.proof`.
example (p₀ : ℝ) (h : DoubledControl radialPrimitive p₀) :
    ∃ o e κ, IsAxisCircle ((fun x : E3 => (-2 : ℝ) • x) '' Γ) o e κ⁻¹ := by
  obtain ⟨o, e, κ, -, -, hc, -⟩ := doubled_circle RankOneCircle.proof h
  exact ⟨o, e, κ, hc⟩

end QS.OneCircleTest
