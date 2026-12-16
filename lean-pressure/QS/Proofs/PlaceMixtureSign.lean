module

public import QS.Lib.ParticularPlaceShifts
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A shorter end of K for the positive tilt square. The polynomial
is the M₄ numerator after the Q₄ substitution in X151/mixed_cert.txt.
Positivity of n⁴ alone excludes its roots, so A₄₂ is not needed. -/

@[expose] public section

namespace QS.PressurePlace.Pole.K

noncomputable section

def cubic {L : Type*} [CommRing L] (w : L) :=
  2759893303587759464792833908139516013230028412612196504373821440*w^3 +
  29772906687381931444052502912801784667463540554156976306199314432*w^2 +
  84448742276874703488345645444657331422596027111859458856624368256*w +
  12737998942263583437426114358014902985010610415183259066326738385

theorem cubic_negative {s : ℝ} (hs : 1 < s) : cubic (-s) < 0 := by
  let a : ℝ := 2759893303587759464792833908139516013230028412612196504373821440
  let b : ℝ := 29772906687381931444052502912801784667463540554156976306199314432
  let c : ℝ := 84448742276874703488345645444657331422596027111859458856624368256
  let d : ℝ := 12737998942263583437426114358014902985010610415183259066326738385
  have ha : 0 < a := by norm_num [a]
  have hd : 0 < d := by norm_num [d]
  have hu : 0 < s := by linarith
  change a*(-s)^3 + b*(-s)^2 + c*(-s) + d < 0
  rcases le_total 4 s with h|h
  · have hh : 0 < (2*a*s-b)^2 + (4*a*c-b^2-a*d) :=
      add_pos_of_nonneg_of_pos (sq_nonneg _) (by norm_num [a,b,c,d])
    have he := add_pos_of_pos_of_nonneg (mul_pos hu hh)
      (mul_nonneg (mul_pos ha hd).le (sub_nonneg.mpr h))
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ 4*a by positivity)
    linarith only [he]
  have h₁ : 0 < a-b+c-d := by norm_num [a,b,c,d]
  have h₄ : 0 < 64*a-16*b+4*c-d := by norm_num [a,b,c,d]
  have ht : 0 < b-5*a-a*s := by
    have hg : 0 < b-9*a := by norm_num [a,b]
    linarith only [hg,mul_le_mul_of_nonneg_left h ha.le]
  have e₁ := mul_nonneg (sub_nonneg.mpr h) h₁.le
  have e₄ := mul_pos (sub_pos.mpr hs) h₄
  have e₀ := mul_nonneg (mul_nonneg (sub_nonneg.mpr hs.le) (sub_nonneg.mpr h)) ht.le
  linarith only [e₁,e₄,e₀]

theorem exclude {n w : ℝ} (hn : n ≠ 0)
    (hν : 1129917517852406580844382015488*(n:ℂ)^4 =
      -65*(194965423488*(w:ℂ)+362101695761)*(15388851992032640*(w:ℂ)+92323091735843783))
    (hm : cubic (w:ℂ) = 0) : False := by
  have hν' : 1129917517852406580844382015488*n^4 =
      -65*(194965423488*w+362101695761)*(15388851992032640*w+92323091735843783) := by
    exact_mod_cast hν
  have hs : 1 < -w := by
    by_contra! h
    have hc := mul_pos (show 0 < 194965423488*w+362101695761 by linarith)
      (show 0 < 15388851992032640*w+92323091735843783 by linarith)
    linarith only [hc,hν',pow_pos (sq_pos_of_ne_zero hn) 2]
  have he : cubic w = 0 := by unfold cubic at hm ⊢; exact_mod_cast hm
  have h₀ := cubic_negative hs
  rw [neg_neg,he] at h₀
  exact lt_irrefl _ h₀

end
end QS.PressurePlace.Pole.K
