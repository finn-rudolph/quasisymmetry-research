module

public import QS.Proofs.CurveNoPoleISupport
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Tactic

/-! Positive rational roots of the six frozen terminal eliminants. -/

public section
namespace QS.CurveNoPoleIProof
open Cert
noncomputable section

theorem tick_pos (ch : FiniteChart) {m : ℕ} (hm : 0 < m) : 0 < tick ch m := by
  unfold tick
  split <;> omega

@[expose] def exponent (ch : FiniteChart) (m d : ℕ) : ℚ := d / (tick ch m : ℚ)

private theorem exponent_pos {ch m d} (hm : 0 < m) (hd : d ∉ allowed ch m) :
    0 < exponent ch m d := by
  have hpos : 0 < d := Nat.pos_of_ne_zero (fun he => hd (he ▸ (allowed ch m).zero_mem))
  exact div_pos (by exact_mod_cast hpos) (by exact_mod_cast tick_pos ch hm)

private theorem not_integer {ch m d} (hm : 0 < m) (hd : d ∉ allowed ch m) (j : ℕ) :
    exponent ch m d ≠ j := by
  intro he
  have eq := (div_eq_iff (show (tick ch m : ℚ) ≠ 0 by exact_mod_cast (tick_pos ch hm).ne')).mp he
  have he' : d = j*tick ch m := by exact_mod_cast eq
  apply hd
  rw [he',← Nat.nsmul_eq_mul]
  exact (allowed ch m).nsmul_mem (tick_allowed ch m) j

private theorem not_fraction {ch m d} (hm : 0 < m) (hd : d ∉ allowed ch m)
    (hs : ch.exceptional) : 5*exponent ch m d ≠ 3 := by
  intro h
  have hT : tick ch m = 5*m := by simp [tick,hs]
  unfold exponent at h
  rw [hT,Nat.cast_mul] at h
  have hn : (m : ℚ) ≠ 0 := by exact_mod_cast hm.ne'
  field_simp [hn] at h
  norm_num at h
  have e : (d : ℚ) = m*3 := by linarith only [h]
  have eq : d = m*3 := by exact_mod_cast e
  exact hd ⟨3,eq,by simp [FiniteChart.gap]⟩

private theorem quadratic (r : ℚ) : 6*r^2-10*r+3 ≠ 0 := by
  intro h
  have H : IsSquare (7 : ℚ) := ⟨6*r-5,by nlinarith only [h]⟩
  exact (show ¬IsSquare 7 from (by decide : Nat.Prime 7).not_isSquare)
    ((Rat.isSquare_natCast_iff (n := 7)).mp H)

theorem nonrootR1 {m d} (hm : 0 < m) (hd : d ∉ allowed .boundedOne m) :
    let r := (exponent .boundedOne m d : ℂ)
    35*r^3-70*r^2+4*r-8 ≠ 0 := by
  let r := exponent .boundedOne m d
  dsimp only
  intro H
  have hh : 35*r^3-70*r^2+4*r-8 = 0 := by exact_mod_cast H
  have he : (r-2)*(35*r^2+4) = 0 := by linear_combination hh
  have hr := not_integer hm hd 2
  rcases mul_eq_zero.mp he with h | h
  · exact hr (by simpa [r] using sub_eq_zero.mp h)
  · nlinarith [sq_nonneg r]

theorem nonrootR2 {m d} (hm : 0 < m) (hd : d ∉ allowed .boundedTwo m) :
    let r := (exponent .boundedTwo m d : ℂ)
    2*r^3-r^2-r ≠ 0 := by
  let r := exponent .boundedTwo m d
  dsimp only
  intro H
  have hh : 2*r^3-r^2-r = 0 := by exact_mod_cast H
  have he : r*(r-1)*(2*r+1) = 0 := by linear_combination hh
  have hr := not_integer hm hd 1
  have hp : 0 < r := exponent_pos hm hd
  rcases mul_eq_zero.mp he with h | h
  · rcases mul_eq_zero.mp h with h | h
    · exact hp.ne' h
    · exact hr (by simpa [r] using sub_eq_zero.mp h)
  · linarith

theorem nonrootInt {ch m d} (hm : 0 < m) (hd : d ∉ allowed ch m) (j : ℕ) :
    (exponent ch m d : ℂ) - j ≠ 0 := by
  intro e
  exact not_integer hm hd j (by exact_mod_cast sub_eq_zero.mp e)

theorem nonrootExceptional {ch m d} (hm : 0 < m) (hd : d ∉ allowed ch m) (hs : ch.exceptional) :
    let r := (exponent ch m d : ℂ)
    5*r^4-38*r^3+101*r^2-108*r+36 ≠ 0 := by
  let r := exponent ch m d
  dsimp only
  intro H
  have hh : 5*r^4-38*r^3+101*r^2-108*r+36 = 0 := by exact_mod_cast H
  have h : (5*r-3)*(r-3)*(r-2)^2 = 0 := by linear_combination hh
  apply (mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr (not_fraction hm hd hs)) ?_) (pow_ne_zero _ ?_)) h
  · exact sub_ne_zero.mpr (by simpa using not_integer hm hd 3)
  · exact sub_ne_zero.mpr (by simpa using not_integer hm hd 2)

theorem nonrootGeneric {m d} (hm : 0 < m) (hd : d ∉ allowed .wallTwo m) :
    let r := (exponent .wallTwo m d : ℂ)
    (r-3)*(r-2)*(24*r^6-112*r^5+222*r^4-228*r^3+115*r^2-21*r) ≠ 0 := by
  let r := exponent .wallTwo m d
  dsimp only
  intro H
  have hh : (r-3)*(r-2)*(24*r^6-112*r^5+222*r^4-228*r^3+115*r^2-21*r) = 0 := by exact_mod_cast H
  have h : (r-3)*(r-2)*r*(r-1)*(6*r^2-10*r+3)*(4*r^2-8*r+7) = 0 := by linear_combination hh
  have hn (j : ℕ) : r-j ≠ 0 := sub_ne_zero.mpr (not_integer hm hd _)
  have hq : 4*r^2-8*r+7 ≠ 0 := by nlinarith [sq_nonneg (r-1)]
  apply mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero ?_ ?_) (exponent_pos hm hd).ne') ?_) (quadratic r)) hq h
  · simpa using hn 3
  · simpa using hn 2
  · simpa using hn 1

end
end QS.CurveNoPoleIProof
