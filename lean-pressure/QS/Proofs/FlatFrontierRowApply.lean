module

public import QS.Proofs.FlatFrontierRowElim
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.IteratedDeriv.Defs

/-! O.2. The exact coefficient on a fixed meridian, in any prescribed transverse norm. -/

@[expose] public section

namespace QS.FrontierRows

open Set FlatCollar FrontierStrip Matrix Filter Topology
open scoped ContDiff

theorem mix_smooth (i : Fin 6) : ContDiff ℝ ∞ (mix i) := by
  unfold mix
  exact (contDiff_fst.pow _).mul ((Complex.ofRealCLM.contDiff.comp contDiff_snd.snd).pow _)

theorem scaleRow_le (i : Fin 7) {p : Param} (hp : p ∈ boxP) : ‖scaleRow i p‖ ≤ 1 := by
  have ht := Metric.mem_closedBall.mp hp.1
  rw [dist_zero_right] at ht
  have ha : ‖(p.2.2 : ℂ)‖ ≤ 1 := by
    rw [Complex.norm_real,Real.norm_eq_abs]
    exact abs_le.mpr hp.2.2
  rw [scaleRow,scale,norm_mul,norm_mul,norm_pow,norm_pow,norm_pow]
  have hb : ∀ i : ℕ, ‖p.1‖ ^ i ≤ 1 := fun _ => pow_le_one₀ (norm_nonneg _) ht
  exact (mul_le_of_le_one_left (by positivity)
    ((mul_le_of_le_one_left (by positivity) (hb _)).trans (pow_le_one₀ (norm_nonneg _) ha))).trans (hb _)

variable {W : Model} {d : FlatCollar} {ε₀ ε : ℝ} {G : E3 → E3}
  {k : ℤ × ℤ} {θ γ : Plane → ℝ} (hw : Valid W d ε₀ ε G k θ γ)

include hw

theorem Valid.corr_smooth {p : Param} {y : Plane} (hp : p ∈ boxP) (hy : y.1 ∈ Icc 0 ε)
    (he : (W.corner (p.1,y)).det ≠ 0) : ContDiffAt ℝ ∞ W.corr (p,y) := by
  have hwgt := hw.weights_smooth hp.1 hy he
  unfold Model.corr
  refine ((hw.rem 6).smooth p hp y hy).sub (ContDiffAt.sum fun i _ => ?_)
  exact ((((contDiffAt_pi.mp hwgt i).comp (p,y)
    (contDiffAt_fst.fst.prodMk contDiffAt_snd)).mul
    ((mix_smooth i).contDiffAt.comp (p,y) contDiffAt_fst)).smul
    (hw.b_smooth i.castSucc hp hy))

theorem Valid.elim_smooth {p : Param} {y : Plane} (hp : p ∈ boxP) (hy : y.1 ∈ Icc 0 ε)
    (he : (W.corner (p.1,y)).det ≠ 0) : ContDiffAt ℝ ∞ W.elim (p,y) := by
  have hs : ContDiff ℝ ∞ fac :=
    contDiff_fst.mul (Complex.ofRealCLM.contDiff.comp contDiff_snd.snd)
  exact (((hw.lead 6).smooth _ hp.2 y hy).comp (p,y)
    (contDiffAt_fst.snd.prodMk contDiffAt_snd)).add
    ((hs.contDiffAt.comp (p,y) contDiffAt_fst).smul (hw.corr_smooth hp hy he))

variable {a m : ℝ} (ha : a ∈ Ioc 0 ε) (ha1 : a ≤ 1)
  (he : ∀ t : ℂ, ‖t‖ ≤ a → ∀ ψ ∈ Icc 0 a, (W.corner (t,ψ,m)).det ≠ 0)

include ha ha1 he

theorem Valid.corr_bound (j : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ (r : ℝ) (n : ℤ), n ≠ 0 → ‖freq n‖ ≤ a → ∀ ψ ∈ Icc 0 a,
      ContDiffAt ℝ ∞ (fun z => W.elim (param r n,z,m)) ψ ∧ ∀ b ≤ j,
      ‖iteratedDeriv b (fun z => W.elim (param r n,z,m) -
          d.obsLeading θ γ 6 r (z,m)) ψ‖ ≤ C / (Real.sqrt |(n : ℝ)| * slopeNorm r) := by
  let K := (Metric.closedBall (0 : ℂ) a ×ˢ square) ×ˢ Icc 0 a
  have hK : IsCompact K :=
    ((isCompact_closedBall _ _).prod (isCompact_Icc.prod isCompact_Icc)).prod isCompact_Icc
  have h (z : Param × ℝ) (hz : z ∈ K) : ContDiffAt ℝ ∞
      (fun x : Param × ℝ => W.corr (x.1,x.2,m)) z := by
    have ht := Metric.mem_closedBall.mp hz.1.1
    rw [dist_zero_right] at ht
    exact (hw.corr_smooth (p := z.1) (y := (z.2,m))
      ⟨Metric.closedBall_subset_closedBall ha1 hz.1.1,hz.1.2⟩
      ⟨hz.2.1,hz.2.2.trans ha.2⟩ (he _ ht _ hz.2)).comp z
      (contDiffAt_fst.prodMk (contDiffAt_snd.prodMk contDiffAt_const))
  obtain ⟨C,hC⟩ := slice_bound hK h j
  refine ⟨max C 1,zero_lt_one.trans_le (le_max_right _ _),fun r n hn ht ψ hψ => ?_⟩
  have hy : (ψ,m).1 ∈ Icc 0 ε := ⟨hψ.1,hψ.2.trans ha.2⟩
  have hp := param_mem r hn
  refine ⟨(hw.elim_smooth hp hy (he _ ht _ hψ)).comp ψ
    (contDiffAt_const.prodMk (contDiffAt_id.prodMk contDiffAt_const)),fun b hb => ?_⟩
  have heq : (fun z => W.elim (param r n,z,m) - d.obsLeading θ γ 6 r (z,m)) =ᶠ[𝓝 ψ]
      fun z => fac (param r n) • W.corr (param r n,z,m) := by
    filter_upwards [(continuousAt_id.prodMk_nhds continuousAt_const).eventually
      (hw.leading 6 r (ψ,m) hy)] with x hx
    exact (congrArg (fun v => W.lead 6 (direction r,x,m) +
      fac (param r n) • W.corr (param r n,x,m) - v) hx.symm).trans (add_sub_cancel_left _ _)
  have hc : ContDiffAt ℝ ∞ (fun z => W.corr (param r n,z,m)) ψ := (hw.corr_smooth hp hy (he _ ht _ hψ)).comp ψ
    ((contDiffAt_const (c := param r n)).prodMk (contDiffAt_id.prodMk (contDiffAt_const (c := m))))
  rw [← norm_iteratedFDeriv_eq_norm_iteratedDeriv,
    (heq.iteratedFDeriv ℝ b).eq_of_nhds, norm_const_smul hc, show ‖fac (param r n)‖ =
    (Real.sqrt |(n : ℝ)| * slopeNorm r)⁻¹ from norm_fac r n,mul_comm,div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right ((hC (param r n) ψ
    ⟨⟨by simpa [Metric.mem_closedBall,param] using ht,direction_mem r⟩,hψ⟩ b hb).trans
    (le_max_left _ _)) (by have := slopeNorm_pos r; positivity)

end QS.FrontierRows
