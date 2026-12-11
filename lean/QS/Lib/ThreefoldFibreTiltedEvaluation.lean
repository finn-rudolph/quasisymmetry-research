module

public import QS.Lib.ThreefoldFibreTiltedForm
import Mathlib.Tactic.Ring

/-! The checked antidiagonal substitution holds for a general specialization
between commutative rational algebras, and therefore also for dual numbers. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert Cert.Place
noncomputable section

private theorem map_rat' {A B : Type*} [CommRing A] [CommRing B] [Algebra ℚ A] [Algebra ℚ B]
    (f : A →+* B) (q : ℚ) : f (algebraMap ℚ A q) = algebraMap ℚ B q :=
  congrArg (fun g : ℚ →+* B => g q) (Subsingleton.elim (f.comp (algebraMap ℚ A)) (algebraMap ℚ B))

theorem tilted_specialize {A R F : Type*} [CommRing A] [CommRing R] [CommRing F]
    [Algebra ℚ A] [Algebra ℚ R] [Algebra ℚ F]
    (ι : R →+* A) (ρ : R →+* F) (h : R) (hh : ρ h = 0)
    (y : ℕ → A) (v : ℕ → R) (hv : ∀ j, ι (v j) = ι h^tiltedWeights[j]?.getD 0*y j)
    (i : TiltedRow) : ∃ z : R, ι z = ι h^i.bound*i.value y ∧
      (i = .zeroRow → 4*ρ z = fourFace.eval (fun j => ρ (v j))) := by
  have ht := tilted_fields_bound i
  unfold TiltedRow.boundTest at ht
  cases he : i.symbolic with
  | none => simp [he] at ht
  | some p =>
    have hb : packedBound tiltedWeights i.bound p.num = true := by simpa only [he,Option.map_some,Option.getD_some] using ht
    obtain ⟨s,hs,hs'⟩ := packed_specialize ι ρ h hh tiltedWeights y v hv i.bound p.num hb
    obtain ⟨hn,hp⟩ := i.symbolic_rep y p he
    let q := 1/(p.den : ℚ)
    refine ⟨algebraMap ℚ R q*s,?_,?_⟩
    · rw [map_mul,map_rat',hs,← hp]
      change _ = ι h^i.bound*(algebraMap ℚ A q*eval y p.num)
      ring
    · rintro rfl
      let x := ρ ∘ v
      let P : BoundaryPoly := {p with num := packedTop tiltedWeights 6 p.num}
      let top := TiltedRow.zeroRow.symbolic.map (fun p => {p with num := packedTop tiltedWeights 6 p.num})
      have he' : top = some P := by simp only [top,he,Option.map_some,P]
      have htop : polyRep x top (P.qeval x) := by
        intro r H
        rw [he'] at H
        cases Option.some.inj H
        exact ⟨hn,rfl⟩
      let rep := laurentRep x [] (by simp) (by simp)
      have hfour := rep.mul (rep.rat 4) htop
      have H := samePoly_sound x hfour (face_rep x fourFace) tilted_face_checked
      rw [map_ofNat] at H
      rw [map_mul,map_rat',hs']
      exact H

abbrev tiltedFaceValue {K : Type*} [CommRing K] (t c d a s m e dl o : K) :=
  4*(t*t*c*d)*(-2*(m*m*m)*(t*dl+c-d)-4*(s*s)*(m*m)-4*s*(m*m)*a+7*(m*m)*(a*a)+
    16*s*m*e-8*m*a*e-16*(e*e)) + (o-4)*(m*m)*(a*a)*t

theorem fourFace_eval {K : Type*} [CommRing K] (x : Fin 24 → K) :
    fourFace.eval x = tiltedFaceValue (x 0) (x 1) (x 2) (x 3) (x 4) (x 5) (x 6) (x 10) (x 15) := by
  simp only [fourFace,QS.IntegerPolynomialIdentity.Expr.eval,tiltedFaceValue]
  push_cast
  ring

end
end QS.ThreefoldFibreProof
