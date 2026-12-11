module

public import QS.Proofs.PositionPoleMacaulayCheck
public import QS.Proofs.PositionPoleLines
public import QS.Proofs.PositionPoleZeroMinor
import Mathlib.Tactic

/-! Exclusion of off-conic values over a transcendental residue parameter. -/

public section
namespace QS.TStar.PositionPole.Macaulay
open ChartCalc PositionPoleData Lines Matrix

variable {F : Type*} [Field F] [CharZero F]

private theorem horner_value (x : ℕ → F) (s : Expr) (cs : List ℤ) :
    (horner s cs).ringValue x = intValue (s.ringValue x) cs := by
  induction cs with
  | nil => simp [intValue,horner,Expr.ringValue]
  | cons c w ih =>
    simp only [intValue,horner,List.foldr_cons,Expr.ringValue] at *
    rw [ih]
    rw [map_intCast]

variable (D : Derivation ℚ F F) (r l m e : F) (sys : ResidueSystem D r l m e)

include sys in
private theorem vanishes (i j : Fin 7) (hi : i=1 ∨ i=2 ∨ l≠0) (hj : j=1 ∨ j=2 ∨ l≠0) :
    (normOrCross rv i j).ringValue (residueValues r l m e) = 0 := by
  let x := residueValues r l m e
  have pz : (p 3).ringValue x = 0 := (p_value r l m e _).trans (sys.rows 0)
  let a (k : Fin 7) := (alpha k).ringValue x
  let b (k : Fin 7) := (beta k).ringValue x
  let B := (fromForm quadratic 1).ringValue x
  let C := (fromForm quadratic 2).ringValue x
  have p0 : (-16:F)*e^2 + (B*e+C)=0 := by
    have eq := Expr.ringValue_eq_of_check x _ _ quadratic_check
    rw [pz] at eq
    simpa only [Expr.ringValue,rv,residueValues,x,ite_true,show (3:ℕ)<4 by decide,
      map_neg,map_ofNat] using eq.symm
  have li : a i * e + b i=0 := linear_remainders D r l m e sys i hi
  have lj : a j * e + b j=0 := linear_remainders D r l m e sys j hj
  by_cases h : i=j
  · subst j
    simp only [normOrCross,ite_true,Expr.ringValue,minus,map_neg,map_ofNat]
    change -16*(b i)^2 + -(B*(a i)*(b i)) + C*(a i)^2 = 0
    linear_combination (a i)^2*p0 + (-16*(b i)+16*(a i)*e-B*(a i))*li
  · simp only [normOrCross,if_neg (fun H => h (Fin.ext H)),minus,Expr.ringValue]
    change a i*b j + -(a j*b i)=0
    linear_combination (a i)*lj-(a j)*li

private theorem row_sum_value (r l m e : F) (i : Fin 42) :
    let x := residueValues r l m e
    (rowSum i).ringValue x = ∑ j : Fin 43, coeffEntry r i j * (monomial (rv 1) (rv 2) j).ringValue x := by
  simp only [rowSum,Expr.sum_ringValue,List.map_ofFn,List.sum_ofFn]
  apply Finset.sum_congr rfl
  intro j _
  exact congrArg (· * _) (horner_value _ _ _)

include sys in
private theorem nonzero_l_absurd (ht : Transcendental ℚ r) (hl : l ≠ 0) : False := by
  let x := residueValues r l m e
  let w (j : ℕ) := (monomial (rv 1) (rv 2) j).ringValue x
  have z (i : Fin 42) : (multiple i).ringValue x=0 := by
    obtain ⟨a,b,h,t,k,q,H⟩ : ∃ a b h t k q, multipliers[i.val]?.getD (0,0,0,0,0,0)=(a,b,h,t,k,q) :=
      ⟨_,_,_,_,_,_,rfl⟩
    have hab := multiplier_indices i
    rw [H] at hab
    have hv := vanishes D r l m e sys ⟨a,hab.1⟩ ⟨b,hab.2⟩ (Or.inr (Or.inr hl)) (Or.inr (Or.inr hl))
    change (normOrCross rv a b).ringValue x=0 at hv
    simp only [multiple,H,Expr.ringValue,hv,mul_zero]
  have M (i : Fin 42) : ∑ j : Fin 43, coeffEntry r i j * w j = 0 :=
    (row_sum_value r l m e i).symm.trans ((Expr.ringValue_eq_of_check x _ _ (matrix_rows i)).trans (z i))
  have unit : w 0=1 := by norm_num [w,monomial,colExponents,columns,Expr.ringValue]
  have hn : (fun j : Fin 42 => w j) ≠ 0 := by
    intro h; exact one_ne_zero (unit.symm.trans (congrFun h 0))
  have hb : w 13*w 25=w 42*w 29 := by
    norm_num [w,monomial,colExponents,columns,Expr.ringValue,minus,rv,x,residueValues]
    ring
  apply square_obstruction r ht _ hn (w 42) _ hb
  funext i
  have h := M i
  rw [Fin.sum_univ_castSucc] at h
  simp only [Fin.val_castSucc,Fin.val_last] at h
  change (∑ j : Fin 42, coeffEntry r i j*w j)=w 42 * -(coeffEntry r i 42)
  linear_combination h

