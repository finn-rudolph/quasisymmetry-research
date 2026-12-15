module

public import QS.Statements.BinormalKernelRotation
import QS.Proofs.CoreVariationCore
import QS.Proofs.CoreBinormalPeriod
import QS.Proofs.CoreBinormalFrame
import QS.Proofs.CoreBinormalFlat
import QS.Proofs.CoreBinormalEstimate
import QS.Proofs.CoreBinormalPaths
import QS.Proofs.CoreBinormalLower
import QS.Proofs.CoreBinormalLimit
import QS.Proofs.CoreVariationLaplace
import QS.Proofs.CoreVariationRows

/-! Companion 38: rotation with a rank-one Hessian and binormal kernel (lane M256).

X154/rank_one, following its order:

* the variation setting near the core: `QS.CoreVariation.exists_setting_near_core` (M247);
* `U` and `V` flat on the core: `CoreBinormal.flat_variations` (proved);
* the core algebra (13): `CoreBinormal.isKernelFrame` (proved);
* the uniform estimate (14): `CoreBinormal.jet_estimate` (open);
* short paths in the sublevels: `CoreBinormal.short_core_paths` (open);
* lower jets small on the sublevels: `CoreBinormal.small_lower_jets` (proved);
* the normalized limit (15)–(17): `CoreBinormal.varU_eq_zero_of_estimates` (open);
* from `U = 0` to `K = R`: `CoreBinormal.matchesRotationNearCore_of_varU` (proved). -/

open QS.CoreVariation QS.CoreBinormal

public theorem QS.BinormalKernelRotation.proof : QS.BinormalKernelRotation := by
  intro U Γ B p s I hF Φ K Ψ A a F₀ A₀ Ψ₀ hC o e r hΓ hM hker
  obtain ⟨W₀, -, hΓW₀, hW₀U, -, hS⟩ := exists_setting_near_core hF hC
  have hUo : IsOpen U := hF.equilibrium.isOpen
  have hA₀ : A₀ ≠ 0 := hC.pairing_pos.ne'
  have hF₀ : F₀ ≠ 0 := hC.axial.positive.ne'
  have hframe : ∀ x ∈ Γ, IsKernelFrame B K p Ψ o e r (F₀ / A₀) x := by
    intro x hx
    have hxU : x ∈ U := hW₀U (hΓW₀ hx)
    have hBK : B x = (F₀ / A₀) • K x := by
      rw [hC.generator x hx, smul_smul, div_mul_div_comm, mul_comm F₀ A₀,
        div_self (mul_ne_zero hA₀ hF₀), one_smul]
    exact isKernelFrame hS (hΓW₀ hx) hΓ hx hM hBK (hC.axial.pressure_critical x hx)
      (hC.extended.primitive.smooth.contDiffAt (hUo.mem_nhds hxU))
      (Filter.eventually_of_mem (hUo.mem_nhds hxU) hC.extended.primitive.gradient_eq)
      (hker x hx).1 (hker x hx).2
  have hc : 0 < F₀ / A₀ := div_pos hC.axial.positive hC.pairing_pos
  obtain ⟨W₁, hW₁, hΓW₁, hW₁W₀, hest⟩ := jet_estimate hS hΓ hΓW₀ hc hframe
  have hflat : ∀ x ∈ Γ, ∀ n : ℕ, iteratedFDeriv ℝ n (varU B K o e) x = 0 ∧
      iteratedFDeriv ℝ n (varV B o e) x = 0 := fun x hx n =>
    flat_variations hS hM hx (hΓW₀ hx) n
  have hlower : HasSmallLowerJets U Γ s I (varU B K o e) (varV B o e) :=
    small_lower_jets hS.isOpen hΓW₀ (hS.varU_smooth o e) (hS.varV_smooth o e) hflat
      hF.shrinking (short_core_paths hF hC fun x hx => (hker x hx).1)
  obtain ⟨V, hV, hΓV, hU0⟩ := varU_eq_zero_of_estimates hF hC hΓ hM hker hS hΓW₀ hW₀U
    hflat hframe hW₁ hΓW₁ hW₁W₀ hest hlower
  exact matchesRotationNearCore_of_varU hC.extended.action hUo
    (fun x hx v => by rw [← hC.orbit x hx]; exact ⟨v, rfl⟩) hΓ.1
    (fun x hx => generator_eq_of_matches hM hx) hS hΓW₀ hW₀U hV hΓV hU0
