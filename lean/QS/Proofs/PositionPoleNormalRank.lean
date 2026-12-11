module

public import QS.Proofs.PositionPoleTangent
public import Mathlib.Algebra.QuadraticAlgebra.Basic
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic

/-! The two normal determinants. The stationary specialization takes place
in the quadratic algebra with ω² = −1. The generic specialization clears a
common denominator in the parameter of the residue conic. -/

@[expose] public section
namespace QS.TStar.PositionPole.Tangent
open PositionPoleNormalData Matrix Polynomial

def pair {A : Type*} (r m : A) (j : ℕ) := if j=0 then r else m
def rowIndex (stationary : Bool) (i : Fin 5) := if stationary && i.val=4 then 5 else i.val
def entryTerms (stationary : Bool) (i j : Fin 5) : Terms :=
  (((rows[rowIndex stationary i]?.getD [])[j.val]?).getD [])

def matrix {A : Type*} [CommRing A] [Algebra ℚ A] (stationary : Bool) (r m : A) :
    Matrix (Fin 5) (Fin 5) A := fun i j => termValue (pair r m) (entryTerms stationary i j)

theorem map_matrix {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (b : Bool) (r m : A) : f.mapMatrix (matrix b r m) = matrix b (f r) (f m) := by
  ext i j
  change f (termValue _ _) = _
  rw [termValue_map]
  apply congrArg (fun x => termValue x _)
  funext j
  by_cases h : j=0 <;> simp [pair,h,Function.comp_def]

def termDeg (w : List (ℕ × ℕ)) := (w.map Prod.snd).sum

-- The actual largest degree is eleven; twelve clears every denominator and is even.
theorem entry_bounds (b : Bool) (i j : Fin 5) :
    (entryTerms b i j).all fun t => (t.2.all fun s => decide (s.1<2)) && decide (termDeg t.2≤12) := by
  cases b <;> fin_cases i <;> fin_cases j <;> decide +kernel

def cleared {A : Type*} [CommRing A] [Algebra ℚ A] (s : A) (v : Terms) : A :=
  (v.map fun (q,w) => algebraMap ℚ A q * (w.map fun (i,n) => (pair (s^2+2) (8*s) i)^n).prod *
    (s^2-2)^(12-termDeg w)).sum

def clearedMatrix {A : Type*} [CommRing A] [Algebra ℚ A] (s : A) : Matrix (Fin 5) (Fin 5) A :=
  fun i j => cleared s (entryTerms false i j)

private theorem map_clearedMatrix {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (s : A) : f.mapMatrix (clearedMatrix s) = clearedMatrix (f s) := by
  ext i j
  change f (cleared _ _) = _
  simp only [clearedMatrix,cleared,map_list_sum,List.map_map,Function.comp_def,map_mul,map_list_prod,
    map_pow,map_sub,map_add,map_ofNat,RingHom.map_rat_algebraMap]
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨q,w⟩ _
  congr 2
  apply congrArg List.prod
  apply List.map_congr_left
  rintro ⟨k,n⟩ _
  by_cases h : k=0 <;> simp [pair,h,map_ofNat]

private theorem cleared_eq {F : Type*} [Field F] [CharZero F] (s r m : F)
    (hr : s^2+2=(s^2-2)*r) (hm : 8*s=(s^2-2)*m) :
    clearedMatrix s = (s^2-2)^12 • matrix false r m := by
  ext i j
  change cleared s _ = (s^2-2)^12 * termValue _ _
  rw [cleared,termValue,←List.sum_map_mul_left]
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨q,w⟩ h
  have hb := (Bool.and_eq_true_iff.mp (List.all_eq_true.mp (entry_bounds false i j) _ h)).2
  have bound : termDeg w≤12 := of_decide_eq_true hb
  have prodEq (u : List (ℕ × ℕ)) :
      (u.map (fun (i,n) => (pair (s^2+2) (8*s) i)^n)).prod =
      (s^2-2)^(termDeg u)*(u.map (fun (i,n) => (pair r m i)^n)).prod := by
    induction u with
    | nil => simp [termDeg]
    | cons t u ih =>
      obtain ⟨k,n⟩ := t
      have eq : pair (s^2+2) (8*s) k = (s^2-2)*pair r m k := by
        by_cases h : k=0 <;> simp [pair,h,hr,hm]
      simp only [List.map_cons,List.prod_cons,eq,mul_pow,ih,termDeg,List.sum_cons,pow_add]
      ring
  simp only [prodEq,Function.comp_apply]
  have powers : (s^2-2)^12 = (s^2-2)^termDeg w*(s^2-2)^(12-termDeg w) := by
    rw [←pow_add,Nat.add_sub_of_le bound]
  rw [powers]
  ring

def genericLeft : Matrix (Fin 5) (Fin 5) ℚ :=
  fun i j => ((genericInverse[i.val]?.getD [])[j.val]?).getD 0

private theorem generic_left_spec : genericLeft * clearedMatrix (1:ℚ) = 1 := by decide +kernel

private theorem eval_det {T : Type*} [Field T] [CharZero T] (t : T) :
    Polynomial.aeval t (clearedMatrix (X : Polynomial ℚ)).det = (clearedMatrix t).det := by
  change (Polynomial.aeval t).toRingHom _ = _
  rw [RingHom.map_det,map_clearedMatrix]; simp

theorem generic_det {F : Type*} [Field F] [CharZero F] (r m : F)
    (tr : Transcendental ℚ r) (h : m^2=8*(r^2-1)) (hn : 1-r^2 ≠ 0) :
    (matrix false r m).det ≠ 0 := by
  have rr : r-1≠0 := by intro H; apply hn; rw [sub_eq_zero.mp H]; norm_num
  let s := m/(2*(r-1))
  have rel : s^2*(r-1)=2*(r+1) := by
    dsimp [s]
    field_simp [rr]
    linear_combination h
  have hr : s^2+2=(s^2-2)*r := by linear_combination -rel
  have hden : s^2-2≠0 := by
    intro H
    rw [H,zero_mul] at hr
    exact (by norm_num : (4:F) ≠ 0) (by linear_combination hr-H)
  have hm : 8*s=(s^2-2)*m := by
    have eq : m=2*(r-1)*s := by dsimp [s]; field_simp
    rw [eq]
    linear_combination -2*s*rel
  have ts : Transcendental ℚ s := by
    intro hs
    apply tr
    have rform : r=(s^2+2)/(s^2-2) := (eq_div_iff hden).mpr (by simpa [mul_comm] using hr.symm)
    rw [rform]
    rw [div_eq_mul_inv]
    have two : IsAlgebraic ℚ (2:F) := by
      simpa only [map_ofNat] using (isAlgebraic_algebraMap (A := F) (2:ℚ))
    exact ((hs.pow 2).add two).mul (IsAlgebraic.inv_iff.mpr ((hs.pow 2).sub two))
  let M := clearedMatrix (X : Polynomial ℚ)
  have nn : M.det ≠ 0 := by
    intro hz
    have q : Polynomial.aeval (1:ℚ) M.det = (clearedMatrix (1:ℚ)).det := eval_det 1
    rw [hz,map_zero] at q
    have H := congrArg Matrix.det generic_left_spec
    rw [Matrix.det_mul,←q,mul_zero,Matrix.det_one] at H
    exact zero_ne_one H
  have H : (clearedMatrix s).det ≠ 0 := fun hz =>
    nn ((transcendental_iff_injective.mp ts) ((eval_det s).trans (hz.trans (map_zero _).symm)))
  rw [cleared_eq s r m hr hm,Matrix.det_smul] at H
  exact right_ne_zero_of_mul H

abbrev Gaussian := QuadraticAlgebra ℚ (-1) 0
def omega : Gaussian := ⟨0,1⟩
def fixedLeft : Matrix (Fin 5) (Fin 5) Gaussian :=
  fun i j => let c := ((stationaryInverse[i.val]?.getD [])[j.val]?).getD (0,0); ⟨c.1,c.2⟩

private theorem fixed_left_spec : fixedLeft * matrix true omega (-4*omega) = 1 := by decide +kernel

theorem fixed_det {F : Type*} [Field F] [CharZero F] (r m : F) (hm : m= -4*r) (hr : r^2= -1) :
    (matrix true r m).det ≠ 0 := by
  let f : Gaussian →ₐ[ℚ] F := QuadraticAlgebra.lift ⟨r,by simpa [←pow_two] using hr⟩
  have fo : f omega = r := by simp [f,omega,QuadraticAlgebra.lift]
  have H := congrArg f.toRingHom.mapMatrix fixed_left_spec
  simp only [map_mul,map_one,map_matrix,fo,map_neg,map_ofNat] at H
  change f.toRingHom omega = r at fo
  rw [fo] at H
  rw [hm]
  intro hz
  have eq := congrArg Matrix.det H
  rw [Matrix.det_mul,hz,mul_zero,Matrix.det_one] at eq
  exact zero_ne_one eq

end QS.TStar.PositionPole.Tangent
