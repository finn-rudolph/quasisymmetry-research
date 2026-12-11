module

public import QS.Lib.BigradedRowHomogenization
public import QS.Lib.CollisionHornerChecks
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

public section
namespace QS.TStar.Grading
open Cert Cert.Place MvPolynomial

private theorem layer_at_dual {R : Type} [CommRing R] (c : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) (i : Fin 24) (im : Bool) :
    let f := (TrivSqZeroExt.inlAlgHom R R R).toRingHom
    let b := pivotBase c (splitRoot c k q z)
    let t := fun j => tangentPair (b j) (correctionDirection p 1 j)
    let a := rowFamily (f.comp c) k q (f z) t i
    layerPart c k q z p i im = (if im then a.im else a.re).snd := by
  let f := (TrivSqZeroExt.inlAlgHom R R R).toRingHom
  let b := pivotBase c (splitRoot c k q z)
  let d := correctionDirection p 1
  let P := rowComponent c k q z i im
  let t j := tangentPair (b j) (d j)
  have H := eval₂_dual_jet (.id R) b d P
  simp only [eval₂_id,RingHom.comp_id] at H
  have E := eval_rowComponent f c k q z i im t
  rw [layerPart_eq]
  exact congrArg TrivSqZeroExt.snd (H.symm.trans E)

