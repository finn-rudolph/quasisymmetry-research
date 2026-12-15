module

public import QS.Proofs.ZeroJoinFixedVanishing
import Mathlib.Topology.Order.LeftRightNhds

/-! Normalize by the maximum of F and the largest six-component norm.
A bad slab gives a strictly positive divisor even without assuming F > 0.
The lower bound at a maximizing point survives this choice of scale. -/

public section

namespace QS.Meridian.Fixed.Family

open Set Filter Topology
open scoped ContDiff

variable (b : Family)

private theorem scale_norm (x : E3) (L : ℝ) (hL : 0 < L) :
    ‖b.state L x‖ = L⁻¹ * ‖b.state 1 x‖ := by
  have he : b.state L x = L⁻¹ • b.state 1 x := by
    funext i
    simp only [state, coeff, inv_one, one_smul, Pi.smul_apply]
  rw [he, norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hL)]

private theorem normalize {ε η : ℝ} (hη : 0 < η)
    (he : ∃ x ∈ b.D ε, η * b.F ε < ‖b.state 1 x‖) :
    ∃ (M : ℝ) (x : E3), (0 < M ∧ b.F ε ≤ M) ∧
      (∀ z ∈ b.D ε, ‖b.state M z‖ ≤ 1) ∧ x ∈ b.D ε ∧ min η 1 ≤ ‖b.state M x‖ := by
  obtain ⟨z,hz,hz'⟩ := he
  obtain ⟨x,hx,hm⟩ := (b.compact ε).exists_isMaxOn ⟨z,hz⟩
    ((b.state_cont 1).norm.mono (b.sub ε))
  have hF : 0 ≤ b.F ε := b.data.estimates.rapid.nonneg _
  have hx' : η * b.F ε < ‖b.state 1 x‖ := hz'.trans_le (hm hz)
  let M := max (b.F ε) ‖b.state 1 x‖
  have hM : 0 < M := lt_max_of_lt_right ((mul_nonneg hη.le hF).trans_lt hx')
  refine ⟨M,x,⟨hM,le_max_left _ _⟩,?_,hx,?_⟩
  · intro y hy
    rw [b.scale_norm _ _ hM, inv_mul_le_iff₀ hM, mul_one]
    exact le_trans (hm hy) (le_max_right _ _)
  · rw [b.scale_norm _ _ hM, le_inv_mul_iff₀ hM]
    unfold M
    rcases le_total (b.F ε) ‖b.state 1 x‖ with h | h
    · rw [max_eq_right h]
      exact mul_le_of_le_one_right (norm_nonneg _) (min_le_right _ _)
    · rw [max_eq_left h, mul_comm]
      exact (mul_le_mul_of_nonneg_right (min_le_left _ _) hF).trans hx'.le

theorem state_small (η : ℝ) (hη : 0 < η) :
    ∀ᶠ ε in 𝓝[>] (0:ℝ), ∀ x ∈ b.D ε, ‖b.state 1 x‖ ≤ η * b.F ε := by
  by_contra hn
  have he : ∃ᶠ ε in 𝓝[>] (0:ℝ), ∃ x ∈ b.D ε, η * b.F ε < ‖b.state 1 x‖ := by
    simpa only [Filter.Frequently, not_exists, not_and, not_lt] using hn
  obtain ⟨l,hl⟩ := exists_ultrafilter_iff.mpr (frequently_iff_neBot.mp he)
  obtain ⟨hsmall,hbad⟩ := le_inf_iff.mp hl
  choose! M x h using (show ∀ ε, (∃ z ∈ b.D ε, η * b.F ε < ‖b.state 1 z‖) →
      ∃ (M : ℝ) (x : E3), (0 < M ∧ b.F ε ≤ M) ∧
        (∀ z ∈ b.D ε, ‖b.state M z‖ ≤ 1) ∧ x ∈ b.D ε ∧ min η 1 ≤ ‖b.state M x‖ from
    fun _ hy => b.normalize hη hy)
  have he' : ∀ᶠ ε in (l : Filter ℝ), ∃ z ∈ b.D ε, η * b.F ε < ‖b.state 1 z‖ :=
    le_principal_iff.mp hbad
  let u : Scale := ⟨b,l,hsmall,M,he'.mono (fun ε hε => (h ε hε).1),
    he'.mono (fun ε hε => (h ε hε).2.1)⟩
  let p : u.Pick := ⟨x,he'.mono (fun ε hε => (h ε hε).2.2.1)⟩
  have hz := p.state_zero.norm
  rw [norm_zero] at hz
  exact (not_le.mpr (lt_min hη one_pos))
    (ge_of_tendsto hz (he'.mono fun ε hε => (h ε hε).2.2.2))

end QS.Meridian.Fixed.Family
