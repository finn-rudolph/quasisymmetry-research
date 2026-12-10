module

public import QS.Defs.CertPlaceMeaning
public import QS.Lib.CertPlaceArithmetic
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.Ring

/-! Arithmetic of integral representatives modulo the maximal ideal of an additive valuation. -/

public section
namespace QS.Cert.Place

variable {F : Type} [Field F] (ν : AddValuation F (WithTop ℤ))

theorem qeval_eq_value {K : Type*} [Field K] [CharZero K] (p : Poly) (x : ℕ → K) : p.qeval x = p.value x := by
  simp [Poly.qeval, Poly.value, div_eq_mul_inv, mul_comm]

theorem rat_integral [Algebra ℂ F] [CharZero F] (hp : TStar.IsPlace ν) (r : ℚ) :
    0 ≤ ν (r : F) := by
  by_cases hr : r = 0
  · simp [hr]
  · have h := hp.trivial_on_const (r : ℂ) (by exact_mod_cast hr)
    simpa using h.ge

private theorem add_pos_right {u v : WithTop ℤ} (hu : 0 ≤ u) (hv : 0 < v) : 0 < u + v := by
  cases u using WithTop.recTopCoe <;> cases v using WithTop.recTopCoe <;> simp_all [← WithTop.coe_add]
  exact add_pos_of_nonneg_of_pos hu hv

/-- Both the integral value and its congruence to a proposed residue representative. -/
@[expose] def Represents (a b : F) := 0 ≤ ν a ∧ 0 < ν (a-b)

theorem Represents.same {a : F} (ha : 0 ≤ ν a) : Represents ν a a := by simp [Represents, ha]

theorem Represents.add {a b c d : F} (h : Represents ν a b) (h' : Represents ν c d) :
    Represents ν (a+c) (b+d) := by
  exact ⟨ν.map_le_add h.1 h'.1, by simpa [add_sub_add_comm] using ν.map_lt_add h.2 h'.2⟩

theorem Represents.mul {a b c d : F} (h : Represents ν a b) (h' : Represents ν c d) :
    Represents ν (a*c) (b*d) := by
  have hb : 0 ≤ ν b := by simpa using ν.map_le_sub h.1 h.2.le
  refine ⟨by rw [ν.map_mul]; exact add_nonneg h.1 h'.1, ?_⟩
  rw [show a*c-b*d = c*(a-b)+b*(c-d) by ring]
  apply ν.map_lt_add <;> rw [ν.map_mul]
  · exact add_pos_right h'.1 h.2
  · exact add_pos_right hb h'.2

theorem Represents.pow {a b : F} (h : Represents ν a b) (n : ℕ) : Represents ν (a^n) (b^n) := by
  induction n with
  | zero => simp [Represents]
  | succ n ih => simpa [pow_succ] using ih.mul ν h

theorem Represents.mono {a b : ℕ → F} (h : ∀ i, Represents ν (a i) (b i)) (m : ℕ) :
    Represents ν (mono a m) (mono b m) := by
  unfold QS.Cert.mono
  generalize Finset.range m = s
  induction s using Finset.induction_on with
  | empty => simp [Represents]
  | insert i s hi ih => simpa [hi] using ((h i).pow ν (digit m i)).mul ν ih

theorem val_zpow_one {z : F} (hz : ν z = 1) (n : ℤ) : ν (z ^ n) = (n : WithTop ℤ) := by
  have H (k : ℕ) : ν (z ^ k) = ((k : ℤ) : WithTop ℤ) := by
    rw [ν.map_pow, hz]
    change k • ((1 : ℤ) : WithTop ℤ) = _
    rw [← WithTop.coe_nsmul]; simp
  cases n with
  | ofNat k => simpa only [Int.ofNat_eq_natCast, zpow_natCast] using H k
  | negSucc k => rw [zpow_negSucc, ν.map_inv, H]; rfl

end QS.Cert.Place
