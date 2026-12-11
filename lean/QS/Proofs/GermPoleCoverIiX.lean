module

public import QS.Proofs.GermPoleResults
public import QS.Data.GermPoleCoverIiX
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Generated from cert_iiX.json. Face identities, guarded substitutions and
cofactors are checked over the entire rational cell. -/
public section
namespace QS.GermPole.CoverIiX
open Data
variable {K : Type*} [Field K] [CharZero K]

set_option maxRecDepth 16384
-- Normalization of the larger polarized faces and their cofactors.
set_option maxHeartbeats 8000000

/-- vanishing mean. -/
private theorem leaf0 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : -1 < p.m → p.X ≠ 0) (hII : p.L^2+1 = 0)
    (c0 : p.q = 0)
    (c1 : ((-1 : ℚ) + p.b) = 0)
    (c2 : 0 ≤ ((1 : ℚ) + p.m))
    (c3 : 0 < ((-1 : ℚ) * p.m))
    (c4 : ((1 : ℚ) + p.m) = 0) : MeanResult p := by
  have hc : InCell p.m p.b p.q iiX0Basis := by
    intro v hv
    simp only [iiX0Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : iiX0M.value p.env = (p.m : K) := by
    change ((-1 : ℚ) : K) = (p.m : K)
    exact_mod_cast (show (-1 : ℚ) = p.m by linarith)
  have hbSub : iiX0B.value p.env = (p.b : K) := by
    change ((1 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (1 : ℚ) = p.b by linarith)
  have hqSub : iiX0Q.value p.env = (p.q : K) := by
    change ((0 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (0 : ℚ) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub iiX0S (by decide +kernel)
  change ((((-1 : ℚ) : K) * (p.param 1)) + ((((-1/2 : ℚ) : K) * p.L) * p.X)) = 0 at fS
  push_cast at fS
  have hn1 : (-1/2 : K) ≠ 0 := by
    have h : (-1/2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have eq2 : (((2 : K) * (p.param 1)) + (p.L * p.X)) = 0 := by
    apply (mul_eq_zero.mp (_ : (-1/2 : K) * (((2 : K) * (p.param 1)) + (p.L * p.X)) = 0)).resolve_left hn1
    linear_combination fS
  have hn3 : (2 : K) ≠ 0 := by
    have h : (2 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have sol4 : (p.param 1) = (((-1 : K) * p.L) * p.X) / (2 : K) := by
    apply (eq_div_iff hn3).2
    linear_combination eq2
  have hs5 : (0 : K) = (2 : K)^1 * (((2 : K) * (p.param 1)) + (p.L * p.X)) := by
    rw [sol4] <;> field_simp [hn3] <;> ring
  have hi6 : (0 : K) = 0 ↔ (((2 : K) * (p.param 1)) + (p.L * p.X)) = 0 :=
    hs5 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn3))
  have hs7 : (((-1 : K) * p.L) * p.X) = (2 : K)^1 * (p.param 1) := by
    rw [sol4] <;> field_simp [hn3] <;> ring
  have hi8 : (((-1 : K) * p.L) * p.X) = 0 ↔ (p.param 1) = 0 :=
    hs7 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn3))
  have hs9 : (((2 : K) * p.X) + (((2 : K) * p.X) * (p.L ^ 2))) = (2 : K)^1 * (p.X + (((-2 : K) * p.L) * (p.param 1))) := by
    rw [sol4] <;> field_simp [hn3] <;> ring
  have hi10 : (((2 : K) * p.X) + (((2 : K) * p.X) * (p.L ^ 2))) = 0 ↔ (p.X + (((-2 : K) * p.L) * (p.param 1))) = 0 :=
    hs9 ▸ mul_eq_zero.trans (or_iff_right (pow_ne_zero 1 hn3))
  have ht11 : (((2 : K) * p.X) + (((2 : K) * p.X) * (p.L ^ 2))) ^ 1 = 0 := by
    linear_combination (((2 : K) * p.X)) * hII
  have target12 : (p.X + (((-2 : K) * p.L) * (p.param 1))) = 0 := by
    linear_combination (hi10.1 (pow_eq_zero ht11))
  refine  ⟨by linarith, (by linear_combination target12)⟩

/-- shallow mean. -/
private theorem leaf1 (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : -1 < p.m → p.X ≠ 0) (hII : p.L^2+1 = 0)
    (c0 : p.q = 0)
    (c1 : ((-1 : ℚ) + p.b) = 0)
    (c2 : 0 ≤ ((1 : ℚ) + p.m))
    (c3 : 0 < ((-1 : ℚ) * p.m))
    (c4 : 0 < ((1 : ℚ) + p.m)) : MeanResult p := by
  have hc : InCell p.m p.b p.q iiX1Basis := by
    intro v hv
    simp only [iiX1Basis, List.mem_cons, List.not_mem_nil, or_false] at hv
    rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num [Inequality.Holds, Form.value] <;> (try constructor) <;> linarith
  have hmSub : iiX1M.value p.env = (p.m : K) := by
    change (p.m : K) = (p.m : K)
    exact_mod_cast (show p.m = p.m by linarith)
  have hbSub : iiX1B.value p.env = (p.b : K) := by
    change ((1 : ℚ) : K) = (p.b : K)
    exact_mod_cast (show (1 : ℚ) = p.b by linarith)
  have hqSub : iiX1Q.value p.env = (p.q : K) := by
    change ((0 : ℚ) : K) = (p.q : K)
    exact_mod_cast (show (0 : ℚ) = p.q by linarith)
  have fS := FaceRecord.sound sys hc hmSub hbSub hqSub iiX1S (by decide +kernel)
  change (((((1/2 : ℚ) : K) * p.L) * p.X) * (p.m : K)) = 0 at fS
  push_cast at fS
  have hX0 : p.X ≠ 0 := hX (by linarith)
  have hg1 : p.L ≠ 0 := by
    intro hz
    apply hL
    calc p.L = p.L * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg2 : p.X ≠ 0 := by
    intro hz
    apply hX0
    calc p.X = p.X * (1 : K) := by ring
         _ = 0 := by rw [hz, zero_mul]
  have hg3 : (p.m : K) ≠ 0 := by
    have hp : 0 < ((-1 : ℚ) * p.m) := by
      linarith
    exact_mod_cast (show p.m ≠ 0 by linarith)
  have hn4 : ((((1/2 : K) * p.L) * p.X) * (p.m : K)) ≠ 0 := by
    have h : ((((1/2 : K) * p.L^1) * p.X^1) * (p.m : K)^1) ≠ 0 := (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 1 hg1)) (pow_ne_zero 1 hg2)) (pow_ne_zero 1 hg3))
    convert h using 1 <;> ring
  have eq5 : (1 : K) = 0 := by
    apply (mul_eq_zero.mp (_ : ((((1/2 : K) * p.L) * p.X) * (p.m : K)) * (1 : K) = 0)).resolve_left hn4
    linear_combination fS
  have hn6 : (1 : K) ≠ 0 := by
    have h : (1 : K) ≠ 0 := (by norm_num)
    convert h using 1 <;> ring
  have ht7 : (1 : K) ^ 1 = 0 := by
    linear_combination ((1 : K)) * eq5
  exact False.elim (hn6 (pow_eq_zero ht7))

theorem classify (p : Point K) (sys : FaceSystem .Z p) (hδ : p.param 0 ≠ 0) (hh : p.param 1 ≠ 0) (hL : p.L ≠ 0) (hX : -1 < p.m → p.X ≠ 0) (hII : p.L^2+1 = 0)
    (c0 : p.q = 0) (c1 : ((-1 : ℚ) + p.b) = 0) (c2 : 0 ≤ ((1 : ℚ) + p.m)) (c3 : 0 < ((-1 : ℚ) * p.m)) : MeanResult p := by
  rcases lt_trichotomy ((1 : ℚ) + p.m) 0 with try1 | try1 | try1
  · exfalso; linarith
  · apply leaf0 p sys hδ hh hL hX hII <;> linarith
  · apply leaf1 p sys hδ hh hL hX hII <;> linarith

end QS.GermPole.CoverIiX
