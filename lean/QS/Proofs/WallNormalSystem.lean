module

public import QS.Data.MovingWallNormal
public import QS.Lib.SquareZeroPolynomial
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Nine conormal coordinates for the exceptional wall. X=x/3, H=h/3, A=β/3.
The last two columns are A/z and gA/z, with g the free profile coefficient. -/
@[expose] public noncomputable section
namespace QS.TStar.WallNormal
open IntegerPolynomialIdentity SquareZeroPolynomial Matrix

def normals : List ℕ := [4,5,6,7,8,9,10,11]
def weighted {n : ℕ} (k : ℤ) (e : Expr n) := (Expr.lit k).mul e

def baseSlope {n : ℕ} (X H : Expr n) := H.sub (weighted 3 (X.pow 2))

def letter : ℕ → Expr 22
  | 0 => (Expr.lit 4).add (.var 4)
  | 1 => .var 11
  | 2 => weighted 3 (.var 0)
  | 3 => (weighted 4 (.var 0)).add (.var 5)
  | 4 => (weighted 2 (.var 0)).add (.var 6)
  | 5 => weighted 3 (.var 1)
  | 6 => weighted 3 (.var 2)
  | 7 => ((weighted 4 (baseSlope (.var 0) (.var 1))).add (.var 7)).add
      (weighted 16 ((Expr.var 2).mul (.var 11)))
  | 8 => ((weighted 2 (baseSlope (.var 0) (.var 1))).add (.var 8)).add
      (weighted 8 ((Expr.var 2).mul (.var 11)))
  | 9 => ((weighted (-24) ((Expr.var 0).mul (baseSlope (.var 0) (.var 1)))).add (.var 9)).sub
      (weighted 128 (((Expr.var 0).mul (.var 2)).mul (.var 11)))
  | 10 => ((weighted (-12) ((Expr.var 0).mul (baseSlope (.var 0) (.var 1)))).add (.var 10)).sub
      (weighted 64 (((Expr.var 0).mul (.var 2)).mul (.var 11)))
  | 11 => .var 14 | 12 => .var 15 | 13 => .var 16 | 14 => .var 17
  | 15 => .var 18 | 16 => .var 19 | 17 => .var 20 | 18 => .var 21
  | 19 | 20 => weighted 9 (.var 1)
  | 24 => weighted (-3) ((Expr.var 1).mul (.var 3))
  | 26 => .var 3
  | 27 => weighted (-9) ((Expr.var 1).mul (.var 3))
  | _ => .lit 0

def column : Fin 9 → Expr 12 := ![.var 4,.var 5,.var 6,.var 7,.var 8,.var 9,.var 10,
  (Expr.var 2).mul (.var 11),((Expr.var 3).mul (.var 2)).mul (.var 11)]

def dot {n : ℕ} (p q : Fin 9 → Expr n) :=
  (List.ofFn fun j => (p j).mul (q j)).foldr Expr.add (.lit 0)

def rowForm (i : Fin 9) : Expr 12 :=
  dot (fun j => (row i j).subst ![.var 0,.var 1]) column

def liftVar (i : Fin 12) : Expr 22 := .var (i.castLE (by decide))

def speeds : Fin 12 → Expr 22 := ![
  (baseSlope (.var 0) (.var 1)).add (weighted 4 ((Expr.var 2).mul (.var 11))),
  .lit 0,.lit 0,.lit 0,weighted 4 ((weighted 2 (.var 6)).sub (.var 5)),
  .var 7,.var 8,.var 9,.var 10,.var 12,.var 13,weighted (-2) ((Expr.var 0).mul (.var 11))]

def baseRows : Fin 5 → Fin 9 := ![0,2,4,6,7]
def source : Fin 4 → Fin 9 := ![0,2,4,7]
def successor : Fin 4 → Fin 9 := ![1,3,5,8]

private theorem derivativeCheck (i : Fin 4) :
    check normals ((tangent liftVar speeds (rowForm (source i))).sub
      ((rowForm (successor i)).subst liftVar)) = true := by
  fin_cases i <;> decide +kernel

