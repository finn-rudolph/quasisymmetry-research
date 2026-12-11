module

public import QS.Proofs.PositionPoleDynamics
public import QS.Proofs.PositionPoleResidue
import Mathlib.Tactic

/-! Reduction of a bounded position chart to its four-coordinate residue system. -/

public section
namespace QS.TStar.PositionPole
open PositionPoleData

@[expose] def varsBounded (f : Form) (n : ℕ) := f.all fun t => t.2.all fun j => decide (j<n)

theorem seed_bounded (i : Fin 6) : varsBounded (seed i) 6 := by fin_cases i <;> decide +kernel

theorem form_congr {A : Type*} [CommRing A] [Algebra ℚ A] (f : Form) (x y : ℕ → A) (n : ℕ)
    (hv : varsBounded f n) (h : ∀ j, j<n → x j=y j) : formValue x f = formValue y f := by
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨a,w⟩ hw
  apply congrArg (algebraMap ℚ A a * ·)
  apply congrArg List.prod
  apply List.map_congr_left
  intro i hi
  exact h i (of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp hv _ hw) _ hi))

private theorem residue_field {F : Type*} [Field F] [CharZero F] (r l m e : F) :
    let x := residueValues r l m e
    let V := components x (fieldSeeds x)
    V 0 = (1-r^2)*(m/2+2*r) ∧ V 1 = -l*(2+l+residueSpeed r l m) ∧
    V 2 = 2*e-(l+residueSpeed r l m)*m ∧ V 3 = -3*l*(m+r*l)/2-(l+2*residueSpeed r l m)*e := by
  dsimp only
  refine ⟨?_,?_,?_,?_⟩ <;>
    norm_num [components,fieldSeeds,formValue,residueValues,seed,seeds,speed,residueSpeed,half] <;>
    first | exact Or.inl trivial | ring
  all_goals simp

theorem residue_of_dynamics {F : Type*} [Field F] [CharZero F] (D : Derivation ℚ F F)
    (x : ℕ → F) (h : Dynamics D x) (hu : 1-(x 0)^2 ≠ 0) (ha : x 4=0) (hb : x 5=0) :
    ResidueSystem D (x 0) (x 1) (x 2) (x 3) := by
  let y := residueValues (x 0) (x 1) (x 2) (x 3)
  have he (i : Fin 6) : x i=y i := by fin_cases i <;> first | rfl | exact ha | exact hb
  have forms (i : Fin 6) : formValue x (seed i) = formValue y (seed i) :=
    form_congr _ _ _ _ (seed_bounded i) (fun j hj => he ⟨j,hj⟩)
  have vec : fieldSeeds x = fieldSeeds y := funext (fun i => forms ⟨i.val,by omega⟩)
  have de (j : Fin 6) : D (x j) = components y (fieldSeeds y) j := by
    rw [h.deriv,vec]
    exact components_congr _ _ _ he j
  obtain ⟨er,el,em,ee⟩ := residue_field (x 0) (x 1) (x 2) (x 3)
  exact ⟨hu,(de 0).trans er,(de 1).trans el,(de 2).trans em,(de 3).trans ee,
    fun j => (forms _).symm.trans (h.rows j)⟩

end QS.TStar.PositionPole
