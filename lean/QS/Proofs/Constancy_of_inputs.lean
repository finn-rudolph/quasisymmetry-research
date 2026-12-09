module

public import QS.Statements.QZero
public import QS.Proofs.Bridge_TStar4
import Mathlib.Topology.LocallyConstant.Basic
import Mathlib.Topology.Connected.Clopen
import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Analysis.Calculus.ContDiff.Defs
import Mathlib.Analysis.InnerProductSpace.Continuous
import Mathlib.Analysis.Normed.Operator.BoundedLinearMaps
import Mathlib.Analysis.Complex.Norm
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Constancy on the whole curve, `swarm/M156/composition.tex` §5, Prop. `prop:const`, from the statements
`QS.Level2`, `QS.Bridge`, `QS.QZero` and `QS.TStar4`. The curve is given by an arclength parametrization `σ` on all
of `ℝ` with a parallel frame, and the flow box is a hypothesis: every parameter lies in an open interval that has a
profile with `h_F ≠ 0` around it. Then `t`, `a`, `c` are constant, and either `Q ≡ 0` or `Q` vanishes nowhere and
the frame quotient is constant. The lemmas test that the four statements fit together as the proof of
`QS.NOfInputs` needs (`swarm/M171/result.md` §7, steps 5 to 9); they are used by no statement. -/

@[expose] public section

namespace QS

open TStar

open scoped ContDiff ComplexConjugate Topology

noncomputable section

variable {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3} {σ e₁ e₂ : ℝ → E3}

/-- The quadrupole of a C^∞ pair is continuous along a curve with a parallel frame. -/
theorem continuous_quadrupole (hpair : IsPair ∞ γ N B u) (harc : IsAxisArc γ B σ Set.univ)
    (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ) : Continuous (quadrupole B σ e₁ e₂) := by
  have hσ : Continuous σ := continuous_iff_continuousAt.2 fun s => (harc.hasDerivAt s trivial).continuousAt
  have h1 : Continuous e₁ :=
    continuous_iff_continuousAt.2 fun s => (hframe.hasDerivAt_e₁ s trivial).continuousAt
  have h2 : Continuous e₂ :=
    continuous_iff_continuousAt.2 fun s => (hframe.hasDerivAt_e₂ s trivial).continuousAt
  have hDB : Continuous fun s => fderiv ℝ B (σ s) :=
    (hpair.contDiffOn_B.continuousOn_fderiv_of_isOpen hpair.isOpen (by simp)).comp_continuous hσ
      (fun s => hpair.curve_subset (harc.mem_range s trivial))
  have hM : ∀ {f g : ℝ → E3}, Continuous f → Continuous g →
      Continuous fun s => inner ℝ (fderiv ℝ B (σ s) (f s)) (g s) :=
    fun hf hg => (hDB.clm_apply hf).inner hg
  have e : quadrupole B σ e₁ e₂ = fun s =>
      (((inner ℝ (fderiv ℝ B (σ s) (e₁ s)) (e₁ s) - inner ℝ (fderiv ℝ B (σ s) (e₂ s)) (e₂ s)) / 4 : ℝ) : ℂ)
        + (((inner ℝ (fderiv ℝ B (σ s) (e₁ s)) (e₂ s) + inner ℝ (fderiv ℝ B (σ s) (e₂ s)) (e₁ s)) / 4 : ℝ) : ℂ)
          * Complex.I := by
    funext s
    exact Complex.mk_eq_add_mul_I _ _
  rw [e]
  exact (Complex.continuous_ofReal.comp (((hM h1 h1).sub (hM h2 h2)).div_const 4)).add
    ((Complex.continuous_ofReal.comp (((hM h1 h2).add (hM h2 h1)).div_const 4)).mul continuous_const)

/-- `|c| = |Q|` where `K ≠ 0`. -/
theorem norm_frameQuotient_c {s : ℝ} (hK : complexCurvature σ e₁ e₂ s ≠ 0) :
    ‖frameQuotient B σ e₁ e₂ s Coord.c‖ = ‖quadrupole B σ e₁ e₂ s‖ := by
  have hn : ‖complexCurvature σ e₁ e₂ s‖ ≠ 0 := norm_ne_zero_iff.mpr hK
  simp only [frameQuotient, chartPoint, norm_div, norm_mul, Complex.norm_conj]
  field_simp

