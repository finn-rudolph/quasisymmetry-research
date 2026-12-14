module

public import QS.Lib.SmoothFlowProps
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul

/-! Lane M198. The variational equation for the derivative of a flow (general ODE theory).

`isVariation_fderiv`: for a flow `φ` of a smooth field `W` on `(a, b) × N`, the derivative
`D_x φ (τ, x)` of `x ↦ φ (τ, x)` satisfies `∂τ D_x φ = DW(φ) ∘ D_x φ` and `D_x φ (0, x) = 1`.
Together with `hasFDerivAt_flow_snd` (a solution of the variational equation is the derivative),
the derivative of a flow is characterised by the variational equation. Proof: near a time `t₁`,
`φ (τ, x) = ψ (τ - t₁, φ (t₁, x))` for the local flow `ψ` of the variational field started at
`(φ (t₁, x₁), 1)`, and the chain rule. -/

@[expose] public section

namespace QS.SmoothFlow

open Set Metric Filter
open scoped Topology ContDiff

universe u

variable {E : Type u} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- **Variational equation for the derivative of a flow.** -/
theorem isVariation_fderiv [FiniteDimensional ℝ E] {Ω : Set E} (hΩ : IsOpen Ω) {W : E → E}
    (hW : ContDiffOn ℝ ∞ W Ω) {φ : ℝ × E → E} {a b : ℝ} {N : Set E} (hN : IsOpen N)
    (hab : (0 : ℝ) ∈ Ioo a b) (hφ : IsFlow W Ω φ a b N) :
    IsVariation W φ (fun q => fderiv ℝ (fun y => φ (q.1, y)) q.2) a b N := by
  have hW1 : ContDiffOn ℝ 1 W Ω := hW.of_le (WithTop.coe_le_coe.2 le_top)
  have hU : IsOpen (Ioo a b ×ˢ N) := isOpen_Ioo.prod hN
  have hsm : ContDiffOn ℝ ∞ φ (Ioo a b ×ˢ N) := contDiffOn_infty_of_isFlow hΩ hW hN hab hφ
  intro x₁ hx₁
  refine ⟨?_, fun t₁ ht₁ => ?_⟩
  · show fderiv ℝ (fun y => φ (0, y)) x₁ = 1
    have heq : (fun y => φ (0, y)) =ᶠ[𝓝 x₁] id :=
      Filter.eventually_of_mem (hN.mem_nhds hx₁) fun y hy => (hφ y hy).1
    rw [heq.fderiv_eq, fderiv_id]
    rfl
  show HasDerivAt (fun τ => fderiv ℝ (fun y => φ (τ, y)) x₁)
    ((fderiv ℝ W (φ (t₁, x₁))).comp (fderiv ℝ (fun y => φ (t₁, y)) x₁)) t₁
  set y₁ := φ (t₁, x₁) with hy₁def
  have hy₁ : y₁ ∈ Ω := ((hφ x₁ hx₁).2 t₁ ht₁).1
  -- the local flow of the variational field at `(y₁, 1)`
  obtain ⟨ε, hε, r, hr, Ψ, hΨ, hΨc⟩ := exists_local_flow_contDiff 0 (hΩ.prod isOpen_univ)
    (contDiffOn_varField hΩ hW) (p := (y₁, (1 : E →L[ℝ] E))) ⟨hy₁, trivial⟩
  have hball : ∀ y ∈ ball y₁ r, (y, (1 : E →L[ℝ] E)) ∈ ball (y₁, (1 : E →L[ℝ] E)) r := by
    intro y hy
    rw [mem_ball, Prod.dist_eq, dist_self]
    exact max_lt hy hr
  set ι : ℝ × E → ℝ × (E × (E →L[ℝ] E)) := fun q => (q.1, (q.2, 1)) with hιdef
  have hmaps : MapsTo ι (Ioo (-ε) ε ×ˢ ball y₁ r) (Ioo (-ε) ε ×ˢ ball (y₁, 1) r) := by
    rintro ⟨τ, y⟩ ⟨hτ, hy⟩
    exact ⟨hτ, hball y hy⟩
  set ψ : ℝ × E → E := fun q => (Ψ (ι q)).1 with hψdef
  set M : ℝ × E → E →L[ℝ] E := fun q => (Ψ (ι q)).2 with hMdef
  have hΨι : ContinuousOn (fun q => Ψ (ι q)) (Ioo (-ε) ε ×ˢ ball y₁ r) :=
    hΨc.continuousOn.comp
      (continuous_fst.prodMk (continuous_snd.prodMk continuous_const)).continuousOn hmaps
  have hflow : IsFlow W Ω ψ (-ε) ε (ball y₁ r) := by
    intro y hy
    obtain ⟨h0, hd⟩ := hΨ (y, 1) (hball y hy)
    refine ⟨by simp [ψ, ι, h0], fun τ hτ => ⟨(hd τ hτ).1.1, ?_⟩⟩
    have := hasFDerivAt_fst.comp_hasDerivAt τ (hd τ hτ).2
    simpa [ψ, ι, varField, Function.comp_def] using this
  have hvar : IsVariation W ψ M (-ε) ε (ball y₁ r) := by
    intro y hy
    obtain ⟨h0, hd⟩ := hΨ (y, 1) (hball y hy)
    refine ⟨by simp [M, ι, h0], fun τ hτ => ?_⟩
    have := hasFDerivAt_snd.comp_hasDerivAt τ (hd τ hτ).2
    simpa [ψ, M, ι, varField, Function.comp_def] using this
  have hab' : (0 : ℝ) ∈ Ioo (-ε) ε := ⟨by linarith, hε⟩
  have hψd : ∀ σ ∈ Ioo (-ε) ε, HasFDerivAt (fun y => ψ (σ, y)) (M (σ, y₁)) y₁ :=
    fun σ hσ => hasFDerivAt_flow_snd hΩ hW1 isOpen_ball hab' hflow hvar hΨι.fst hσ
      (mem_ball_self hr)
  -- the derivative of `x ↦ φ (t₁, x)` at `x₁`
  have hdiff : DifferentiableAt ℝ (fun y => φ (t₁, y)) x₁ := by
    have h1 : DifferentiableAt ℝ φ (t₁, x₁) :=
      (hsm.contDiffAt (hU.mem_nhds ⟨ht₁, hx₁⟩)).differentiableAt (by simp)
    exact h1.comp x₁ (differentiableAt_const _ |>.prodMk differentiableAt_id)
  set A := fderiv ℝ (fun y => φ (t₁, y)) x₁ with hAdef
  have hA : HasFDerivAt (fun y => φ (t₁, y)) A x₁ := hdiff.hasFDerivAt
  -- nearby initial points reach `ball y₁ r` at time `t₁`
  have hcont : ContinuousOn (fun y => φ (t₁, y)) N :=
    hsm.continuousOn.comp (continuous_const.prodMk continuous_id).continuousOn
      (fun y hy => ⟨ht₁, hy⟩)
  set V := N ∩ {y | φ (t₁, y) ∈ ball y₁ r} with hVdef
  have hV : IsOpen V := hcont.isOpen_inter_preimage hN isOpen_ball
  have hx₁V : x₁ ∈ V := ⟨hx₁, mem_ball_self hr⟩
  -- the time window
  set η := min ε (min (t₁ - a) (b - t₁)) with hηdef
  have hη : 0 < η := lt_min hε (lt_min (by linarith [ht₁.1]) (by linarith [ht₁.2]))
  have hηε : η ≤ ε := min_le_left _ _
  have hηa : η ≤ t₁ - a := (min_le_right _ _).trans (min_le_left _ _)
  have hηb : η ≤ b - t₁ := (min_le_right _ _).trans (min_le_right _ _)
  -- the flow identity near `t₁`
  have hid : ∀ y ∈ V, ∀ τ ∈ Ioo (t₁ - η) (t₁ + η), φ (τ, y) = ψ (τ - t₁, φ (t₁, y)) := by
    intro y hy τ hτ
    refine eqOn_Ioo_of_ode (f := fun τ => φ (τ, y)) (g := fun τ => ψ (τ - t₁, φ (t₁, y)))
      (fun z hz => hW1.contDiffAt (hΩ.mem_nhds hz)) (t₀ := t₁)
      ⟨by linarith, by linarith⟩ (fun τ' hτ' => ?_) (fun τ' hτ' => ?_) ?_ hτ
    · have h' : τ' ∈ Ioo a b := ⟨by linarith [hτ'.1], by linarith [hτ'.2]⟩
      exact ⟨((hφ y hy.1).2 τ' h').2, ((hφ y hy.1).2 τ' h').1⟩
    · have h' : τ' - t₁ ∈ Ioo (-ε) ε := ⟨by linarith [hτ'.1], by linarith [hτ'.2]⟩
      obtain ⟨hm, hd⟩ := (hflow _ hy.2).2 (τ' - t₁) h'
      exact ⟨hd.comp_sub_const τ' t₁, hm⟩
    · simp only [sub_self, (hflow _ hy.2).1]
  -- hence the derivative in `x` near `t₁`
  have hfd : ∀ τ ∈ Ioo (t₁ - η) (t₁ + η),
      fderiv ℝ (fun y => φ (τ, y)) x₁ = (M (τ - t₁, y₁)).comp A := by
    intro τ hτ
    have heq : (fun y => φ (τ, y)) =ᶠ[𝓝 x₁] fun y => ψ (τ - t₁, φ (t₁, y)) :=
      Filter.eventually_of_mem (hV.mem_nhds hx₁V) fun y hy => hid y hy τ hτ
    rw [heq.fderiv_eq]
    have hσ : τ - t₁ ∈ Ioo (-ε) ε := ⟨by linarith [hτ.1], by linarith [hτ.2]⟩
    exact ((hψd _ hσ).comp x₁ hA).fderiv
  -- the derivative in time of `τ ↦ M (τ - t₁, y₁) ∘ A`
  have hMd : HasDerivAt (fun τ => (M (τ - t₁, y₁)).comp A)
      ((fderiv ℝ W y₁).comp A) t₁ := by
    obtain ⟨hM0, hMd0⟩ := hvar y₁ (mem_ball_self hr)
    have h1 := hMd0 (t₁ - t₁) (by simpa using hab')
    have h2 := h1.comp_sub_const t₁ t₁
    have h3 := h2.clm_comp (hasDerivAt_const t₁ A)
    have hψ0 : ψ (t₁ - t₁, y₁) = y₁ := by simpa using (hflow y₁ (mem_ball_self hr)).1
    simp only [sub_self] at h3 hψ0
    simpa [hψ0, hM0, ContinuousLinearMap.one_def, ContinuousLinearMap.comp_id] using h3
  refine hMd.congr_of_eventuallyEq ?_
  exact Filter.eventually_of_mem (Ioo_mem_nhds (by linarith) (by linarith)) hfd

end QS.SmoothFlow
