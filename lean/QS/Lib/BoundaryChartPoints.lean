module

public import QS.Lib.LaurentTableOps
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading

open MvPolynomial Cert Cert.Place

@[expose] def ringOps (A : Type*) [CommRing A] [Algebra ℚ A] : TableOps A :=
  ⟨algebraMap ℚ A, (·+·), (·*·)⟩

@[expose] def unitAlphabet {E : Type*} (o : TableOps E) (a u v e g : E) : Fin 24 → E :=
  let one := o.rat 1
  let zero := o.rat 0
  let k : Constants E := ⟨one,one,zero,zero,zero,o.add (o.rat 4) (o.mul (o.rat 16) g),zero,zero,zero,zero,zero,zero,zero,zero⟩
  symbols one one one a u v e one one one id k

theorem TableOps.Represents.unitAlphabet {A E : Type*} [CommRing A] [Algebra ℚ A]
    {o : TableOps E} (t : o.Represents A) {a u v e g : E} {a' u' v' e' g' : A}
    (ha : t.rel a a') (hu : t.rel u u') (hv : t.rel v v') (he : t.rel e e') (hg : t.rel g g') (i : Fin 24) :
    t.rel (unitAlphabet o a u v e g i) (unitAlphabet (ringOps A) a' u' v' e' g' i) := by
  fin_cases i
  all_goals first | exact t.rat 1 | exact t.rat 0 | exact ha | exact hu | exact hv | exact he | exact t.add (t.rat 4) (t.mul (t.rat 16) hg)

theorem map_homogenizedAt {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B)
    (C : ℚ →+* A) (i : Fin 24) (v : Fin 24 → A) (z h : A) :
    f (homogenizedAt C i v z h) = homogenizedAt (f.comp C) i (fun j => f (v j)) (f z) (f h) := by
  simp [homogenizedAt, map_sum, Finsupp.prod, map_prod]

theorem eval_boundaryForm {A : Type*} [CommRing A] [Algebra ℚ A]
    (i : Fin 9) (a u v e g : A) : aeval ![a,u,v,e,g] (boundaryForm i) =
      velNine (unitAlphabet (ringOps A) a u v e g) i := by
  let φ := (aeval ![a,u,v,e,g] : MvPolynomial (Fin 5) ℚ →ₐ[ℚ] A).toRingHom
  have hc : φ.comp C = algebraMap ℚ A := RingHom.ext fun r => aeval_C _ r
  change φ (homogenizedAt C _ _ 1 0) = _
  rw [map_homogenizedAt, hc, map_one, map_zero]
  let X := (MvPolynomial.X : Fin 5 → MvPolynomial (Fin 5) ℚ)
  let k : Constants (MvPolynomial (Fin 5) ℚ) := ⟨1,1,0,0,0,4+16*X 4,0,0,0,0,0,0,0,0⟩
  have hφ : (fun j => φ (symbols 1 1 1 (X 0) (X 1) (X 2) (X 3) 1 1 1 id k j)) =
      unitAlphabet (ringOps A) a u v e g := by
    funext j
    fin_cases j <;> simp [φ,X,k,unitAlphabet,ringOps,symbols,map_ofNat]
  rw [hφ]
  apply homogenizedAt_nine_velocity
  intro j
  fin_cases j <;> simp [unitAlphabet,ringOps,symbols]

@[expose] noncomputable abbrev cpVar (j : ℕ) := some (varPoly j)
@[expose] noncomputable abbrev ordinaryOps := laurentOps []

@[expose] def ordinaryRep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) : ordinaryOps.Represents A :=
  laurentRep x [] (by simp) (by simp)

theorem ordinaryRep_var {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (j : ℕ) :
    (ordinaryRep x).rel (cpVar j) (x j) := by
  intro s hs
  cases Option.some.inj hs
  exact ⟨by change 0 < 1; decide, qeval_varPoly x j⟩

@[expose] noncomputable def faceOneValue (i : Fin 9) : Option BoundaryPoly :=
  ordinaryOps.nine (unitAlphabet ordinaryOps (ordinaryOps.rat 1) (cpVar 0) (cpVar 1) (cpVar 2) (cpVar 3)) i

theorem faceOneValue_sound {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (i : Fin 9) :
    polyRep x (faceOneValue i) (aeval ![1,x 0,x 1,x 2,x 3] (boundaryForm i)) := by
  rw [eval_boundaryForm]
  let t := ordinaryRep x
  apply t.nine
  apply t.unitAlphabet _ (ordinaryRep_var x 0) (ordinaryRep_var x 1) (ordinaryRep_var x 2) (ordinaryRep_var x 3)
  simpa only [map_one] using t.rat 1

end QS.TStar.Grading