private theorem leftCheck : ∀ i j : Fin 9, check []
    ((dot (left i) (fun k => row k j)).sub (if i=j then scalar else .lit 0)) = true := by
  decide +kernel

variable {R : Type*} [CommRing R]

theorem dot_eval {n : ℕ} (v : Fin n → R) (p q : Fin 9 → Expr n) :
    (dot p q).eval v = ∑ j, (p j).eval v*(q j).eval v := by
  have sum (es : List (Expr n)) : (es.foldr Expr.add (.lit 0)).eval v = (es.map (Expr.eval v)).sum := by
    induction es <;> simp_all [Expr.eval]
  rw [dot,sum,List.map_ofFn,List.sum_ofFn]
  rfl

private def matrixAt (m : Fin 9 → Fin 9 → Expr 2) (a : ℕ → R) : Matrix (Fin 9) (Fin 9) R :=
  fun i j => (m i j).eval (fun k => a k.val)

private theorem checked_left (a : ℕ → R) :
    matrixAt left a * matrixAt row a =
    (scalar.eval (fun k => a k.val)) • (1 : Matrix (Fin 9) (Fin 9) R) := by
  ext i j
  have e := eq_of_check a [] (by simp) _ _ (leftCheck i j)
  rw [dot_eval] at e
  by_cases hij : i=j <;> simp [Matrix.mul_apply,matrixAt,Matrix.one_apply,hij,Expr.eval] at e ⊢ <;> exact e

/-- Vanishing of the five rows and the differential law imply all nine equations. -/
theorem columns_zero (D : Derivation ℤ R R) (a : ℕ → R)
    (hsq : ∀ i ∈ normals, ∀ j ∈ normals, a i*a j = 0)
    (hm : ∀ i, D (a (i : Fin 12).val) = (speeds i).eval (fun j => a j.val))
    (hr : ∀ i, (rowForm (baseRows i)).eval (fun j => a j.val) = 0)
    (unit : IsUnit (scalar.eval (fun j => a j.val))) :
    ∀ i, (column i).eval (fun j => a j.val) = 0 := by
  have diff (i : Fin 4) (h : (rowForm (source i)).eval (fun j => a j.val) = 0) :
      (rowForm (successor i)).eval (fun j => a j.val) = 0 := by
    have e := eq_of_check a normals hsq _ _ (derivativeCheck i)
    rw [tangent_spec liftVar speeds D (fun j => a j.val) (fun k => hm k),Expr.eval_subst] at e
    change D ((rowForm (source i)).eval (fun j => a j.val)) =
      (rowForm (successor i)).eval (fun j => a j.val) at e
    rwa [h,map_zero,eq_comm] at e
  have allRows (i : Fin 9) : (rowForm i).eval (fun j => a j.val) = 0 := by
    fin_cases i
    exacts [hr 0,diff 0 (hr 0),hr 1,diff 1 (hr 1),hr 2,diff 2 (hr 2),hr 3,hr 4,diff 3 (hr 4)]
  let v : Fin 9 → R := fun i => (column i).eval (fun j => a j.val)
  let M : Matrix (Fin 9) (Fin 9) R := fun i j => (row i j).eval (fun k => a k.val)
  let L : Matrix (Fin 9) (Fin 9) R := fun i j => (left i j).eval (fun k => a k.val)
  have mv : M *ᵥ v = 0 := by
    funext i
    have e := allRows i
    simp only [rowForm,dot_eval,Expr.eval_subst] at e
    change (∑ k, (row i k).eval (fun j => a j.val) * (column k).eval (fun j => a j.val)) = 0
    convert e using 1
    apply Finset.sum_congr rfl
    intro j _
    congr 2
    funext k; fin_cases k <;> rfl
  have e : (L*M)*ᵥ v = 0 := by rw [←mulVec_mulVec,mv,mulVec_zero]
  rw [show L*M = _ from checked_left a,smul_mulVec,one_mulVec] at e
  intro i
  exact (unit.mul_right_inj).mp (by simpa using congrFun e i)

end QS.TStar.WallNormal
