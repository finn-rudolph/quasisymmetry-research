module

public import QS.Defs.TStarGradings
import QS.Lib.CertChart
import Mathlib.Tactic

/-! Verify the spatial dilation degrees on the frozen field and all four rows,
including the fourteen arbitrary profile constants. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open TStar Grading

def coordWeight : Coord → ℤ
  | .t => -2
  | .eta => 2
  | _ => 1

def rowWeight : Fin 4 → ℤ := ![2,5,7,2]

def blockWeight (d : ℤ) (b : List (ℤ × ℕ)) :=
  b.all fun t => ((factors t.2).map dilationWeight).sum == d

def weightCheck (T : TermTable) (d : ℤ) := T.chunks.all (blockWeight d)

-- Check each frozen chunk separately, so the kernel need not retain the entire reduction.
set_option maxHeartbeats 4000000 in
theorem field_weights (i : Coord) : weightCheck (fieldTable i) (coordWeight i + 1) = true := by
  cases i <;> simp only [fieldTable, coordWeight, weightCheck, Data.D_t, Data.D_c, Data.D_d,
    Data.D_a, Data.D_u, Data.D_v, Data.D_e, List.all_cons, Bool.and_eq_true, List.all_nil, and_true]
    <;> (repeat' apply And.intro) <;> decide +kernel

-- Each row contains multiple packed term tables whose monomial weights are checked by reduction.
set_option maxHeartbeats 4000000 in
theorem row_weights (i : Fin 4) : weightCheck (rowTable i) (rowWeight i) = true := by
  fin_cases i <;> simp [rowTable,rowWeight,weightCheck,Data.R0_Xi,Data.R1_W12,Data.R2_W21,Data.R3_H04,
    List.all_cons] <;> (repeat' apply And.intro) <;> decide +kernel

theorem table_dilate {A : Type*} [Field A] [Algebra ℚ A] (x : Fin 24 → A) (a : A) (ha : a ≠ 0)
    (T : TermTable) (d : ℤ) (h : weightCheck T d = true) :
    T.eval (fun j => a^dilationWeight j * x j) = a^d*T.eval x := by
  have prod (l : List (Fin 24)) : (l.map (fun j => a ^ dilationWeight j * x j)).prod =
      a ^ (l.map dilationWeight).sum * (l.map x).prod := by
    induction l with
    | nil => simp
    | cons j js ih => simp only [List.map_cons,List.prod_cons,List.sum_cons,ih,zpow_add₀ ha]; ring
  have weights := List.all_eq_true.mp h
  have block (b) (hb : b ∈ T.chunks) :
      (b.map (fun t => (t.1 : A) * (((factors t.2).map (fun j => a^dilationWeight j * x j)).prod))).sum =
      a^d*(b.map (fun t => (t.1 : A) * (((factors t.2).map x).prod))).sum := by
    rw [← List.sum_map_mul_left]
    apply congrArg List.sum
    apply List.map_congr_left
    intro t ht
    rw [prod,beq_iff_eq.mp ((List.all_eq_true.mp (weights b hb)) t ht)]
    ring
  unfold TermTable.eval TermTable.numerator
  rw [← mul_assoc,mul_comm (a ^ d),mul_assoc]
  congr 1
  rw [← List.sum_map_mul_left]
  exact congrArg List.sum (List.map_congr_left (fun b hb => block b hb))

end QS.CurveNoPoleIProof
