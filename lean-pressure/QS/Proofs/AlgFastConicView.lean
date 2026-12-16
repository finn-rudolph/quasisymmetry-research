module

public import QS.Proofs.AlgFastConicImage
public import QS.Proofs.AlgFastConicGround
public import QS.Lib.IndependentClockDimensionProjective
import Mathlib.Tactic.Ring

/-! The image of a weighted affine chart, with a change of scale
to any nonzero linear coordinate. The ambient Laurent field is fixed
throughout this change. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch ActiveClock Pressure IndependentClock

noncomputable section

variable {R : Subalgebra ℂ Germ} {F : Type} [Field F]
  {φ : R.toSubring →+* F} {e : Germ} {y : ℕ → F} {w : Polar}

structure View (φ : R.toSubring →+* F) (w : Polar) (e : Germ) (y : ℕ → F) : Prop where
  zero : Seen φ e 0
  x : Seen φ (e*w.X) (y 4)
  p : Seen φ (e*w.p) (y 5)
  t : Seen φ (e*w.T) (y 12)
  a : Seen φ (e*w.α) (y 40)
  b : Seen φ (e*w.β) (y 41)
  s : Seen φ (e^2*LaurentSeries.derivative ℂ w.β) (y 42)

namespace View

theorem of_lift {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}
    {e : R.toSubring} {x : ℕ → R.toSubring}
    (l : Shell.Lift e (state h) x quad) (hz : φ e = 0) :
    View φ (polar h) e.val (φ ∘ x) := by
  have hh (i : ℕ) (hi : i ∈ quad) : Seen φ (Shell.point e.val (state h) i) (φ (x i)) := by
    rw [← l i hi]; exact Seen.exact_val _
  have hu (i : ℕ) (hi : i ∈ quad) (ho : Shell.order i = 1) :
      Seen φ (e.val * state h i) (φ (x i)) := by
    simpa only [Shell.point,ho,pow_one] using hh i hi
  exact ⟨hz ▸ Seen.exact_val (φ := φ) e,hu 4 (by decide) (by decide),
    hu 5 (by decide) (by decide),hu 12 (by decide) (by decide),
    hu 40 (by decide) (by decide),hu 41 (by decide) (by decide),hh 42 (by decide)⟩

variable (q : View φ w e y) {z : Germ} {j : ℕ}
include q

theorem pivot (hz : Seen φ (e*z) (y j)) (hn : y j ≠ 0) :
    z ≠ 0 ∧ View φ w z⁻¹ (Slice.chart y j) := by
  have h := hz.inv hn
  obtain ⟨he,hz'⟩ := mul_ne_zero_iff.mp (hz.nz hn)
  have heq : (e*z)⁻¹*e = z⁻¹ := by rw [mul_inv_rev,mul_assoc,inv_mul_cancel₀ he,mul_one]
  have hu {a : Germ} {i : ℕ} (hi : i ≠ 42) (ha : Seen φ (e*a) (y i)) :
      Seen φ (z⁻¹*a) (Slice.chart y j i) := by
    simpa only [Slice.chart,hi,↓reduceIte,pow_one,← mul_assoc,heq] using h.mul ha
  refine ⟨hz',?_,hu (by decide) q.x,hu (by decide) q.p,hu (by decide) q.t,
    hu (by decide) q.a,hu (by decide) q.b,?_⟩
  · simpa only [heq,mul_zero] using h.mul q.zero
  change Seen φ _ ((y j)⁻¹^2*y 42)
  rw [← heq,mul_pow,mul_assoc]
  exact (h.pow 2).mul q.s

theorem finite_p (hp : y 5 ≠ 0) : w.p ≠ 0 ∧ View φ w w.c (Slice.chart y 5) :=
  q.pivot q.p hp

end View
end

end QS.Conic20
