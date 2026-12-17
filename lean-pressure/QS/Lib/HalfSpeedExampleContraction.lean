module

public import QS.Lib.RowLiftSound
public import Mathlib.Topology.MetricSpace.Contracting
public import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A coefficient test for a polynomial contraction on the real unit cube.
Each digit of a code is at most 255. A three-variable monomial has
Lipschitz constant at most 768 there, even at the boundary. -/

@[expose] public section

namespace QS.HalfSpeedExample

open Cert Metric
open scoped NNReal

noncomputable section

abbrev Vec := Fin 3 → ℝ

def point (x : Vec) (i : ℕ) := x (Fin.ofNat 3 i)

theorem bound {x : Vec} (hx : x ∈ closedBall (0 : Vec) 1) (i : ℕ) : |point x i| ≤ 1 := by
  simpa [Real.dist_eq, point] using
    (dist_le_pi_dist x 0 (Fin.ofNat 3 i)).trans (mem_closedBall.mp hx)

private theorem monomial {x y : Vec} (hx : x ∈ closedBall (0 : Vec) 1)
    (hy : y ∈ closedBall (0 : Vec) 1) {m : ℕ} (hm : m < 256^3) :
    |mono (point x) m| ≤ 1 ∧ |mono (point x) m - mono (point y) m| ≤ 768 * dist x y := by
  let f (z : Vec) (i : ℕ) := point z i ^ digit m i
  have ha (z : Vec) (hz : z ∈ closedBall (0 : Vec) 1) (i : ℕ) : |f z i| ≤ 1 := by
    dsimp only [f]
    rw [abs_pow]
    exact pow_le_one₀ (abs_nonneg _) (bound hz i)
  have he (i : ℕ) : |f x i - f y i| ≤ 256 * dist x y := by
    have h1 := max_le (bound hx i) (bound hy i)
    have h2 : |point x i - point y i| ≤ dist x y := by
      rw [← Real.dist_eq]
      exact dist_le_pi_dist x y (Fin.ofNat 3 i)
    have h3 : (digit m i : ℝ) ≤ 256 := by exact_mod_cast (digit_lt m i).le
    apply (abs_pow_sub_pow_le (point x i) (point y i) (digit m i)).trans
    rw [mul_comm (256 : ℝ)]
    exact (mul_le_of_le_one_right (by positivity)
      (pow_le_one₀ (le_max_of_le_left (abs_nonneg _)) h1)).trans
        (mul_le_mul h2 h3 (by positivity) dist_nonneg)
  let g (z : Vec) (n : ℕ) := ∏ i ∈ Finset.range n, f z i
  have hp (n : ℕ) : |g x n| ≤ 1 ∧ |g x n - g y n| ≤ n * 256 * dist x y := by
    induction n with
    | zero => simp [g]
    | succ n ih =>
      have step (z : Vec) : g z (n+1) = g z n * f z n := Finset.prod_range_succ _ _
      rw [step, step]
      constructor
      · rw [abs_mul]
        exact (mul_le_of_le_one_right (abs_nonneg _) (ha x hx n)).trans ih.1
      · rw [show g x n * f x n - g y n * f y n =
            g x n * (f x n - f y n) + (g x n - g y n) * f y n by ring]
        apply (abs_add_le _ _).trans
        rw [abs_mul, abs_mul]
        refine (add_le_add (mul_le_of_le_one_left (abs_nonneg _) ih.1)
          (mul_le_of_le_one_right (abs_nonneg _) (ha y hy n))).trans ?_
        apply (add_le_add (he n) ih.2).trans
        push_cast
        exact le_of_eq (by ring)
  rw [RowLift.mono_eq_prod_lt _ hm, RowLift.mono_eq_prod_lt _ hm]
  simpa only [Nat.cast_ofNat, show (3 : ℝ) * 256 = 768 by norm_num] using hp 3

def mass (p : CPoly) : ℕ := (p.map fun t => t.1.natAbs).sum

