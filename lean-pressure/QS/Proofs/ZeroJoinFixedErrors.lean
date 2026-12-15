module

public import QS.Proofs.ZeroJoinFixedLimits
import Mathlib.Analysis.SpecialFunctions.Pow.Continuity

/-! Negligible terms after normalization. In the product for the second return
condition the denominator is M² and the available exponent is 5/2. -/

public section

namespace QS.Meridian.Fixed.Scale.Pick

open Filter Topology
open scoped ContDiff

variable {b : Scale} (p : b.Pick) {g j : E3 → ℝ}

private theorem mode_bound {a : ℝ} (hg : Bound b.D b.F a g) :
    ∃ L ≥ 0, ∀ᶠ ε in b.filt, ‖b.f.mode g (p.x ε) b.n‖ ≤ L * b.F ε ^ a := by
  obtain ⟨L, hL, hl⟩ := hg
  refine ⟨L, hL, ?_⟩
  filter_upwards [p.mem, hl.filter_mono b.small] with ε hx he
  exact norm_fourierCoeffOn_le (h := fun φ => (g (rotatePoint b.f.o b.f.e φ (p.x ε)) : ℂ))
    (fun φ _ => by rw [Complex.norm_real]; exact he _ (b.inv ε _ hx φ)) _

private theorem small_scaled (k : ℕ) (L : ℝ) (hL : 0 ≤ L) {y : ℝ → ℂ}
    (hy : ∀ᶠ ε in b.filt, ‖y ε‖ ≤ L * b.F ε ^ ((k:ℝ)+1/2)) :
    Tendsto (fun ε => (b.M ε ^ k)⁻¹ • y ε) b.filt (𝓝 0) := by
  have hp : (0:ℝ) < 1/2 := by norm_num
  have ht : Tendsto (fun ε => L * b.F ε ^ (1/2:ℝ)) b.filt (𝓝 0) := by
    have h := (Real.continuousAt_rpow_const 0 (1/2) (.inr hp.le)).tendsto.comp b.tends_F
    simpa only [Real.zero_rpow hp.ne', mul_zero, Function.comp_def] using
      (tendsto_const_nhds (x := L)).mul h
  apply squeeze_zero_norm' _ ht
  filter_upwards [hy, b.pos] with ε he hs
  have hF : 0 ≤ b.F ε := b.data.estimates.rapid.nonneg _
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr (pow_pos hs.1 _)),
    inv_mul_le_iff₀ (pow_pos hs.1 _)]
  rw [Real.rpow_add_of_nonneg hF (Nat.cast_nonneg _) hp.le, Real.rpow_natCast] at he
  refine he.trans ?_
  calc _ = b.F ε ^ k * (L * b.F ε ^ (1/2:ℝ)) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hF hs.2 k) (by positivity)

theorem error (hg : Controlled b.U b.D b.F 2 g) : p.Seen g 0 := by
  obtain ⟨L,hL,he⟩ := p.mode_bound (hg.bound ((1:ℕ) + 1/2 : ℝ) (by norm_num) (by norm_num))
  refine ⟨hg.smooth, ?_⟩
  simpa only [m, coeff, pow_one] using small_scaled (b := b) 1 L hL he

theorem error_product (hg : Controlled b.U b.D b.F 1 g)
    (hj : Controlled b.U b.D b.F 2 j) :
    Tendsto (fun ε => b.m g ε (p.x ε) * b.m j ε (p.x ε)) b.filt (𝓝 0) := by
  obtain ⟨L,hL,he⟩ := p.mode_bound (hg.bound (3/4) (by norm_num) (by norm_num))
  obtain ⟨K,hK,hk⟩ := p.mode_bound (hj.bound (7/4) (by norm_num) (by norm_num))
  let y := fun ε => b.f.mode g (p.x ε) b.n * b.f.mode j (p.x ε) b.n
  have hy : ∀ᶠ ε in b.filt, ‖y ε‖ ≤ L*K*b.F ε ^ (((2:ℕ):ℝ)+1/2) := by
    filter_upwards [he, hk] with ε h h'
    unfold y
    rw [show (((2:ℕ):ℝ)+1/2) = 3/4 + 7/4 by norm_num,
      Real.rpow_add_of_nonneg (show 0 ≤ b.F ε from b.data.estimates.rapid.nonneg _)
        (by norm_num) (by norm_num), mul_mul_mul_comm, norm_mul]
    exact mul_le_mul h h' (norm_nonneg _) ((norm_nonneg _).trans h)
  refine (small_scaled 2 _ (mul_nonneg hL hK) hy).congr (fun ε => ?_)
  simp only [m, coeff, y, Complex.real_smul, pow_two, mul_inv, Complex.ofReal_mul]
  ring

end QS.Meridian.Fixed.Scale.Pick
