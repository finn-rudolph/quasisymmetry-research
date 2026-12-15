module

public import QS.Statements.BinormalKernelRotation
import QS.Proofs.CoreVariationCore
import QS.Proofs.CoreBinormalPeriod
import QS.Proofs.CoreBinormalFrame
import QS.Proofs.CoreBinormalFlat
import QS.Proofs.CoreBinormalEstimate
import QS.Proofs.CoreBinormalPaths
import QS.Proofs.CoreBinormalLower
import QS.Proofs.CoreBinormalTop
import QS.Proofs.CoreBinormalLimit
import QS.Proofs.CoreBinormalPropagate
import QS.Proofs.CoreVariationLaplace
import QS.Proofs.CoreVariationRows

/-! Companion 38: rotation with a rank-one Hessian and binormal kernel (lanes M256 and X193).

X154/rank_one, following its order:

* the variation setting near the core: `QS.CoreVariation.exists_setting_near_core` (M247);
* `U` and `V` flat on the core: `CoreBinormal.flat_variations` (proved);
* the core algebra (13): `CoreBinormal.isKernelFrame` (proved);
* the uniform estimate (14): `CoreBinormal.jet_estimate`;
* oscillation on sublevels: `CoreBinormal.small_oscillation`;
* lower jets small on the sublevels: `CoreBinormal.small_lower_jets` (proved);
* the limiting form (15): `CoreBinormal.limiting_form`;
* propagation and the mean (16)–(17), `e, f = o(1)`: `CoreBinormal.top_coefficients_small`
  (open);
* the fifth jet is `o(1)`: `CoreBinormal.smallTopJet_of_limitingForm` (proved);
* the contradiction with the normalization, `U = V = 0` near the core:
  `CoreBinormal.eq_zero_near_core_of_smallTopJet` (proved);
* from `U = 0` to `K = R`: `CoreBinormal.matchesRotationNearCore_of_varU` (proved).

Normalization: instead of dividing by `C_ε = sup_{E_ε} |j⁵(U, V)|`, every `o(1)` statement is
"`≤ η M` for every bound `M` of `j⁵(U, V)` on the sublevel `E_t = inside U Γ s t`, once `t` is
small". -/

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
      hF.shrinking (small_oscillation hF hC (fun x hx => (hker x hx).1) hΓ hc hframe)
  have T : Tube U Γ s I (varU B K o e) (varV B o e) :=
    ⟨(hF.shrinking U hUo hF.axis.1).imp (fun _ h => h.1),
      fun t ht => (hF.enclosed t ht).1, hF.shrinking, hlower⟩
  have H : Regime U Γ s I W₀ B K p Ψ o e r (F₀ / A₀) :=
    ⟨T, tangent_levels T hF hC (fun x hx => (hker x hx).1), hS, hΓW₀, hΓ, hc, hframe⟩
  have hform := limiting_form H
  have hcoef := top_coefficients_small hF hC hΓ hM hker hS hΓW₀ hW₀U hflat hframe hW₁ hΓW₁
    hW₁W₀ hest hlower hform
  have htop := smallTopJet_of_limitingForm (norm_binormalField_le B p) (norm_normalField_le B p)
    hlower hform hcoef
  obtain ⟨V, hV, hΓV, -, hU0⟩ := eq_zero_near_core_of_smallTopJet hS.isOpen hΓW₀
    (hS.varU_smooth o e) (hS.varV_smooth o e) hF.enclosed hF.shrinking htop
  exact matchesRotationNearCore_of_varU hC.extended.action hUo
    (fun x hx v => by rw [← hC.orbit x hx]; exact ⟨v, rfl⟩) hΓ.1
    (fun x hx => generator_eq_of_matches hM hx) hS hΓW₀ hW₀U hV hΓV hU0