private theorem onZero_value (m e : F) (y : ℕ → Expr) (r : F) (h : y = onZero) (f : Form) :
    (formExpr y f).ringValue (residueValues r 0 m e) =
      (formExpr rv f).ringValue (residueValues r 0 m e) := by
  rw [h,formExpr_apply,formExpr_apply]
  apply congrArg (fun z => formValue z f)
  funext j
  by_cases H : j=1
  · subst j; simp [onZero,rv,Expr.ringValue,residueValues]
  · simp [onZero,H]

include sys in
private theorem zero_l_wall (ht : Transcendental ℚ r) (hl : l=0) : m^2=8*(r^2-1) := by
  subst l
  let x := residueValues r 0 m e
  have replace (i j : ℕ) :
      (normOrCross onZero i j).ringValue x=(normOrCross rv i j).ringValue x := by
    dsimp only [x]
    unfold normOrCross
    split <;> simp only [smallForm,minus,Expr.ringValue,onZero_value m e onZero r rfl]
  by_contra hn
  have hw : (wall.ringValue x) ≠ 0 := by
    change m^2 + -(algebraMap ℚ F 8*(r^2 + -(algebraMap ℚ F 1))) ≠ 0
    simpa only [map_ofNat,map_one,← sub_eq_add_neg,sub_ne_zero] using hn
  have z (i : Fin 8) : (zeroMultiple i).ringValue x = 0 := by
    have a := vanishes D r 0 m e sys 1 1 (Or.inl rfl) (Or.inl rfl)
    have b := vanishes D r 0 m e sys 2 2 (Or.inr (Or.inl rfl)) (Or.inr (Or.inl rfl))
    have c := vanishes D r 0 m e sys 1 2 (Or.inl rfl) (Or.inr (Or.inl rfl))
    fin_cases i <;> simp only [zeroMultiple,Expr.ringValue,replace] <;>
      first | exact mul_eq_zero_of_right _ a | exact mul_eq_zero_of_right _ b | exact mul_eq_zero_of_right _ c
  have hnvec : (fun i : Fin 8 => m^i.val) ≠ 0 := by
    intro h
    have eq := congrFun h 0
    change m^0 = 0 at eq
    exact one_ne_zero ((pow_zero m).symm.trans eq)
  apply zero_square_obstruction r ht (fun i => m^i.val) hnvec
  funext i
  have h := (Expr.ringValue_eq_of_check x _ _ (zero_rows i)).trans (z i)
  have hh := (mul_eq_zero.mp h).resolve_left hw
  simp only [zeroSum,Expr.sum_ringValue,List.map_ofFn,List.sum_ofFn] at hh
  change (∑ j : Fin 8, _ * m^j.val) = 0
  convert hh using 1
  apply Finset.sum_congr rfl
  intro j _
  exact congrArg (· * _) (horner_value x (rv 0) (((zeroCoeffs[i.val]?.getD [])[j.val]?).getD [])).symm

include sys in
theorem conic (hr : Transcendental ℚ r) : l=0 ∧ e=0 ∧ m^2=8*(r^2-1) := by
  have hl : l=0 := by by_contra h; exact nonzero_l_absurd D r l m e sys hr h
  have hw := zero_l_wall D r l m e sys hr hl
  have hm : m ≠ 0 := by
    intro he
    rw [he] at hw
    apply sys.unit
    linear_combination hw/8
  have dh := congrArg D hw
  rw [D.leibniz_pow,D.leibniz,map_sub,D.leibniz_pow,D.map_one_eq_zero,
    show D (8:F)=0 from D.map_natCast 8,sys.dm,sys.dr,hl] at dh
  dsimp [residueSpeed] at dh
  simp only [smul_eq_mul,nsmul_eq_mul,pow_one,mul_zero,add_zero,zero_add,sub_zero] at dh
  refine ⟨hl,?_,hw⟩
  apply (mul_eq_zero.mp (show m*e=0 by
    linear_combination dh/4 + (r*m/4+r^2)*hw)).resolve_left hm

end QS.TStar.PositionPole.Macaulay
