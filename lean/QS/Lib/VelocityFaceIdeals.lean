module

public import QS.Lib.VelocityFaceChecks
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

public section
namespace QS.TStar.Grading
open MvPolynomial Cert Cert.Place

variable {A : Type} [CommRing A] [Algebra ℚ A]

theorem zeroFace_eq (x : ℕ → A) : aeval ![0,x 0,x 1,x 2,x 3] (boundaryForm 0) =
    16*(x 0*(x 0+x 1)-x 2)*(x 2+x 1*(x 0+x 1)) := by
  rw [eval_boundaryForm]
  let t := ordinaryRep x
  have h0 : t.rel (ordinaryOps.rat 0) 0 := by simpa only [map_zero] using t.rat 0
  have hn : t.rel (ordinaryOps.rat (-1)) (-1) := by simpa only [map_neg, map_one] using t.rat (-1)
  have h16 : t.rel (ordinaryOps.rat 16) 16 := by simpa only [map_ofNat] using t.rat 16
  have hs := t.add (ordinaryRep_var x 0) (ordinaryRep_var x 1)
  apply samePoly_sound x _ _ zeroFaceProduct_matches
  · exact t.seed (t.unitAlphabet h0 (ordinaryRep_var x 0) (ordinaryRep_var x 1) (ordinaryRep_var x 2) (ordinaryRep_var x 3)) 0
  · have hr := t.mul (t.mul h16
      (t.add (t.mul (ordinaryRep_var x 0) hs) (t.mul hn (ordinaryRep_var x 2))))
      (t.add (ordinaryRep_var x 2) (t.mul (ordinaryRep_var x 1) hs))
    change polyRep x zeroFaceProduct (16*(x 0*(x 0+x 1)+(-1)*x 2)*(x 2+x 1*(x 0+x 1))) at hr
    simpa only [neg_one_mul,sub_eq_add_neg] using hr

theorem conicFace_eq_zero (x : ℕ → A) (i : Fin 9) (upper : Bool) :
    let s := x 0+x 1
    let e := if upper then x 0*s else -x 1*s
    aeval ![0,x 0,x 1,e,x 3] (boundaryForm i) = 0 := by
  dsimp only
  rw [eval_boundaryForm]
  let t := ordinaryRep x
  have h0 : t.rel (ordinaryOps.rat 0) 0 := by simpa only [map_zero] using t.rat 0
  have hn : t.rel (ordinaryOps.rat (-1)) (-1) := by simpa only [map_neg, map_one] using t.rat (-1)
  have hs := t.add (ordinaryRep_var x 0) (ordinaryRep_var x 1)
  have he : t.rel (conicE upper) (if upper then x 0*(x 0+x 1) else -x 1*(x 0+x 1)) := by
    cases upper
    · simpa only [conicE, Bool.false_eq_true, ite_false, neg_one_mul] using t.mul (t.mul hn (ordinaryRep_var x 1)) hs
    · exact t.mul (ordinaryRep_var x 0) hs
  have hv := t.nine (t.unitAlphabet h0 (ordinaryRep_var x 0) (ordinaryRep_var x 1) he (ordinaryRep_var x 3)) i
  exact (matchesPoly_sound x hv (conicValue_matches i upper)).trans (qeval_zero x)

private theorem faceGen_eval (x : ℕ → A) (i : Fin 3) :
    eval x (faceGen i) = ![3*(x 0+x 1)-4*x 3, 2*x 2-(x 0-x 1), x 0*x 1] i := by
  have hu : mono x 1 = x 0 := mono_unit x 0
  have hv : mono x 256 = x 1 := mono_unit x 1
  have he : mono x 65536 = x 2 := mono_unit x 2
  have hg : mono x 16777216 = x 3 := mono_unit x 3
  have huv : mono x 257 = x 0*x 1 := (mono_add_unit x 1 1 (by decide)).trans (congrArg (· * x 1) hu)
  fin_cases i <;> simp [faceGen, Cert.eval, hu,hv,he,hg,huv] <;> ring

theorem faceOne_span (x : ℕ → A) : Ideal.span (Set.range fun i : Fin 9 => aeval ![1,x 0,x 1,x 2,x 3] (boundaryForm i)) =
    Ideal.span {3*(x 0+x 1)-4*x 3, 2*x 2-(x 0-x 1), x 0*x 1} := by
  have h (i : Fin 9) := matchesPoly_sound x (faceOneValue_sound x i) (faceOneValue_matches i)
  simp_rw [h]
  change Ideal.span (Set.range (fun i => algebraMap ℚ A (1/(faceOneDen i : ℚ))*Cert.eval x (faceOneNum i))) = _
  rw [span_range_rat_scale, faceOneNum_span]
  · congr 1
    simp_rw [faceGen_eval]
    ext y
    simp [or_comm,or_left_comm,or_assoc]
  · intro i
    have hd : faceOneDen i ≠ 0 := by revert i; decide +kernel
    exact one_div_ne_zero (Nat.cast_ne_zero.mpr hd)

end QS.TStar.Grading
