module

public import QS.Proofs.NineRowsGenericFibreAxialBoundary

/-! Read the twice-divided constant and once-divided linear parts of
each actual C1 row without dividing in a finite quotient. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

def layerRead {A : Type} [CommRing A] [Algebra ℚ A] (x y : ℕ → A) (z v e : A) (i : Fin 9) :=
  dividedQuad (layeredPivot x v e) y z i

def doubleRead {A : Type} [CommRing A] [Algebra ℚ A] (x y : ℕ → A) (z v e : A) (i : Fin 9) :=
  let C := algebraMap A (HSplit A (x 1))
  layerRead (splitInput x) (C ∘ y) (C z) (C v) (C e) i

theorem layerRead_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (x y : ℕ → A) (z v e : A) (i : Fin 9) :
    let D := layerRead x y z v e i
    (f D.1,f D.2)=layerRead (f ∘ x) (f ∘ y) (f z) (f v) (f e) i := by
  have H := dividedQuad_map f (layeredPivot x v e) y z i
  exact H.trans (congrArg (fun p => dividedQuad p (f ∘ y) (f z) i) (layered_map f x v e))

theorem splitEnd_input {A : Type} [CommRing A] (x : ℕ → A) :
    (splitEnd (x 1)).toRingHom ∘ splitInput x=x := by
  funext j; by_cases h : j=1
  · subst j; simp [Function.comp_apply,splitInput,splitEnd_apply]
  · exact (show splitEnd (x 1) (splitInput x j)=_ by rw [splitInput,if_neg h]; exact (splitEnd _).commutes _)

theorem doubleRead_specialize {A : Type} [CommRing A] [Algebra ℚ A] (x y : ℕ → A) (z v e : A) (i : Fin 9)
    (f : HSplit A (x 1) →ₐ[A] A) :
    let D := doubleRead x y z v e i
    (f D.1,f D.2)=layerRead (f.toRingHom ∘ splitInput x) y z v e i := by
  let C := algebraMap A (HSplit A (x 1))
  have he : f.toRingHom ∘ C ∘ y=y := funext (fun j => f.commutes (y j))
  have H := layerRead_map f.toRingHom (splitInput x) (C ∘ y) (C z) (C v) (C e) i
  dsimp only at H
  rw [he,show f.toRingHom (C z)=z from f.commutes z,show f.toRingHom (C v)=v from f.commutes v,
    show f.toRingHom (C e)=e from f.commutes e] at H
  exact H

def axialCoeff {A : Type} [CommRing A] [Algebra ℚ A] (x y : ℕ → A) (z v e : A) (i : Fin 9) :=
  let D := doubleRead x y z v e i
  (D.1.im, splitEnd (x 1) D.2)

theorem layered_row_exact {A : Type} [CommRing A] [Algebra ℚ A] (x y : ℕ → A) (z v e : A)
    (hy0 : y 0=1) (hy3 : y 3=1) (hy7 : y 7=1) (hy12 : y 12=4) (hy15 : y 15=(-2)*y 13)
    (hunit : IsUnit (tangentFactors (ringOps A) (tangentInput y z) 0))
    (hV : tangentFactors (ringOps A) (tangentInput y z) 0*v=tangentFactors (ringOps A) (tangentInput y z) 1)
    (hE : tangentFactors (ringOps A) (tangentInput y z) 0*e=tangentFactors (ringOps A) (tangentInput y z) 2)
    (i : Fin 9) :
    let p := (layeredPivot x v e).map (splitEnd (x 1)).toRingHom
    let L := axialCoeff x y z v e i
    quadRow p y z (x 1) i=(x 1^2*L.1,x 1*L.2) := by
  let h := x 1
  let P := layeredPivot x v e
  let D := doubleRead x y z v e i
  let x₀ := (splitBase h).toRingHom ∘ splitInput x
  have hv₀ : x₀ 1=0 := by simp [x₀,h,Function.comp_apply,splitInput,splitBase_apply]
  have H₀ := doubleRead_specialize x y z v e i (splitBase h)
  have hzero : D.1.re=0 := (splitBase_apply h D.1).symm.trans
    ((Prod.mk.inj H₀).1.trans (layered_constant_zero x₀ y z v e hv₀ hy0 hy3 hy7 hy12 hy15 hunit hV hE i))
  have H₁ := doubleRead_specialize x y z v e i (splitEnd h)
  dsimp only at H₁
  rw [splitEnd_input] at H₁
  have hB : P.map (splitBase h).toRingHom=boundaryPivot 0 := anchor_base h _ _
  have htop : quadRow (P.map (splitBase h).toRingHom) y z 0 i=(0,0) := by
    rw [hB]; exact boundary_quad_zero y 0 0 z hy0 hy3 (by simpa using hy12) (by simp) i
  have hh := dividedQuad_exact P y z i htop
  obtain ⟨hA,hL⟩ := Prod.mk.inj H₁
  change splitEnd h D.1=(dividedQuad P y z i).1 at hA
  change splitEnd h D.2=(dividedQuad P y z i).2 at hL
  change quadRow (P.map (splitEnd h).toRingHom) y z h i=(h^2*D.1.im,h*splitEnd h D.2)
  dsimp only at hh
  rw [hh,← hA,← hL,splitEnd_apply,hzero,zero_add]
  dsimp only [h]; congr 1; ring

end
end QS.NineRowsGenericFibreProof
