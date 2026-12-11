module

public import QS.Proofs.StationaryWordRows
public import QS.Lib.ChartExpressions
import Mathlib.Tactic

/-! Specializations of the two homogenized rows. The coordinates t and t⁻¹ in the
unscaled table have opposite weights. Their normalized values are C and C⁻¹. -/

@[expose] public section
namespace QS.TStar.StationaryRows

open ChartWords ChartCalc

/-- Slots of weight zero, and the normalized t and its inverse, are supplied by base.
The inverse position slots have an additional factor of the moving position ratio r. -/
def letters {S : Type*} (b : Bool) (base : Fin 24 → S) (one r fixed free e : S) (i : Fin 24) : S :=
  match i.val with
  | 1 | 9 => if b then r else one
  | 2 | 8 => if b then one else r
  | 4 => if b then free else fixed
  | 5 => if b then fixed else free
  | 6 => e
  | _ => base i

theorem map_letters {S T : Type*} (f : S → T) (b : Bool) (base : Fin 24 → S)
    (one r fixed free e : S) :
    f ∘ letters b base one r fixed free e =
    letters b (f ∘ base) (f one) (f r) (f fixed) (f free) (f e) := by
  funext i
  cases b <;> fin_cases i <;> rfl

def signed {S : Type*} [Neg S] (b : Bool) (a : S) := if b then a else -a

noncomputable def solved {S : Type*} [CommRing S] [Algebra ℚ S] (b : Bool) (base : Fin 24 → S)
    (s r fixed free : S) :=
  signed b (scaled (etaRow b) w v 2 2 s r (letters b base 1 r fixed free 0))

theorem map_solved {S T : Type*} [CommRing S] [CommRing T] [Algebra ℚ S] [Algebra ℚ T]
    (f : S →+* T) (b : Bool) (base : Fin 24 → S) (s r fixed free : S) :
    f (solved b base s r fixed free) = solved b (f ∘ base) (f s) (f r) (f fixed) (f free) := by
  simp only [solved, signed, apply_ite f, map_neg, map_scaled, map_letters, map_one, map_zero]

def wordExpr (x : Fin 24 → Expr) (row : Row) : Expr :=
  Expr.sum (row.map fun (a,l) => (Expr.rat a).mul ((l.map x).foldr Expr.mul (.rat 1)))

theorem wordExpr_value {F : Type*} [Field F] [CharZero F] (y : ℕ → F) (x : Fin 24 → Expr) (p : Row) :
    (wordExpr x p).value y = val (fun i => (x i).value y) p := by
  have h (l : Word) : ((l.map x).foldr Expr.mul (.rat 1)).value y =
      (l.map (fun i => (x i).value y)).prod := by
    induction l <;> simp_all [Expr.value]
  simp [wordExpr, Expr.sum_value, val, List.map_map, Function.comp_def, Expr.value, h]

def etaFaceExpr (b : Bool) : Expr :=
  let e := (Expr.rat 24).add (((Expr.rat (-2)).mul (.var 24)))
  if b then e.neg else e

def diagExpr (b : Bool) (e : Expr) :=
  letters b (fun i => Expr.var i.val) (.rat 1) (.rat 1) (.rat (-4)) (.var 24) e

def etaCheck (b : Bool) : Expr :=
  let e := wordExpr (diagExpr b (.rat 0)) (face (etaRow b) w 2)
  (if b then e else e.neg).add (etaFaceExpr b).neg

def speedCheck (b : Bool) : Expr :=
  let z := Expr.var 24
  let target := ((Expr.rat 2).mul (z.add (.rat (-12)))).mul (z.add (.rat (-8)))
  (wordExpr (diagExpr b (etaFaceExpr b)) (face (speedRow b) w 3)).add target.neg

def fourthCheck (b : Bool) : Expr :=
  let z := Expr.var 24
  let lead := ((Expr.rat 16).mul ((Expr.var 0).pow 2)).mul (z.add (.rat (-4)))
  let quad := ((z.pow 2).add ((Expr.rat 2).mul z)).add (.rat (-64))
  (wordExpr (diagExpr b (etaFaceExpr b)) (face fourthRow w 4)).add (lead.mul quad).neg

theorem face_checks (b : Bool) :
    (etaCheck b).zeroCheck 0 ∧ (speedCheck b).zeroCheck 0 ∧ (fourthCheck b).zeroCheck 0 := by
  cases b <;> decide +kernel

theorem diagonal_rows (b : Bool) (base : Fin 24 → ℂ) (z : ℂ) :
    let e := solved b base 0 1 (-4) z
    let x := letters b base 1 1 (-4) z e
    scaled (speedRow b) w v 3 3 0 1 x = 2 * ((z-12)*(z-8)) ∧
    scaled fourthRow w v 4 4 0 1 x = 16 * (base 0)^2 * (z-4) * (z^2+2*z-64) := by
  let y : ℕ → ℂ := fun i => if h : i < 24 then base ⟨i,h⟩ else z
  have hy : y 24 = z := rfl
  have hy0 : y 0 = base 0 := rfl

  have diag (e : Expr) : (fun i => ((diagExpr b e) i).value y) =
      letters b base 1 1 (-4) z (e.value y) := by
    funext i
    cases b <;> fin_cases i <;> simp [diagExpr,letters,Expr.value,y]
  have check (e : Expr) := Expr.value_zero_of_check y (B := 0) (by simp [Cert.mono_zero]) e
  obtain ⟨h1,h2,h3⟩ := face_checks b
  have E := check _ h1
  have W := check _ h2
  have R := check _ h3
  have he : solved b base 0 1 (-4) z = (etaFaceExpr b).value y := by
    unfold solved
    rw [scaled_zero_one _ _ _ _ _ _ (eta_bounds b).1]
    simp only [etaCheck, Expr.value, apply_ite, wordExpr_value, diag] at E
    cases b <;> simpa [signed,Expr.value, sub_eq_add_neg] using (eq_neg_of_add_eq_zero_left E)
  dsimp only
  rw [he,scaled_zero_one _ _ _ _ _ _ (speed_bounds b).1,scaled_zero_one _ _ _ _ _ _ fourth_bounds.1]
  simp only [speedCheck,fourthCheck,Expr.value,wordExpr_value,diag,hy,hy0] at W R
  constructor <;> push_cast at * <;> first | linear_combination W | linear_combination R

end QS.TStar.StationaryRows