/-- From `QS.Level2`: `K ≠ 0` on a curve covered by profiles. -/
theorem complexCurvature_ne_zero_of_cover (hL : Level2) (hpair : IsPair ∞ γ N B u)
    (harc : IsAxisArc γ B σ Set.univ) (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ)
    (hcover : ∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ), s₀ ∈ Set.Ioo a b ∧ IsProfile B U h w ∧
      σ '' Set.Ioo a b ⊆ U ∧ (profileConstants h w).hF ≠ 0) (s : ℝ) : complexCurvature σ e₁ e₂ s ≠ 0 := by
  obtain ⟨a, b, U, h, w, hs, hprof, hU, -⟩ := hcover s
  exact complexCurvature_ne_zero_of_level2 hL hpair (harc.mono (Set.subset_univ _))
    (hframe.mono (Set.subset_univ _)) hprof hU hs

/-- From `QS.Level2`, `QS.Bridge`, `QS.TStar4`: near a parameter with `Q ≠ 0`, `Q ≠ 0` and the frame quotient is
constant. -/
theorem eventually_frameQuotient_eq (hL : Level2) (hBr : Bridge) (hT : TStar4) (hpair : IsPair ∞ γ N B u)
    (harc : IsAxisArc γ B σ Set.univ) (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ)
    (hcover : ∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ), s₀ ∈ Set.Ioo a b ∧ IsProfile B U h w ∧
      σ '' Set.Ioo a b ⊆ U ∧ (profileConstants h w).hF ≠ 0) {s₀ : ℝ} (hQ : quadrupole B σ e₁ e₂ s₀ ≠ 0) :
    ∀ᶠ r in 𝓝 s₀, quadrupole B σ e₁ e₂ r ≠ 0 ∧ frameQuotient B σ e₁ e₂ r = frameQuotient B σ e₁ e₂ s₀ := by
  obtain ⟨a, b, U, h, w, hs, hprof, hU, hhF⟩ := hcover s₀
  have hcont := continuous_quadrupole hpair harc hframe
  have hopen : IsOpen ({r | quadrupole B σ e₁ e₂ r ≠ 0} ∩ Set.Ioo a b) :=
    (isOpen_ne_fun hcont continuous_const).inter isOpen_Ioo
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.1 hopen s₀ ⟨hQ, hs⟩
  rw [Real.ball_eq_Ioo] at hball
  have hs' : s₀ ∈ Set.Ioo (s₀ - ε) (s₀ + ε) := ⟨by linarith, by linarith⟩
  have hsub : Set.Ioo (s₀ - ε) (s₀ + ε) ⊆ Set.Ioo a b := fun x hx => (hball hx).2
  filter_upwards [isOpen_Ioo.mem_nhds hs'] with r hr
  refine ⟨(hball hr).1, ?_⟩
  exact frameQuotient_const_of_inputs hL hBr hT hpair (harc.mono (Set.subset_univ _))
    (hframe.mono (Set.subset_univ _)) hprof ((Set.image_mono hsub).trans hU) (fun x hx => (hball hx).1) hhF hr hs'

/-- Constancy on the whole curve (M156 Prop. `prop:const`) from `QS.Level2`, `QS.Bridge`, `QS.QZero` and
`QS.TStar4`: for a C^∞ pair, an arclength parametrization `σ` of its curve on all of `ℝ` with `|B| = 1`, a parallel
frame, and around every parameter a profile with `h_F ≠ 0`: the coordinates `t`, `a`, `c` of the frame quotient are
constant; and either `Q` vanishes identically, or `Q` vanishes nowhere and the frame quotient is constant. -/
theorem constancy_of_inputs (hL : Level2) (hBr : Bridge) (hQZ : QZero) (hT : TStar4)
    (hpair : IsPair ∞ γ N B u) (harc : IsAxisArc γ B σ Set.univ) (hframe : IsBishopFrameOn σ e₁ e₂ Set.univ)
    (hcover : ∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ), s₀ ∈ Set.Ioo a b ∧ IsProfile B U h w ∧
      σ '' Set.Ioo a b ⊆ U ∧ (profileConstants h w).hF ≠ 0) :
    (∀ s s' : ℝ, frameQuotient B σ e₁ e₂ s Coord.t = frameQuotient B σ e₁ e₂ s' Coord.t ∧
        frameQuotient B σ e₁ e₂ s Coord.a = frameQuotient B σ e₁ e₂ s' Coord.a ∧
        frameQuotient B σ e₁ e₂ s Coord.c = frameQuotient B σ e₁ e₂ s' Coord.c) ∧
      ((∀ s, quadrupole B σ e₁ e₂ s = 0) ∨
        ((∀ s, quadrupole B σ e₁ e₂ s ≠ 0) ∧
          ∀ s s' : ℝ, frameQuotient B σ e₁ e₂ s = frameQuotient B σ e₁ e₂ s')) := by
  have hK := complexCurvature_ne_zero_of_cover hL hpair harc hframe hcover
  have hcont := continuous_quadrupole hpair harc hframe
  by_cases hall : ∀ s, quadrupole B σ e₁ e₂ s = 0
  · have hloc : ∀ s₀, ∀ᶠ r in 𝓝 s₀,
        frameQuotient B σ e₁ e₂ r Coord.t = frameQuotient B σ e₁ e₂ s₀ Coord.t ∧
          frameQuotient B σ e₁ e₂ r Coord.a = frameQuotient B σ e₁ e₂ s₀ Coord.a := by
      intro s₀
      obtain ⟨a, b, U, h, w, hs, hprof, hU, -⟩ := hcover s₀
      filter_upwards [isOpen_Ioo.mem_nhds hs] with r hr
      exact hQZ γ N B u hpair σ a b (harc.mono (Set.subset_univ _)) e₁ e₂ (hframe.mono (Set.subset_univ _))
        U h w hprof hU (fun x _ => hall x) r hr s₀ hs
    have ht : IsLocallyConstant fun s => frameQuotient B σ e₁ e₂ s Coord.t :=
      (IsLocallyConstant.iff_eventually_eq _).2 fun s₀ => (hloc s₀).mono fun r hr => hr.1
    have ha : IsLocallyConstant fun s => frameQuotient B σ e₁ e₂ s Coord.a :=
      (IsLocallyConstant.iff_eventually_eq _).2 fun s₀ => (hloc s₀).mono fun r hr => hr.2
    have hc : ∀ s, frameQuotient B σ e₁ e₂ s Coord.c = 0 := fun s => by
      simp [frameQuotient, chartPoint, hall s]
    exact ⟨fun s s' => ⟨ht.apply_eq_of_preconnectedSpace s s', ha.apply_eq_of_preconnectedSpace s s', by
      rw [hc s, hc s']⟩, Or.inl hall⟩
  · obtain ⟨s₁, hs₁⟩ := not_forall.1 hall
    have hloc : ∀ {s₀ : ℝ}, quadrupole B σ e₁ e₂ s₀ ≠ 0 → ∀ᶠ r in 𝓝 s₀,
        quadrupole B σ e₁ e₂ r ≠ 0 ∧ frameQuotient B σ e₁ e₂ r = frameQuotient B σ e₁ e₂ s₀ :=
      fun h => eventually_frameQuotient_eq hL hBr hT hpair harc hframe hcover h
    have hclosed : IsClosed {s | ‖quadrupole B σ e₁ e₂ s‖ = ‖quadrupole B σ e₁ e₂ s₁‖} :=
      isClosed_eq hcont.norm continuous_const
    have hQ_of_mem : ∀ {s : ℝ}, ‖quadrupole B σ e₁ e₂ s‖ = ‖quadrupole B σ e₁ e₂ s₁‖ →
        quadrupole B σ e₁ e₂ s ≠ 0 := by
      intro s hs h0
      rw [h0, norm_zero] at hs
      exact hs₁ (norm_eq_zero.1 hs.symm)
    have hopen : IsOpen {s | ‖quadrupole B σ e₁ e₂ s‖ = ‖quadrupole B σ e₁ e₂ s₁‖} := by
      rw [isOpen_iff_mem_nhds]
      intro s hs
      filter_upwards [hloc (hQ_of_mem hs)] with r hr
      show ‖quadrupole B σ e₁ e₂ r‖ = ‖quadrupole B σ e₁ e₂ s₁‖
      rw [← norm_frameQuotient_c (B := B) (hK r), hr.2, norm_frameQuotient_c (hK s)]
      exact hs
    have huniv := IsClopen.eq_univ ⟨hclosed, hopen⟩ ⟨s₁, rfl⟩
    have hne : ∀ s, quadrupole B σ e₁ e₂ s ≠ 0 := fun s =>
      hQ_of_mem (show s ∈ {s | ‖quadrupole B σ e₁ e₂ s‖ = ‖quadrupole B σ e₁ e₂ s₁‖} by
        rw [huniv]
        trivial)
    have hP : IsLocallyConstant (frameQuotient B σ e₁ e₂) :=
      (IsLocallyConstant.iff_eventually_eq _).2 fun s₀ => (hloc (hne s₀)).mono fun r hr => hr.2
    have hconst : ∀ s s' : ℝ, frameQuotient B σ e₁ e₂ s = frameQuotient B σ e₁ e₂ s' :=
      hP.apply_eq_of_preconnectedSpace
    exact ⟨fun s s' => ⟨congrFun (hconst s s') _, congrFun (hconst s s') _, congrFun (hconst s s') _⟩,
      Or.inr ⟨hne, hconst⟩⟩

end

end QS
