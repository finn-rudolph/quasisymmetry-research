module

public import QS.Proofs.GermPoleBounds
import QS.Proofs.GermPoleCoverRegular
import Mathlib.Tactic.LinearCombination

namespace QS.GermPole.Frame
open HahnSeries LaurentBoundary
open GermCell (State Chart scaled exponent)
variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)] (g : Frame K)

private theorem linear_improvement {f h : LaurentSeries K} {κ : K} {j : ℤ} {a b : K}
    (hκ : κ ≠ 0) (af : At κ f j a) (ah : At κ h j b) (r s : ℚ) (hh : (r:K)*a-(s:K)*b = 0) :
    (j : WithTop ℤ) < ((r:LaurentSeries K)*f-(s:LaurentSeries K)*h).orderTop := by
  have he := at_sub (at_scale hκ af r) (at_scale hκ ah s)
  rw [hh] at he
  exact he.strict

/-- When both x and ℓ are bounded, their leading coefficients at zero may vanish until
the face equations force them to be units on the wall. -/
public theorem regular (hx : 0 ≤ g.s.x.orderTop) (hl : 0 ≤ g.s.l.orderTop) :
    g.BoundedCell ∨ g.WallCell := by
  obtain ⟨j,hj,hz,hactual⟩ := GermCell.bounded_primary_index g.s.z
  let p := g.point .Z 0 0 j
  have ax : At g.κ g.s.x 0 p.X := At.of_bound g.hκ hx
  have al : At g.κ g.s.l 0 p.L := At.of_bound g.hκ hl
  have az : At g.κ g.s.z j p.P := At.of_bound g.hκ hz
  have sys : FaceSystem .Z p := g.faces .Z hx hl hz
  have hm : p.m = 0 := g.exp_zero
  have hb : p.b = 0 := g.exp_zero
  have hq : 0 ≤ p.q := g.exp_nonneg.mpr hj
  have H := CoverRegular.classify p sys g.dl g.hf (g.polarSpin hactual) hm hb hq
  have hdiff (a b : ℚ) (he : (a:K)*p.L-(b:K)*p.X = 0) :=
    linear_improvement g.hκ al ax a b he
  rcases H with ⟨hq0,hxx,hroot⟩ | ⟨hq1,hxx,hr₁,hr₂⟩
  · left
    change p.X^2 - g.param 1 = 0 at hxx
    have hj0 : j = 0 := GermCell.exponent_injective g.hn (hq0.trans g.exp_zero.symm)
    have af := at_sub (ax.mul ax g.hκ) (At.constant g.κ (g.param 1))
    have he : p.X*p.X-g.param 1 = 0 := by simpa [sq] using hxx
    rw [he] at af
    refine ⟨?_, ?_, by simpa [hj0] using hz⟩
    · simpa only [← sq, ← g.hparam, add_zero, WithTop.coe_zero] using af.strict
    · rcases mul_eq_zero.mp hroot with h | h
      · left
        simpa using hdiff 1 1 (by simpa using h)
      · right
        simpa using hdiff 1 2 (by simpa using eq_zero_of_pow_eq_zero h)
  · right
    change p.X^2 - g.param 1 = 0 at hxx
    have hsum := g.exp_eq_one.mp hq1
    have hPorder := hactual (g.exp_pos.mp (hq1 ▸ zero_lt_one : 0 < p.q))
    have hX : p.X ≠ 0 := by
      intro hz
      apply g.hf
      simpa [hz] using hxx
    have hL : p.L ≠ 0 := by
      intro hzero
      apply hX
      rcases mul_eq_zero.mp hr₁ with he | he <;> rw [hzero] at he <;> simpa using he
    refine ⟨ax.eq_order g.hκ hX, al.eq_order g.hκ hL, g.order_sum hPorder hsum, ?_⟩
    by_cases he : p.L-2*p.X = 0
    · left
      simpa using hdiff 1 2 (by simpa using he)
    · have hratio := (mul_eq_zero.mp hr₁).resolve_left he
      have hP := (mul_eq_zero.mp hr₂).resolve_left he
      have atz := at_tsquare g.hκ g.atT az hsum
      refine Or.inr ⟨?_, ?_⟩
      · simpa using hdiff 3 4 (by simpa using hratio)
      · simpa [sub_eq_add_neg] using
          at_affine_pos g.hκ atz 1 (-4) (by push_cast; linear_combination hP)

end QS.GermPole.Frame
