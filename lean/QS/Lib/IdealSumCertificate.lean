module

public import QS.Proofs.CertSumSound
public import QS.Lib.CertSum
public import Mathlib.RingTheory.Ideal.Span
public import Mathlib.Algebra.Algebra.Rat
import Mathlib.Tactic.LinearCombination

/-! Integer row-combination certificates give ideal membership over any rational algebra. -/

public section
namespace QS.Cert

variable {A : Type} [CommRing A] [Algebra ℚ A]

theorem mem_ideal_of_checkSum (x : ℕ → A) (I : Ideal A) (p : CPoly) (d : ℕ) (hd : d ≠ 0)
    (qs : List (CPoly × CPoly)) (h : checkSum (([(-(d : ℤ), 0)],p)::qs) = true)
    (hq : ∀ t ∈ qs, eval x t.2 ∈ I) : eval x p ∈ I := by
  have he := CertSumSound.proof _ h A x
  simp only [List.map_cons, List.sum_cons] at he
  have hc : eval x [(-(d : ℤ), 0)] = -(d : A) := by simp [eval, mono_zero]
  rw [hc] at he
  let f := fun t : CPoly × CPoly => eval x t.1 * eval x t.2
  have hs : (qs.map f).sum ∈ I := by
    apply I.list_sum_mem
    intro a ha
    obtain ⟨t, ht, rfl⟩ := List.mem_map.mp ha
    exact I.mul_mem_left _ (hq t ht)
  have hm : (d : A) * eval x p = (qs.map f).sum := by
    change -(d : A) * eval x p + (qs.map f).sum = 0 at he
    linear_combination -he
  have hdi : algebraMap ℚ A (d : ℚ)⁻¹ * (d : A) = 1 := by
    rw [← map_natCast (algebraMap ℚ A), ← map_mul, inv_mul_cancel₀ (Nat.cast_ne_zero.mpr hd), map_one]
  rw [← one_mul (eval x p), ← hdi, mul_assoc, hm]
  exact I.mul_mem_left _ hs

theorem span_range_rat_scale {ι : Type*} (k : ι → ℚ) (hk : ∀ i, k i ≠ 0) (f : ι → A) :
    Ideal.span (Set.range (fun i => algebraMap ℚ A (k i)*f i)) = Ideal.span (Set.range f) := by
  apply le_antisymm <;> rw [Ideal.span_le] <;> rintro _ ⟨i, rfl⟩
  · exact Ideal.mul_mem_left _ _ (Ideal.subset_span ⟨i,rfl⟩)
  · have h : algebraMap ℚ A (k i)⁻¹ * algebraMap ℚ A (k i) = 1 := by rw [← map_mul, inv_mul_cancel₀ (hk i), map_one]
    rw [← one_mul (f i), ← h, mul_assoc]
    exact Ideal.mul_mem_left _ _ (Ideal.subset_span ⟨i,rfl⟩)

end QS.Cert
