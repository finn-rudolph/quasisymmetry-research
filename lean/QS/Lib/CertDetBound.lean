module

public import QS.Lib.CertModTools
public import Mathlib.LinearAlgebra.Matrix.AbsoluteValue
import Mathlib.Algebra.Ring.Commute
import Mathlib.Data.Int.NatAbs

public section
namespace QS.Cert.ModArith

theorem maxAbsL_mem {z : ℤ} {l : List ℤ} (h : z ∈ l) : z.natAbs ≤ maxAbsL l := by
  induction l with
  | nil => contradiction
  | cons a t ih =>
    change _ ≤ maxN (absZ a) (maxAbsL t)
    rw [maxN_eq, absZ_eq]
    rcases List.mem_cons.mp h with rfl | h
    · exact le_max_left _ _
    · exact (ih h).trans (le_max_right _ _)

theorem maxAbsL_getD (l : List ℤ) (k : ℕ) : (l.getD k 0).natAbs ≤ maxAbsL l := by
  by_cases hk : k < l.length
  · simpa [List.getD, List.getElem?_eq_getElem hk] using maxAbsL_mem (List.getElem_mem (l := l) hk)
  · simp [List.getD, List.getElem?_eq_none (by omega : l.length ≤ k)]

theorem det_natAbs_le {n c : ℕ} (A : Matrix (Fin n) (Fin n) ℤ)
    (h : ∀ i j, (A i j).natAbs ≤ c) : A.det.natAbs ≤ n.factorial * c ^ n := by
  have hx (i j) : AbsoluteValue.abs (A i j) ≤ (c : ℤ) := by
    change |A i j| ≤ (c : ℤ)
    rw [← Int.natCast_natAbs]; exact_mod_cast h i j
  have hd := Matrix.det_le hx
  change |A.det| ≤ _ at hd
  rw [← Int.natCast_natAbs] at hd
  simp only [Fintype.card_fin, nsmul_eq_mul] at hd
  exact_mod_cast hd

@[simp] theorem cast_negPow {M : ℕ} (hm : 0 < M) (k : ℕ) : (negPow M k : ZMod M) = (-1) ^ k := by
  rw [neg_one_pow_eq_pow_mod_two]
  unfold negPow
  rcases Nat.mod_two_eq_zero_or_one k with h | h <;> simp [raw_mod, h, Nat.cast_sub hm]

theorem lift_checked {M F V : ℕ} {actual claim : ℤ} (bound : actual.natAbs + claim.natAbs < M)
    (hval : (actual : ZMod M) * F = V) (hunit : F.gcd M = 1)
    (hv : V = modZ M claim * F % M) : actual = claim := by
  have hm : 0 < M := by omega
  rw [hv, ZMod.natCast_mod, Nat.cast_mul, cast_modZ hm] at hval
  have he := ((ZMod.isUnit_iff_coprime F M).mpr hunit).mul_left_inj.mp hval
  have hd := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ _).mp he
  have := Int.natAbs_add_le claim (-actual)
  have hb : (claim - actual).natAbs < (M : ℤ).natAbs := by
    rw [sub_eq_add_neg]; simp only [Int.natAbs_neg, Int.natAbs_natCast] at *; omega
  exact (sub_eq_zero.mp (Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hd hb)).symm

end QS.Cert.ModArith
