module

public import QS.Proofs.IsoFixedPeriod
import Mathlib.Topology.Order.LeftRightNhds

/-! A violating slab gives a strictly positive normalization, by the
maximum of the six-component norm. As in ZeroJoinFixedNormalize, take
an ultrafilter through these slabs. Every component has zero limit at
the maximizing points, contradicting their normalized norm one. -/

public section

namespace QS.Meridian.IsoFixed.Family

open Set Filter Topology
open Fixed (coeff)

variable (b : Family)

private theorem scale_norm (x : E3) (L : ℝ) (hL : 0 < L) :
    ‖b.state L x‖ = L⁻¹ * ‖b.state 1 x‖ := by
  have he : b.state L x = L⁻¹ • b.state 1 x := by
    funext i
    simp only [state, coeff, inv_one, one_smul, Pi.smul_apply]
  rw [he, norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hL)]

private theorem normalize {ε a : ℝ} (he : ∃ x ∈ b.D ε, b.F ε ^ a < ‖b.state 1 x‖) :
    ∃ (M : ℝ) (x : E3), (0 < M ∧ b.F ε ^ a ≤ M) ∧
      (∀ z ∈ b.D ε, ‖b.state M z‖ ≤ 1) ∧ x ∈ b.D ε ∧ ‖b.state M x‖ = 1 := by
  obtain ⟨z,hz,hz'⟩ := he
  obtain ⟨x,hx,hm⟩ := (b.compact ε).exists_isMaxOn ⟨z,hz⟩
    ((b.state_cont 1).norm.mono (b.sub ε))
  have hs : b.F ε ^ a < ‖b.state 1 x‖ := hz'.trans_le (hm hz)
  have hp := (Real.rpow_nonneg (b.data.estimates.rapid.nonneg _) _).trans_lt hs
  refine ⟨‖b.state 1 x‖,x,⟨hp,hs.le⟩,?_,hx,?_⟩
  · intro y hy
    rw [b.scale_norm _ _ hp, inv_mul_le_iff₀ hp, mul_one]
    exact hm hy
  rw [b.scale_norm _ _ hp, inv_mul_cancel₀ hp.ne']

theorem state_bound (loss : ℝ) (hl : 0 < loss) (hu : loss ≤ 1 / 2) :
    ∀ᶠ ε in 𝓝[>] (0:ℝ), ∀ x ∈ b.D ε, ‖b.state 1 x‖ ≤ b.F ε ^ (3 / 2 - loss) := by
  by_contra hn
  let a := 3 / 2 - loss
  have he : ∃ᶠ ε in 𝓝[>] (0:ℝ), ∃ x ∈ b.D ε, b.F ε ^ a < ‖b.state 1 x‖ := by
    simpa only [a,Filter.Frequently, not_exists, not_and, not_lt] using hn
  obtain ⟨l,hl'⟩ := exists_ultrafilter_iff.mpr (frequently_iff_neBot.mp he)
  obtain ⟨hsmall,hbad⟩ := le_inf_iff.mp hl'
  choose! M x h using (show ∀ ε, (∃ z ∈ b.D ε, b.F ε ^ a < ‖b.state 1 z‖) →
      ∃ (M : ℝ) (x : E3), (0 < M ∧ b.F ε ^ a ≤ M) ∧
        (∀ z ∈ b.D ε, ‖b.state M z‖ ≤ 1) ∧ x ∈ b.D ε ∧ ‖b.state M x‖ = 1 from
    fun _ hy => b.normalize hy)
  have he' : ∀ᶠ ε in (l : Filter ℝ), ∃ z ∈ b.D ε, b.F ε ^ a < ‖b.state 1 z‖ :=
    le_principal_iff.mp hbad
  let u : Scale := ⟨b,l,hsmall,M,loss,hl,hu,he'.mono (fun ε hε => (h ε hε).1),
    he'.mono (fun ε hε => (h ε hε).2.1)⟩
  let p : u.Pick := ⟨x,he'.mono (fun ε hε => (h ε hε).2.2.1)⟩
  have hz := p.state_zero.norm
  rw [norm_zero] at hz
  exact zero_ne_one (tendsto_nhds_unique hz
    (tendsto_const_nhds.congr' (he'.mono fun ε hε => (h ε hε).2.2.2.symm)))

private theorem coord {w : ℝ} {x : E3} (h : ‖b.state 1 x‖ ≤ w) (i : Fin 6) :
    ‖b.f.mode (b.y i) x b.n‖ ≤ w := by
  simpa only [state, coeff, inv_one, one_smul] using
    (norm_le_pi_norm (b.state 1 x) i).trans h

/-- The five terms of Proposition B. The threshold absorbs constants
because the order estimates are available with arbitrarily small losses. -/
theorem five (τ : ℝ) (hτ : 0 < τ) :
    ∃ ε₀ > 0, ∀ ε ∈ Ioc 0 ε₀, ∀ x ∈ b.D ε,
      ‖b.f.mode (b.f.y b.v) x b.n‖ + ‖b.f.mode (b.f.d b.v) x b.n‖ +
      ‖b.f.mode (b.f.u b.v) x b.n‖ + ‖b.f.mode (along b.f.P (b.f.d b.v)) x b.n‖ +
      ‖b.f.mode b.H x b.n‖ ≤
        if b.F ε = 0 then 0 else 5 * b.F ε ^ ((3:ℝ) / 2 - τ) := by
  let δ := min τ (1/2)
  have hδ : 0 < δ := lt_min hτ (by norm_num)
  have hu : δ ≤ 1 / 2 := min_le_right _ _
  have small := b.state_bound δ hδ hu
  obtain ⟨ε₀,hε₀,hh⟩ := mem_nhdsGT_iff_exists_Ioc_subset.mp
    (small.and (b.data.estimates.rapid.small 0))
  refine ⟨ε₀,hε₀,fun ε hε x hx => ?_⟩
  let w := b.F ε ^ (3/2 - δ)
  have hs : ‖b.state 1 x‖ ≤ w := (hh hε).1 x hx
  calc _ ≤ w + w + w + w + w :=
          add_le_add (add_le_add (add_le_add (add_le_add (b.coord hs 0) (b.coord hs 1))
            (b.coord hs 2)) (b.coord hs 3)) (b.coord hs 4)
    _ = 5 * w := by ring
    _ ≤ _ := by
      split_ifs with h
      · simp only [w,h,Real.zero_rpow (show 3/2 - δ ≠ 0 by linarith),mul_zero,le_refl]
      have hp := lt_of_le_of_ne (show 0 ≤ b.F ε from b.data.estimates.rapid.nonneg _) (Ne.symm h)
      have hle : b.F ε ≤ 1 := by simpa only [F, pow_zero] using (hh hε).2
      exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_ge hp hle
        (sub_le_sub_left (min_le_left _ _) _)) (by norm_num)

end QS.Meridian.IsoFixed.Family
