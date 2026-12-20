module

public import QS.Proofs.FlatFrontierRowApply
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! O.2. The residual is a bounded combination of exactly seven errors. -/

public section

namespace QS.FrontierRows

open Set FlatCollar FrontierStrip Matrix Filter Topology
open scoped ContDiff

theorem Model.elim_norm {W : Model} {y : Plane} {d : FlatCollar} {G : E3 → E3}
    {r : ℝ} {n : ℤ} (hn : n ≠ 0) (he : (W.corner (freq n,y)).det ≠ 0)
    {C R S : ℝ} (hC : 0 ≤ C) (hS : 0 ≤ S) (hw : ‖W.weights (freq n,y)‖ ≤ C)
    (h : ∀ i, S * ‖W.res d G i r n y‖ ≤ R) :
    S * ‖W.elim (param r n,y) ⬝ᵥ d.obsV G r n y‖ ≤ (1+6*C)*R := by
  have hp := param_mem r hn
  have h₁ (i) : S * ‖scaleRow i (param r n) * W.res d G i r n y‖ ≤ R := by
    rw [norm_mul]
    exact (mul_le_mul_of_nonneg_left (mul_le_of_le_one_left (norm_nonneg _)
      (scaleRow_le i hp)) hS).trans (h i)
  rw [W.elim_eq d G r hn y he]
  refine (mul_le_mul_of_nonneg_left (norm_sub_le _ _) hS).trans ?_
  rw [mul_add]
  have hR : (1+6*C)*R = R + ∑ _i : Fin 6, C*R := by simp; ring
  rw [hR]
  refine add_le_add (h₁ _) ((mul_le_mul_of_nonneg_left (norm_sum_le _ _) hS).trans ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [norm_mul,mul_left_comm]
  exact mul_le_mul ((norm_le_pi_norm _ i).trans hw) (h₁ _) (mul_nonneg hS (norm_nonneg _)) hC

variable {W : Model} {d : FlatCollar} {ε₀ ε : ℝ} {G : E3 → E3}
  {k : ℤ × ℤ} {θ γ : Plane → ℝ} (hw : Valid W d ε₀ ε G k θ γ)

include hw

theorem Valid.residual_bound (a : ℕ) {δ : ℝ} (hδ : 0 < δ) (h1 : δ < 1) :
    ∃ C : ℝ, 0 < C ∧ ∃ η ∈ Ioc 0 d.ε, ∀ τ ∈ Ioc 0 η, ∀ J r,
      d.IsSlopeComponent ε₀ k J r → ∀ n : ℤ, n ≠ 0 → ∀ y : Plane, y.1 ∈ J ∩ Icc 0 τ →
      ∀ i, |(n : ℝ)| ^ a * ‖W.res d G i r n y‖ ≤ C * d.F τ ^ (2 - δ) := by
  obtain ⟨C,hC,e,he,h⟩ := hw.residual.2 a 0 δ hδ h1 (by linarith)
  refine ⟨C,hC,e,he,fun τ hτ J r hJ n hn y hy i => ?_⟩
  have h' := h τ hτ _ ⟨J,r,hJ,i,rfl⟩ n hn y hy 0 le_rfl
  rwa [norm_iteratedFDeriv_zero] at h'

theorem Valid.weights_bound {a m : ℝ} (ha : a ∈ Ioc 0 ε) (ha1 : a ≤ 1)
    (he : ∀ t : ℂ, ‖t‖ ≤ a → ∀ ψ ∈ Icc 0 a, (W.corner (t,ψ,m)).det ≠ 0) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ t : ℂ, ‖t‖ ≤ a → ∀ ψ ∈ Icc 0 a, ‖W.weights (t,ψ,m)‖ ≤ C := by
  have hc : IsCompact (Metric.closedBall (0 : ℂ) a ×ˢ Icc 0 a) :=
    (isCompact_closedBall _ _).prod isCompact_Icc
  have hs : ContinuousOn (fun z : ℂ × ℝ => W.weights (z.1,z.2,m))
      (Metric.closedBall (0 : ℂ) a ×ˢ Icc 0 a) := by
    intro z hz
    have ht := Metric.mem_closedBall.mp hz.1
    rw [dist_zero_right] at ht
    exact ((hw.weights_smooth (y := (z.2,m)) (Metric.closedBall_subset_closedBall ha1 hz.1)
      ⟨hz.2.1,hz.2.2.trans ha.2⟩ (he _ ht _ hz.2)).comp z
      (contDiffAt_fst.prodMk (contDiffAt_snd.prodMk contDiffAt_const))).continuousAt.continuousWithinAt
  obtain ⟨C,hC⟩ := hc.exists_bound_of_continuousOn hs
  exact ⟨max C 0,le_max_right _ _,fun t ht ψ hψ =>
    (hC (t,ψ) ⟨by simpa [Metric.mem_closedBall] using ht,hψ⟩).trans (le_max_left _ _)⟩

theorem Valid.eliminated (m : ℝ) (hp : (W.corner (0,0,m)).det ≠ 0) :
    d.Eliminated ε₀ G k θ γ m := by
  obtain ⟨a,ha,ha1,he⟩ := hw.disk_ne hp
  obtain ⟨N,hN⟩ := small_freq ha.1
  obtain ⟨C,hC,H⟩ := hw.corr_bound ha ha1 he 18
  refine ⟨a,⟨ha.1,ha.2.trans hw.width.2⟩,N,C,hC,
    fun r n ψ => W.elim (param r n,ψ,m),fun r n hn hn' => H _ _ hn (hN n hn'),?_⟩
  intro b δ h0 h1
  obtain ⟨D,hD,h⟩ := hw.weights_bound ha ha1 he
  obtain ⟨B,hB,e,hε,hr⟩ := hw.residual_bound b h0 h1
  refine ⟨(1+6*D)*B,by positivity,min a e,⟨lt_min ha.1 hε.1,min_le_left _ _⟩,
    fun τ hτ J r hJ n hn hn' ψ hψ => ?_⟩
  have hy : ψ ∈ Icc 0 a := ⟨hψ.2.1,hψ.2.2.trans (hτ.2.trans (min_le_left _ _))⟩
  have ht := hN n hn'
  rw [mul_assoc]
  exact Model.elim_norm hn (he _ ht ψ hy) hD (by positivity) (h _ ht ψ hy)
    (hr τ ⟨hτ.1,hτ.2.trans (min_le_right _ _)⟩ J r hJ n hn (ψ,m) hψ)

end QS.FrontierRows
