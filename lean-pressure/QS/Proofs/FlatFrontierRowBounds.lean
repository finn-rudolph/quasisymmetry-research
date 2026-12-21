module

public import QS.Proofs.FlatFrontierRowModel
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries
import Mathlib.Analysis.Calculus.IteratedDeriv.Defs

/-! O.1. Smooth symbols yield the row bounds at every fixed derivative order. -/

public section

namespace QS.FrontierRows

open FlatCollar FrontierStrip Set Filter Topology
open scoped ContDiff

variable {W : Model} {d : FlatCollar} {ε₀ ε : ℝ} {G : E3 → E3}
  {k : ℤ × ℤ} {θ γ : Plane → ℝ} (hw : Valid W d ε₀ ε G k θ γ)

theorem Symbol.slice {P E : Type} [NormedAddCommGroup P] [NormedSpace ℝ P]
    [NormedAddCommGroup E] [NormedSpace ℝ E] {L : ℝ} {K : Set P} {f : P × Plane → E}
    (h : Symbol ε L K f) {p : P} (hp : p ∈ K) {y : Plane} (hy : y.1 ∈ Icc 0 ε) :
    ContDiffAt ℝ ∞ (fun z => f (p,z)) y :=
  (h.smooth p hp y hy).comp y (contDiffAt_const.prodMk contDiffAt_id)

theorem symbol_bound {P E : Type} [NormedAddCommGroup P] [NormedSpace ℝ P]
    [NormedAddCommGroup E] [NormedSpace ℝ E] {L : ℝ} {K : Set P}
    {f : Fin 7 → P × Plane → E} (h : ∀ i, Symbol ε L K (f i))
    (hε : 0 < ε) (hL : 0 < L) (hK : IsCompact K) (j : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ i, ∀ p ∈ K, ∀ y : Plane, y.1 ∈ Icc 0 ε → ∀ a ≤ j,
      ‖iteratedFDeriv ℝ a (fun z => f i (p,z)) y‖ ≤ C := by
  choose B hB using fun i => family_periodic hε hL hK (h i).smooth (h i).step j
  obtain ⟨C,hC⟩ := (Set.finite_range B).bddAbove
  exact ⟨max 1 C,zero_lt_one.trans_le (le_max_left _ _),fun i p hp y hy a ha =>
    (hB i p hp y hy a ha).trans ((hC (mem_range_self i)).trans (le_max_right _ _))⟩

theorem norm_const_smul {E F : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup F] [NormedSpace ℝ F] [NormedSpace ℂ F] [IsScalarTower ℝ ℂ F]
    {f : E → F} {x : E} (hf : ContDiffAt ℝ ∞ f x) (c : ℂ) (i : ℕ) :
    ‖iteratedFDeriv ℝ i (fun z => c • f z) x‖ =
      ‖c‖ * ‖iteratedFDeriv ℝ i f x‖ := by
  change ‖iteratedFDeriv ℝ i (c • f) x‖ = _
  rw [iteratedFDeriv_const_smul_apply (hf.of_le (by simp : (i : ℕ∞ω) ≤ ∞)),norm_smul]

include hw

theorem Valid.b_smooth (i : Fin 7) {p : Param} (hp : p ∈ boxP) {y : Plane}
    (hy : y.1 ∈ Icc 0 ε) : ContDiffAt ℝ ∞ (W.b i) (p,y) := by
  have a : ContDiffAt ℝ ∞ (fun z : Param × Plane => W.lead i (z.1.2,z.2)) (p,y) :=
    ((hw.lead i).smooth _ hp.2 y hy).comp (p,y) (contDiffAt_fst.snd.prodMk contDiffAt_snd)
  exact a.add ((contDiffAt_fst.fst.mul
    (Complex.ofRealCLM.contDiff.contDiffAt.comp _ contDiffAt_fst.snd.snd)).smul
    ((hw.rem i).smooth _ hp y hy))

theorem Valid.rem_eq (i : Fin 7) (r : ℝ) {n : ℤ} (hn : n ≠ 0) {y : Plane}
    (hy : y.1 ∈ Icc 0 ε) :
    (fun z j => W.rows.B i r n z j / modeMu r n ^ (i.val+2) - d.obsLeading θ γ i.val r z j)
      =ᶠ[𝓝 y] fun z => (freq n * (direction r).2) • W.rem i (param r n,z) := by
  filter_upwards [hw.leading i r y hy] with z hz
  funext j
  simp only [Model.rows,Pi.smul_apply,smul_eq_mul,Model.b,Pi.add_apply, param, hz]
  rw [mul_div_cancel_left₀ _ (pow_ne_zero _ (mu_ne r hn)), add_sub_cancel_left]

theorem Valid.reduced (hv : d.Valid) : d.Reduced ε G k θ γ W.rows := by
  constructor
  · have hs : {p | ∃ J r, d.IsSlopeComponent ε k J r ∧ ∃ i, p = (J, W.res d G i r)} ⊆
        {p | ∃ J r, d.IsSlopeComponent ε₀ k J r ∧ ∃ i, p = (J, W.res d G i r)} := by
      rintro _ ⟨J,r,h,i,rfl⟩
      exact ⟨J,r,{h with sub := fun _ hz =>
        ⟨(h.sub hz).1,(h.sub hz).2.1,(h.sub hz).2.2.trans_le hw.width.2⟩},i,rfl⟩
    obtain ⟨⟨η,hη,h⟩,hb⟩ := hw.residual
    refine ⟨⟨η,hη,fun p hp => h p (hs hp)⟩,fun a j δ h0 h1 hk => ?_⟩
    obtain ⟨C,hC,e,he,H⟩ := hb a j δ h0 h1 hk
    exact ⟨C,hC,e,he,fun τ hτ p hp => H τ hτ p (hs hp)⟩
  intro j
  obtain ⟨A,hA,h₁⟩ := symbol_bound hw.a hw.width.1 hv.length (isCompact_closedBall _ _) j
  obtain ⟨B,hB,h₂⟩ := symbol_bound hw.rem hw.width.1 hv.length compactP j
  refine ⟨max A B,hA.trans_le (le_max_left _ _),fun i n hn r y hy => ?_⟩
  have hs := (hw.a i).slice (freq_disk hn) hy
  have hr := (hw.rem i).slice (param_mem r hn) hy
  refine ⟨(contDiffAt_const (c := modeRoot n ^ deg i)).smul hs,(contDiffAt_const (c := modeMu r n ^ (i.val+2))).smul
    ((hw.b_smooth i (param_mem r hn) hy).comp y (contDiffAt_const.prodMk contDiffAt_id)),
    fun a ha => ⟨?_,?_⟩⟩
  · rw [show W.rows.A i n = fun z => modeRoot n ^ deg i • W.a i (freq n,z) from rfl,
      norm_const_smul hs, norm_pow,norm_root,mul_comm]
    exact mul_le_mul_of_nonneg_right ((h₁ i _ (freq_disk hn) _ hy a ha).trans (le_max_left _ _))
      (by positivity)
  · rw [((hw.rem_eq i r hn hy).iteratedFDeriv ℝ a).eq_of_nhds,norm_const_smul hr,norm_fac,
      mul_comm,div_eq_mul_inv]
    exact mul_le_mul_of_nonneg_right ((h₂ i _ (param_mem r hn) _ hy a ha).trans
      (le_max_right _ _)) (by have := slopeNorm_pos r; positivity)

end QS.FrontierRows
