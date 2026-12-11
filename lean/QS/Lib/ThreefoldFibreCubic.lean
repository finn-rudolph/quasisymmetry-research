module

public import Mathlib.Algebra.Polynomial.SpecificDegree
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.ComputeDegree
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! M148 Prop. 3, C4. Reduction of the homogenized forms also checks the
point at infinity, so no assumption on the denominator of a rational root
is needed. -/

public section
namespace QS.ThreefoldFibreProof
open Polynomial
open scoped Polynomial

@[expose] noncomputable def cubic : ℚ[X] := 96*X^3 - 632*X^2 - 1293*X - 288
@[expose] noncomputable def quadratic : ℚ[X] := 96*X^2 + 104*X - 81

private theorem primitive_pair {p : ℕ} [NeZero p] (h01 : (0 : ZMod p) ≠ 1) (q : ℚ)
    (hn : (q.num : ZMod p) = 0) (hd : (q.den : ZMod p) = 0) : False := by
  obtain ⟨a,b,h⟩ := q.isCoprime_num_den
  have H := congrArg (Int.castRingHom (ZMod p)) h
  apply h01
  simpa [hn,hd] using H

theorem cubic_no_rat_root (q : ℚ) : 96*q^3 - 632*q^2 - 1293*q - 288 ≠ 0 := by
  intro h
  have H : 96*q.num^3 - 632*q.num^2*(q.den : ℤ) - 1293*q.num*(q.den : ℤ)^2 - 288*(q.den : ℤ)^3 = 0 := by
    apply Int.cast_injective (α := ℚ)
    push_cast
    rw [← Rat.num_div_den q] at h
    field_simp at h
    linear_combination h
  have H' := congrArg (Int.castRingHom (ZMod 5)) H
  simp only [map_sub,map_mul,map_pow,map_intCast,map_natCast,map_ofNat,map_zero,Int.cast_id] at H'
  have finiteCheck : ∀ a b : ZMod 5,
      96*a^3 - 632*a^2*b - 1293*a*b^2 - 288*b^3 = 0 → a = 0 ∧ b = 0 := by decide +kernel
  exact (finiteCheck _ _ H').elim (primitive_pair (p := 5) (by decide) q)

theorem quadratic_no_rat_root (q : ℚ) : 96*q^2 + 104*q - 81 ≠ 0 := by
  intro h
  have H : 96*q.num^2 + 104*q.num*(q.den : ℤ) - 81*(q.den : ℤ)^2 = 0 := by
    apply Int.cast_injective (α := ℚ)
    push_cast
    rw [← Rat.num_div_den q] at h
    field_simp at h
    linear_combination h
  have H' := congrArg (Int.castRingHom (ZMod 11)) H
  simp only [map_sub,map_add,map_mul,map_pow,map_intCast,map_natCast,map_ofNat,map_zero,Int.cast_id] at H'
  have finiteCheck : ∀ a b : ZMod 11, 96*a^2 + 104*a*b - 81*b^2 = 0 → a = 0 ∧ b = 0 := by decide +kernel
  exact (finiteCheck _ _ H').elim (primitive_pair (p := 11) (by decide) q)

theorem cubic_natDegree : cubic.natDegree = 3 := by
  unfold cubic
  compute_degree!

theorem cubic_irreducible : Irreducible cubic := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · rw [cubic_natDegree]; decide
  · intro q h
    exact cubic_no_rat_root q (by simpa [cubic,Polynomial.IsRoot] using h)

theorem quadratic_irreducible : Irreducible quadratic := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · have hd : quadratic.natDegree = 2 := by unfold quadratic; compute_degree!
    rw [hd]; decide
  · intro q h
    exact quadratic_no_rat_root q (by simpa [quadratic,Polynomial.IsRoot] using h)

end QS.ThreefoldFibreProof