def small (D : ℤ) (p : CPoly) :=
  p.all (fun t => Nat.blt t.2 (256^3)) && decide (1536 * (mass p : ℤ) ≤ D)

private theorem polynomial {x y : Vec} (hx : x ∈ closedBall (0 : Vec) 1)
    (hy : y ∈ closedBall (0 : Vec) 1) {p : CPoly}
    (h : p.all (fun t => Nat.blt t.2 (256^3)) = true) :
    |eval (point x) p| ≤ (mass p : ℝ) ∧
    |eval (point x) p - eval (point y) p| ≤ (mass p : ℝ) * (768 * dist x y) := by
  induction p with
  | nil => simp [mass]
  | cons t p ih =>
    rw [List.all_cons, Bool.and_eq_true] at h
    obtain ⟨hb, hl⟩ := monomial hx hy (Nat.blt_eq.mp h.1)
    have hm : (mass (t::p) : ℝ) = |(t.1 : ℝ)| + mass p := by simp [mass]
    rw [hm, eval_cons, eval_cons]
    constructor
    · apply (abs_add_le _ _).trans
      rw [abs_mul]
      exact add_le_add (mul_le_of_le_one_right (abs_nonneg _) hb) (ih h.2).1
    · rw [add_sub_add_comm, ← mul_sub, add_mul]
      apply (abs_add_le _ _).trans
      rw [abs_mul]
      exact add_le_add (mul_le_mul_of_nonneg_left hl (abs_nonneg _)) (ih h.2).2

/-- A fixed point of the three scaled polynomials, with one common denominator. -/
theorem fixed {D : ℤ} {p : Fin 3 → CPoly} (hd : 0 < D) (hs : ∀ i, small D (p i) = true) :
    ∃ x ∈ closedBall (0 : Vec) 1, ∀ i, eval (point x) (p i) = D * x i := by
  let F (x : Vec) (i : Fin 3) := eval (point x) (p i) / (D : ℝ)
  have hd' : (0 : ℝ) < D := by exact_mod_cast hd
  simp only [small, Bool.and_eq_true, decide_eq_true_eq] at hs
  have hD (i) : 1536 * (mass (p i) : ℝ) ≤ D := by exact_mod_cast (hs i).2
  have maps : Set.MapsTo F (closedBall 0 1) (closedBall 0 1) := by
    intro x hx
    apply mem_closedBall.mpr
    apply (dist_pi_le_iff (by norm_num : (0 : ℝ) ≤ 1)).mpr
    intro i
    rw [Real.dist_eq, Pi.zero_apply, sub_zero]
    dsimp only [F]
    rw [abs_div, abs_of_pos hd', div_le_iff₀ hd']
    linarith [(polynomial hx hx (hs i).1).1, hD i]
  have hc : ContractingWith (1/2 : ℝ≥0) (maps.restrict F _ _) := by
    refine ⟨by norm_num, LipschitzWith.of_dist_le_mul fun x y => ?_⟩
    change dist (F x) (F y) ≤ _ * dist (x : Vec) y
    apply (dist_pi_le_iff (by positivity)).mpr
    intro i
    rw [Real.dist_eq]
    dsimp only [F]
    rw [← sub_div, abs_div, abs_of_pos hd', div_le_iff₀ hd']
    apply (polynomial x.property y.property (hs i).1).2.trans
    norm_num
    linarith [mul_le_mul_of_nonneg_right (hD i) (dist_nonneg (x := (x : Vec)) (y := (y : Vec)))]
  obtain ⟨x, hx, he, _⟩ := ContractingWith.exists_fixedPoint'
    isClosed_closedBall.isComplete maps hc (mem_closedBall_self zero_le_one) (edist_ne_top _ _)
  refine ⟨x, hx, fun i => ?_⟩
  have hi : eval (point x) (p i) / D = x i := congrFun he i
  rw [mul_comm]
  exact (div_eq_iff hd'.ne').mp hi

end
end QS.HalfSpeedExample
