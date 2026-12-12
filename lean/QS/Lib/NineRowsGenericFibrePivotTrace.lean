module

public import QS.Lib.RationalTableArithmetic
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Polynomial division by the two linear coordinates and the monic
quadratic. A row stores its quotient coefficients evaluated at the
actual point, as well as its two remainder coefficients. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading
noncomputable section

structure PivotTrace (R : Type) where
  value : R
  re : R
  im : R
  dv : R
  de : R
  ds : R

namespace PivotTrace
variable {R : Type} [CommRing R]

def remainder (x : R) (a : PivotTrace R) := a.re+a.im*x

def valid (x s t dv de : R) (a : PivotTrace R) :=
  a.value=a.remainder x + a.dv*dv + a.de*de + a.ds*(x*x-s-t*x)

def constant (v : R) : PivotTrace R := ⟨v,v,0,0,0,0⟩
def coord (x : R) : PivotTrace R := ⟨x,0,1,0,0,0⟩
def vCoord (v a b : R) : PivotTrace R := ⟨v,a,b,1,0,0⟩
def eCoord (e a b : R) : PivotTrace R := ⟨e,a,b,0,1,0⟩

def add (a b : PivotTrace R) : PivotTrace R :=
  ⟨a.value+b.value,a.re+b.re,a.im+b.im,a.dv+b.dv,a.de+b.de,a.ds+b.ds⟩

def mul (x s t : R) (a b : PivotTrace R) : PivotTrace R :=
  ⟨a.value*b.value,a.re*b.re+s*a.im*b.im,a.im*b.re+a.re*b.im+t*a.im*b.im,
    a.dv*b.value+a.remainder x*b.dv,a.de*b.value+a.remainder x*b.de,
    a.ds*b.value+a.remainder x*b.ds+a.im*b.im⟩

theorem valid_const (x s t dv de a : R) : valid x s t dv de (constant a) := by simp [valid,constant,remainder]
theorem valid_coord (x s t dv de : R) : valid x s t dv de (coord x) := by simp [valid,coord,remainder]
theorem valid_v (x s t de v a b : R) : valid x s t (v-(a+b*x)) de (vCoord v a b) := by simp [valid,vCoord,remainder]
theorem valid_e (x s t dv e a b : R) : valid x s t dv (e-(a+b*x)) (eCoord e a b) := by simp [valid,eCoord,remainder]

theorem valid_add (x s t dv de : R) {a b : PivotTrace R}
    (ha : valid x s t dv de a) (hb : valid x s t dv de b) : valid x s t dv de (add a b) := by
  unfold valid at *; simp only [add,remainder] at *
  linear_combination ha+hb

theorem valid_mul (x s t dv de : R) {a b : PivotTrace R}
    (ha : valid x s t dv de a) (hb : valid x s t dv de b) : valid x s t dv de (mul x s t a b) := by
  unfold valid at *; simp only [mul,remainder] at *
  linear_combination b.value*ha + (a.re+a.im*x)*hb

def ops [Algebra ℚ R] (x s t : R) : TableOps (PivotTrace R) :=
  ⟨fun z => constant (algebraMap ℚ R z),add,mul x s t⟩

def reads [Algebra ℚ R] (x s t dv de : R) : (ops x s t).Represents R where
  rel a y := a.value=y ∧ valid x s t dv de a
  rat q := ⟨rfl,valid_const ..⟩
  add h k := ⟨congrArg₂ (·+·) h.1 k.1,valid_add _ _ _ _ _ h.2 k.2⟩
  mul h k := ⟨congrArg₂ (·*·) h.1 k.1,valid_mul _ _ _ _ _ h.2 k.2⟩

def jacobian (p : Fin 3 → PivotTrace R) : Matrix (Fin 3) (Fin 3) R := fun i => ![(p i).dv,(p i).de,(p i).ds]

theorem pivot_errors (I : Ideal R) (x s t dv de : R) (p : Fin 3 → PivotTrace R)
    (hv : ∀ i, valid x s t dv de (p i)) (hzero : ∀ i, (p i).value=0)
    (hh : ∀ i, (p i).remainder x ∈ I) (hd : IsUnit (jacobian p).det) :
    dv ∈ I ∧ de ∈ I ∧ x*x-s-t*x ∈ I := by
  let D : Fin 3 → R := ![dv,de,x*x-s-t*x]
  let M := jacobian p
  have h (i : Fin 3) : M.mulVec D i ∈ I := by
    have he : M.mulVec D i = -(p i).remainder x := by
      change (∑ j : Fin 3, jacobian p i j * D j) = _
      rw [Fin.sum_univ_three]
      have hh' := hv i
      rw [valid,hzero i] at hh'
      simp only [jacobian,D,Matrix.cons_val,Matrix.head_cons,Matrix.tail_cons]
      linear_combination -hh'
    rw [he]; exact I.neg_mem (hh i)
  have hD (j : Fin 3) : D j ∈ I := by
    have he : M⁻¹.mulVec (M.mulVec D)=D := by rw [Matrix.mulVec_mulVec,Matrix.nonsing_inv_mul _ hd,Matrix.one_mulVec]
    rw [← he]
    change (∑ i : Fin 3, M⁻¹ j i * M.mulVec D i) ∈ I
    exact I.sum_mem (fun i _ => I.mul_mem_left _ (h i))
  exact ⟨hD 0,hD 1,hD 2⟩

theorem row_remainder (I : Ideal R) {x s t dv de : R} (p : PivotTrace R)
    (hv : valid x s t dv de p) (hzero : p.value=0) (h : dv ∈ I ∧ de ∈ I ∧ x*x-s-t*x ∈ I) :
    p.remainder x ∈ I := by
  have he : p.remainder x = -(p.dv*dv+p.de*de+p.ds*(x*x-s-t*x)) := by
    rw [valid,hzero] at hv
    linear_combination -hv
  rw [he]
  exact I.neg_mem (I.add_mem (I.add_mem (I.mul_mem_left _ h.1) (I.mul_mem_left _ h.2.1)) (I.mul_mem_left _ h.2.2))

end PivotTrace
end
end QS.NineRowsGenericFibreProof
