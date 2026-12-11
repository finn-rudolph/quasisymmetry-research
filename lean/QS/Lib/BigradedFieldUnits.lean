module

public import QS.Lib.BigradedRowValidity
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

public section
namespace QS.TStar.Grading.RowProgram
open MvPolynomial

theorem eval_table {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (T : TermTable) :
    aeval x (T.eval letter) = T.eval x := by
  simp [TermTable.eval,TermTable.numerator,map_list_sum,map_list_prod,List.map_map,Function.comp_def,letter]

private theorem zero_lett (i : Fin 24) (hi : 10 ≤ i.val) : universalD (letter i) = 0 := by
  change mkDerivation ℚ _ (X i) = _
  rw [mkDerivation_X]
  simp [show ¬i.val < 7 by omega,show ¬i.val < 10 by omega]

theorem slope_units {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {x : Fin 24 → A} {v : Fin 24 → E} (hx : ∀ i, r.rel (v i) (x i))
    (z h : Aˣ) {Z H : E} (hz : r.rel Z ↑z) (hh : r.rel H ↑h) (i : Fin 24) :
    r.rel (slope o v Z H i) (scaleFactor z h (rowLetterWeight 0 i+1) (rowLetterWeight 1 i+1) *
      aeval (unscale z h x) (universalD (letter i))) := by
  unfold slope
  split
  next hi =>
    let j : Fin 7 := ⟨i.val,hi⟩
    have he : universalD (letter i) = (fieldTable (fieldCoord j)).eval letter := by
      change mkDerivation ℚ _ (X i) = _
      rw [mkDerivation_X,dif_pos hi]; rfl
    rw [he,eval_table]
    exact tableValue_units r hx z h hz hh _ _ _ (fits_field j)
  next hi =>
    split
    next hi' =>
      let j : Fin 3 := ⟨i.val-7,by omega⟩
      have he : universalD (letter i) = -(letter i)^2 * (fieldTable (position j)).eval letter := by
        change mkDerivation ℚ _ (X i) = _
        rw [mkDerivation_X,dif_neg hi,dif_pos hi']; rfl
      have hfield (k : Fin 3) : fits (fieldTable (position k)) 1 2 := by
        fin_cases k
        · exact fits_field 0
        · exact fits_field 1
        · exact fits_field 2
      have hF := hfield j
      have hweight : ∀ l : Fin 24, 7 ≤ l.val → l.val < 10 →
          rowLetterWeight 0 l = 0 ∧ rowLetterWeight 1 l = -1 := by decide +kernel
      obtain ⟨w0,w1⟩ := hweight i (by omega) hi'
      rw [he,map_mul,map_neg,map_pow,eval_table]
      simp only [letter,aeval_X]
      change r.rel _ (_ * (-(unscale z h x i)^2 * _))
      have hm : r.rel (o.rat (-1)) (-1 : A) := by simpa only [map_neg,map_one] using r.rat (-1)
      convert r.mul (r.mul hm (r.mul (hx i) (hx i))) (tableValue_units r hx z h hz hh _ _ _ hF) using 1
      simp [unscale,w0,w1,scaleFactor,pow_two]; ring
    next hi' =>
      rw [zero_lett i (by omega),map_zero,mul_zero]
      simpa only [map_zero] using r.rat 0

theorem scaled_derivative_jet {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (s : A) (p : Universal) :
    aeval (fun i => tangentPair (v i) (s*aeval v (universalD (letter i)))) p =
      tangentPair (aeval v p) (s*aeval v (universalD p)) := by
  induction p using MvPolynomial.induction_on with
  | C a => simp only [aeval_C,derivation_C,map_zero,mul_zero]; rfl
  | add p q hp hq =>
    simp only [map_add,hp,hq,mul_add]; rfl
  | mul_X p j hp =>
    simp only [map_mul,hp,aeval_X,Derivation.leibniz,map_add,smul_eq_mul]
    apply TrivSqZeroExt.ext
    · rfl
    · change aeval v p * (s*aeval v (universalD (letter j))) + (s*aeval v (universalD p))*v j = _
      simp only [tangentPair,TrivSqZeroExt.snd_mk,map_mul,aeval_X,letter]; ring

theorem map_factor {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B) (z h : Aˣ) (V S : ℤ) :
    f (scaleFactor z h V S) = scaleFactor (Units.map f.toMonoidHom z) (Units.map f.toMonoidHom h) V S := by
  simp [scaleFactor,← map_zpow]

end QS.TStar.Grading.RowProgram