private theorem normalize_rep {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (z : R) (p : FirstCorrection R) (n : ℤ) :
    let o := quickOps
    let nt : List Sym := if n < 0 then List.replicate n.natAbs (some (varPoly 1)) else List.replicate n.natAbs (some (varPoly 4))
    polyRep (symbolValues c k q z p) (o.product (some (varPoly 5) :: some (varPoly 6) :: nt))
      (c ((q 0 ^ n*q 1*q 2)⁻¹)) := by
  let x := symbolValues c k q z p
  let r := quickRep x (symbolValues_units c k q hq z p)
  have hp {a : Sym} {v : R} (h : r.rel a v) (N : ℕ) :
      r.rel (quickOps.product (List.replicate N a)) (v^N) := by
    induction N with
    | zero => simpa only [List.replicate_zero,TableOps.product,List.foldr_nil,pow_zero,map_one] using r.rat 1
    | succ N ih => rw [List.replicate_succ,pow_succ']; exact r.mul h ih
  have h5 := quickRep_var x 5
  have h6 := quickRep_var x 6
  cases n with
  | ofNat n =>
    simp only [Int.ofNat_eq_natCast,Int.natCast_nonneg,not_lt.mpr,ite_false,Int.natAbs_natCast,zpow_natCast]
    have h := r.mul h5 (r.mul h6 (hp (quickRep_var x 4) n))
    change r.rel _ (c (q 1)⁻¹*(c (q 2)⁻¹*(c (q 0)⁻¹)^n)) at h
    change r.rel (quickOps.mul _ (quickOps.mul _ (quickOps.product _))) _
    simpa [mul_inv_rev,← inv_pow,map_mul,map_pow,mul_comm,mul_left_comm,mul_assoc] using h
  | negSucc n =>
    simp only [Int.negSucc_lt_zero,ite_true,Int.natAbs_negSucc,zpow_negSucc]
    have h := r.mul h5 (r.mul h6 (hp (quickRep_var x 1) (n+1)))
    change r.rel _ (c (q 1)⁻¹*(c (q 2)⁻¹*(c (q 0))^(n+1))) at h
    change r.rel (quickOps.mul _ (quickOps.mul _ (quickOps.product _))) _
    simpa [mul_inv_rev,map_mul,map_pow,mul_comm,mul_left_comm,mul_assoc] using h

@[expose] noncomputable def cachedFirst (e : CollisionHorner.Cached) (i : Fin 24) (im : Bool) : Sym :=
  let o := quickOps
  let v := e.calculate symbolicOps symbolicRawLetters (symbolicScalar (some (varPoly 0)))
    ((o.rat 0,o.rat 1),(o.rat 0,o.rat 0))
  let nt : List Sym := if unitExponent i < 0 then List.replicate (unitExponent i).natAbs (some (varPoly 1))
    else List.replicate (unitExponent i).natAbs (some (varPoly 4))
  o.mul (o.product ((some (varPoly 5)) :: some (varPoly 6) :: nt)) (if im then v.2.2 else v.1.2)

theorem cachedFirst_rep {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ)
    (hk : k.dl = 1) (q : Fin 3 → ℂ) (hq : ∀ j,q j ≠ 0) (z : R) (p : FirstCorrection R)
    (i : Fin 24) (im : Bool) (E : CollisionHorner.Cached) (hE : E.Valid) (hr : E.program = RowProgram.row i) :
    polyRep (symbolValues c k q z p) (cachedFirst E i im) (layerPart c k q z p i im) := by
  let x := symbolValues c k q z p
  let o := quickOps
  let r := quickRep x (symbolValues_units c k q hq z p)
  let U := splitRoot c k q z
  let f := (TrivSqZeroExt.inlAlgHom R R R).toRingHom
  let b := pivotBase c U
  let d := correctionDirection p 1
  let t j := tangentPair (b j) (d j)
  let B := QuadraticAlgebra (DualNumber R) (t 4) (t 5)
  let inc := algebraMap (DualNumber R) B
  let lifts := inc.comp f
  let sc := lifts.comp c
  have hr0 : r.rel (o.rat 0) 0 := by simpa only [map_zero] using r.rat 0
  have hr1 : r.rel (o.rat 1) 1 := by simpa only [map_one] using r.rat 1
  have hrn : r.rel (o.rat (-1)) (-1) := by simpa only [map_neg,map_one] using r.rat (-1)
  have hx (j : ℕ) : r.rel (some (varPoly j)) (x j) := quickRep_var x j
  have hU : r.rel symbolicRoot U := symbolicRoot_rep c k q hq z p
  have hs₀ : r.jetRep.rel (o.rat 0,some (varPoly 24)) (t 4) := ⟨hr0,hx 24⟩
  have hs₁ : r.jetRep.rel (symbolicRoot,some (varPoly 25)) (t 5) := ⟨hU,hx 25⟩
  let Q := r.jetRep.quadRep (t 4) (t 5) hs₀ hs₁
  have scalar {P : Sym} {a : R} (h : r.rel P a) : Q.rel (symbolicScalar P) (lifts a) :=
    ⟨⟨h,hr0⟩,⟨hr0,hr0⟩⟩
  have rat (d : ℚ) : r.rel (o.rat d) (c (algebraMap ℚ ℂ d)) := by
    have h : algebraMap ℚ R = c.comp (algebraMap ℚ ℂ) := Subsingleton.elim _ _
    simpa only [h,RingHom.comp_apply] using r.rat d
  have om : r.rel (o.add (o.rat 4) (some (varPoly 7))) (c k.omF) := by
    have ha := r.add (rat 4) (hx 7)
    change r.rel _ (c _ + c (profileG k)) at ha
    rw [← map_add] at ha
    simpa [profileG] using ha
  have ell : r.rel (o.mul (o.rat (1/2)) (o.add (some (varPoly 8)) (o.mul (o.rat (-1))
      (o.mul (o.add (o.rat 4) (some (varPoly 7))) (some (varPoly 10)))))) (c k.lFG) := by
    have he := r.mul (rat (1/2)) (r.add (hx 8) (r.mul (rat (-1)) (r.mul om (hx 10))))
    change r.rel _ (c _ * (c (profileK k) + c _ * (c k.omF*c k.omG))) at he
    simp only [← map_mul,← map_add] at he
    have hc : (algebraMap ℚ ℂ) (1/2) * (profileK k + (algebraMap ℚ ℂ) (-1) * (k.omF*k.omG)) = k.lFG := by
      norm_num [profileK]; ring
    rw [hc] at he
    exact he
  let v := chartLetters sc k (sc ∘ q) (fun l => sc (q l)⁻¹) 1 (⟨0,1⟩ : B) ⟨t 0,t 1⟩ ⟨t 2,t 3⟩
  have env (j : Fin 24) : Q.rel (symbolicRawLetters j) (v j) := by
    fin_cases j
    · exact scalar (hx 1)
    · exact scalar (hx 2)
    · exact scalar (hx 3)
    · change Q.rel (symbolicScalar (o.rat 1)) 1
      simpa only [map_one] using scalar hr1
    · exact ⟨⟨hr0,hr0⟩,⟨hr1,hr0⟩⟩
    · exact ⟨⟨hU,hx 20⟩,⟨hrn,hx 21⟩⟩
    · have hn := r.mul (rat (-1/2)) hU
      have he : c (algebraMap ℚ ℂ (-1/2)) = -c (1/2) := by rw [← map_neg]; congr 1; norm_num
      rw [he] at hn
      exact ⟨⟨hn,hx 22⟩,⟨hr1,hx 23⟩⟩
    · exact scalar (hx 4)
    · exact scalar (hx 5)
    · exact scalar (hx 6)
    · change Q.rel (symbolicScalar _) (sc k.dl)
      rw [hk,map_one]
      simpa only [map_one] using scalar hr1
    · exact scalar (hx 9)
    · exact scalar (hx 12)
    · exact scalar (hx 13)
    · exact scalar (hx 14)
    · exact scalar om
    · exact scalar (hx 10)
    · exact scalar (hx 15)
    · exact scalar ell
    · exact scalar (hx 11)
    · exact scalar (hx 16)
    · exact scalar (hx 17)
    · exact scalar (hx 18)
    · exact scalar (hx 19)
  let hh := inc (t 6)
  have hH : Q.rel ((o.rat 0,o.rat 1),(o.rat 0,o.rat 0)) hh := ⟨⟨hr0,hr1⟩,⟨hr0,hr0⟩⟩
  have hH2 : hh^2 = 0 := by
    have hn : (t 6)^2 = 0 := by
      change (TrivSqZeroExt.inr (1:R) : DualNumber R)^2 = 0
      rw [pow_two,TrivSqZeroExt.inr_mul_inr]
    rw [show hh = inc (t 6) from rfl,← map_pow,hn,map_zero]
  have hZ := scalar (hx 0)
  let a := (RowProgram.row i).ringEval v (lifts z) hh
  have admiss : CollisionHorner.Admissible v := by
    constructor
    · change sc k.dl=1
      rw [hk,map_one]
    · intro j
      have hi (l : Fin 3) : sc (q l)*sc ((q l)⁻¹)=1 := by rw [← map_mul,mul_inv_cancel₀ (hq l),map_one]
      fin_cases j
      · exact hi 0
      · exact hi 1
      · exact hi 2
  have EV := E.calculate_rep hE Q admiss env hZ hH hH2
  rw [hr] at EV
  let n := c ((q 0^unitExponent i*q 1*q 2)⁻¹)
  have hn := normalize_rep c k q hq z p (unitExponent i)
  have hpart : layerPart c k q z p i im = n*(if im then a.im else a.re).snd := by
    rw [layer_at_dual]
    change (if im then (lifts n * homogenizedAt (sc.comp (algebraMap ℚ ℂ)) i v (lifts z) hh).im
      else (lifts n * homogenizedAt (sc.comp (algebraMap ℚ ℂ)) i v (lifts z) hh).re).snd = _
    have E := RowProgram.homogenizedAt_program sc k q hq i (1:B) ⟨0,1⟩ ⟨t 0,t 1⟩ ⟨t 2,t 3⟩ (lifts z) hh
    change homogenizedAt _ i v _ _ = a at E
    rw [E]
    cases im <;> simp [lifts,inc,B,f,QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul,
      TrivSqZeroExt.snd_mul,Algebra.smul_def] <;> ring
  rw [hpart]
  cases im
  · exact r.mul hn EV.1.2
  · exact r.mul hn EV.2.2

theorem symbolicFirst_rep {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ)
    (hk : k.dl = 1) (q : Fin 3 → ℂ) (hq : ∀ j,q j ≠ 0) (z : R) (p : FirstCorrection R)
    (i : Fin 24) (im : Bool) :
    polyRep (symbolValues c k q z p) (symbolicFirst i im) (layerPart c k q z p i im) :=
  cachedFirst_rep c k hk q hq z p i im (.direct (RowProgram.row i)) trivial rfl

theorem affineAt_of_horner (f : Fin 24 → CollisionHorner.Form) (models : ∀ i,CollisionHorner.Models (RowProgram.row i) (f i))
    (checks : ∀ i im,CollisionHorner.chartTest (f i) i im = true)
    {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ) (hk : k.dl=1)
    (q : Fin 3 → ℂ) (hq : ∀ j,q j ≠ 0) (z : R) : AffineAt c k q z := by
  intro p i im
  have he := cachedFirst_rep c k hk q hq z p i im (.useForm (RowProgram.row i) (f i)) (models i) rfl
  exact samePoly_sound _ he (symbolicExpectation_rep c k q hq z p i im) (checks i im)

theorem affineAt_of_rawBandChecks (checks : ∀ (i : Fin 24) (im : Bool), rawBandCheck i im = true)
    {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R) (k : Constants ℂ) (hk : k.dl=1)
    (q : Fin 3 → ℂ) (hq : ∀ j,q j ≠ 0) (z : R) : AffineAt c k q z := by
  intro p i im
  exact samePoly_sound _ (symbolicFirst_rep c k hk q hq z p i im) (symbolicExpectation_rep c k q hq z p i im)
    (checks i im)

end QS.TStar.Grading
