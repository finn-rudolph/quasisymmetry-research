module

public import QS.Proofs.PositionPoleFaces
public import QS.Lib.ValuationCutoffQuotient
import QS.Lib.CertChart
import Mathlib.Tactic

/-! Evaluation of the bounded position chart in rational quotients of its valuation ring. -/

public section
namespace QS.TStar.PositionPole
open ChartWords ChartCalc PositionPoleData

@[expose] def formValue {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (f : Form) : A :=
  (f.map fun (a,w) => algebraMap ℚ A a * (w.map x).prod).sum

theorem formExpr_apply {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
    (y : ℕ → Expr) (p : Form) :
    (formExpr y p).ringValue x = formValue (fun i => (y i).ringValue x) p := by
  simp only [formExpr, Expr.sum_ringValue,List.map_map,Function.comp_def,Expr.ringValue,ringValue_mon,
    formValue]

variable {F : Type} [Field F] [Algebra ℂ F] [CharZero F]
  {k : Constants ℂ} {φ : ChartRing →ₐ[ℂ] F} {δ : Derivation ℂ F F}
  {ν : AddValuation F (WithTop ℤ)} (P : BoundedChart k φ δ ν)

@[expose] def parameters : ℕ → valRing ν
  | 0 => P.letters 1-P.letters 2
  | 1 => P.letters 4+P.letters 5
  | 2 => P.letters 4-P.letters 5
  | 3 => P.letters 6
  | 4 => P.letters 3
  | 5 => P.letters 10
  | 6 => P.letters 0
  | 7 => P.scale
  | i+8 => P.letters (Fin.ofNat 24 i)

theorem position_sum : P.letters 1 + P.letters 2 = 1 := by
  apply Subtype.ext
  change (P.letters 1:F)+(P.letters 2:F)=1
  rw [P.value,P.value]
  change (P.scale:F)^(1:ℤ)*φ (coord .c)+(P.scale:F)^(1:ℤ)*φ (coord .d) = 1
  rw [zpow_one,←mul_add,←map_add, P.scale_eq,inv_mul_cancel₀ (by intro h; exact P.nonzero (by rw [P.scale_eq,h,inv_zero]))]

theorem units (j : Fin 3) : IsUnit (P.letters (Fin.ofNat 24 j.val)) := by
  let p := (P.scale:F)
  have hj (i : Fin 3) : φ (coord (position i))*φ (proj (xi i))=1 := by
    rw [← map_mul,Cert.coord_mul_inv,map_one]
  refine isUnit_iff_exists_inv.mpr ⟨P.letters (Fin.ofNat 24 (7+j.val)), ?_⟩
  apply Subtype.ext
  change (P.letters _:F)*(P.letters _:F)=1
  rw [P.value,P.value]
  fin_cases j
  · change p^(0:ℤ)*φ (coord .t)*(p^(0:ℤ)*φ (proj (xi 0)))=1
    simpa [position] using hj 0
  · change p^(1:ℤ)*φ (coord .c)*(p^(-1:ℤ)*φ (proj (xi 1)))=1
    rw [zpow_one,zpow_neg_one]
    calc _ = (p*p⁻¹)*(φ (coord .c)*φ (proj (xi 1))) := by ring
         _ = 1 := by rw [mul_inv_cancel₀ P.nonzero,one_mul]; simpa [position] using hj 1
  · change p^(1:ℤ)*φ (coord .d)*(p^(-1:ℤ)*φ (proj (xi 2)))=1
    rw [zpow_one,zpow_neg_one]
    calc _ = (p*p⁻¹)*(φ (coord .d)*φ (proj (xi 2))) := by ring
         _ = 1 := by rw [mul_inv_cancel₀ P.nonzero,one_mul]; simpa [position] using hj 2

variable {A : Type*} [CommRing A] [Algebra ℚ A] (q : valRing ν →+* A)

theorem input_parameters (i : Fin 24) :
    (inputExpr i).ringValue (q ∘ parameters P) = q (P.letters i) := by
  have half : 2*algebraMap ℚ A (1/2)=1 := by
    rw [←map_ofNat (algebraMap ℚ A) 2,←map_mul]; norm_num
  have ch : q (P.letters 1) + q (P.letters 2) = 1 := by rw [←map_add,position_sum,map_one]
  fin_cases i <;> try rfl
  all_goals simp only [inputExpr,Expr.ringValue,Function.comp_apply,parameters,map_sub,map_add,map_one]
  · change _ = q (P.letters 1)
    linear_combination -(algebraMap ℚ A (1/2))*ch + q (P.letters 1)*half
  · change _ = q (P.letters 2)
    linear_combination -(algebraMap ℚ A (1/2))*ch + q (P.letters 2)*half
  · change _ = q (P.letters 4)
    linear_combination q (P.letters 4)*half
  · change _ = q (P.letters 5)
    linear_combination q (P.letters 5)*half

@[expose] noncomputable def normalParameters (j : ℕ) : A :=
  (normalExpr j).ringValue (q ∘ parameters P)

@[expose] noncomputable def seedAt (i : Fin 6) : A :=
  formValue (normalParameters P q) (seed i)

theorem cleared_seed (hν : IsPlace ν) (hp : (q P.scale)^2=0) (i : Fin 6) :
    letI := ((placeConstants hν).comp (algebraMap ℚ ℂ)).toAlgebra
    let v := scaled (words (tables i)) weights (fun _ => 0) (heights i) 0 P.scale 1 P.letters
    (v:F) = (P.scale:F)^(heights i) * val (StationaryRows.inputs k φ) (words (tables i)) ∧
    q v = (factorExpr i).ringValue (q ∘ parameters P) * seedAt P q i := by
  letI := ((placeConstants hν).comp (algebraMap ℚ ℂ)).toAlgebra
  constructor
  · exact scaled_words (valRing ν).subtype (p := P.scale) rfl P.nonzero P.letters _ P.value _ _ (table_bounds i)
  · rw [map_scaled,map_one,show (q ∘ P.letters) = (fun j => q (P.letters j)) from rfl, ←funext (input_parameters P q)]
    have H := first_layers (q ∘ parameters P) hp i
    rw [formExpr_apply] at H
    exact H

theorem seed_row_zero (hν : IsPlace ν) (hp : (q P.scale)^2=0)
    (hr : ∀ j : Fin 3, φ (row k j.castSucc)=0) (j : Fin 3) :
    seedAt P q (Fin.natAdd 3 j) = 0 := by
  letI := ((placeConstants hν).comp (algebraMap ℚ ℂ)).toAlgebra
  let i := Fin.natAdd 3 j
  obtain ⟨hv,he⟩ := cleared_seed P q hν hp i
  have ht : tables i = rowTable j.castSucc := by fin_cases j <;> rfl
  have zeroVal : val (StationaryRows.inputs k φ) (words (tables i)) = 0 := by
    rw [ht,StationaryRows.words_at]; exact hr j
  rw [zeroVal,mul_zero] at hv
  have zeroScaled : scaled (words (tables i)) weights (fun _ => 0) (heights i) 0 P.scale 1 P.letters = 0 :=
    Subtype.ext hv
  have eq := congrArg q zeroScaled
  rw [map_zero,he] at eq
  have hu : IsUnit ((factorExpr i).ringValue (q ∘ parameters P)) := by
    have hlt : ¬i.val < 3 := by dsimp [i]; omega
    simp only [factorExpr,if_neg hlt,Expr.ringValue,input_parameters]
    exact (((units P 0).map q).pow _).mul (((units P 1).map q).mul ((units P 2).map q))
  exact hu.mul_right_eq_zero.mp eq

end QS.TStar.PositionPole
