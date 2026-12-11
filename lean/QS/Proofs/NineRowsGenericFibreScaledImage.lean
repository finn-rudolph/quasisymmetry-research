module

public import QS.Proofs.NineRowsGenericFibreAxialFixed

/-! Extract the verified finite polynomial pair after the second h
division from the scaled split algebra. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def scaledTest {A : Type} [CommRing A] (r H h : A) (hh : h=r^3*H) :=
  (scalarSplitMap (faceQuot r 21) H).comp (scaleSplit h (r^3) H hh)

theorem lower_quot {A : Type} [CommRing A] (r a b : A) (hab : faceQuot r 21 a=faceQuot r 21 b) :
    faceQuot r 18 a=faceQuot r 18 b := by
  have h0 : faceQuot r 21 (a-b)=0 := by rw [map_sub,hab,sub_self]
  obtain ⟨t,ht⟩ := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp h0)
  apply sub_eq_zero.mp
  rw [← map_sub,ht,map_mul,map_pow]
  have he : (faceQuot r 18 r)^22=0 := by rw [show 22=19+3 by decide,pow_add,show (faceQuot r 18 r)^19=0 from faceQuot_nil ..,zero_mul]
  rw [he,zero_mul]

theorem scaledTest_read {A : Type} [CommRing A] [IsDomain A] (r H h : A) (hr : r≠0) (hh : h=r^3*H)
    (a b : HSplit A h) (he : scaledTest r H h hh a=scaledTest r H h hh b) :
    faceQuot r 18 a.im=faceQuot r 18 b.im ∧ faceQuot r 18 (splitEnd h a)=faceQuot r 18 (splitEnd h b) := by
  have hre : faceQuot r 21 a.re=faceQuot r 21 b.re := congrArg QuadraticAlgebra.re he
  have him := lower_three r a.im b.im hr (congrArg QuadraticAlgebra.im he)
  refine ⟨him,?_⟩
  simp only [splitEnd_apply,map_add,map_mul,him,lower_quot r _ _ hre]

theorem scaled_coefficients {A : Type} [CommRing A] [IsDomain A] [Algebra ℚ A] (x y : ℕ → A) (z v e r H : A)
    (hr : r≠0) (hh : x 1=r^3*H) (i : Fin 9) (a b : Poly) (s : ℚ)
    (he : let D := doubleRead x y z v e i
      let F := scaledTest r H (x 1) hh
      let X := F ∘ splitInput x
      (F D.1,F D.2)=(algebraMap ℚ _ s*a.qeval X,algebraMap ℚ _ s*b.qeval X)) :
    let f := faceQuot r 18
    let K := axialCoeff x y z v e i
    (f K.1,f K.2)=(algebraMap ℚ _ s*(afterH a).qeval (f ∘ x),algebraMap ℚ _ s*b.qeval (f ∘ x)) := by
  let S := HSplit A (x 1)
  let C := algebraMap A S
  let F := scaledTest r H (x 1) hh
  let π := faceQuot r 18
  let D := doubleRead x y z v e i
  let α := algebraMap ℚ A s
  have hrat : F (C α)=algebraMap ℚ _ s :=
    DFunLike.congr_fun (Subsingleton.elim ((F.comp C).comp (algebraMap ℚ A)) (algebraMap ℚ _)) s
  have hh₁ (g : Poly) : F (C α*g.qeval (splitInput x))=algebraMap ℚ _ s*g.qeval (F ∘ splitInput x) := by
    rw [map_mul,hrat,face_qeval_map]
  have ha := (scaledTest_read r H _ hr hh D.1 _ ((Prod.mk.inj he).1.trans (hh₁ a).symm)).1
  have hb := (scaledTest_read r H _ hr hh D.2 _ ((Prod.mk.inj he).2.trans (hh₁ b).symm)).2
  have him : (C α*a.qeval (splitInput x)).im=α*(afterH a).qeval x := by
    rw [splitPoly_read]; simp [C,S,QuadraticAlgebra.im_mul]
  have hend : splitEnd (x 1) (C α*b.qeval (splitInput x))=α*b.qeval x := by
    rw [map_mul,(splitEnd _).commutes,end_qeval]; rfl
  have hr' : π α=algebraMap ℚ _ s := DFunLike.congr_fun (Subsingleton.elim (π.comp (algebraMap ℚ A)) (algebraMap ℚ _)) s
  change (π D.1.im,π (splitEnd (x 1) D.2))=_
  rw [show π D.1.im=_ from ha,show π (splitEnd (x 1) D.2)=_ from hb,him,hend,map_mul,map_mul,hr',face_qeval_map,face_qeval_map]

theorem divided_congr {A : Type} [CommRing A] [Algebra ℚ A] {h : A} (p : QuadPivot (HSplit A h)) (x y : ℕ → A)
    (hc : ∀ j, j≠4 → j≠5 → j≠6 → x j=y j) (z : A) (i : Fin 9) : dividedQuad p x z i=dividedQuad p y z i := by
  let C := algebraMap A (HSplit A h)
  have hslot := quadSlots_congr p (C ∘ x) (C ∘ y) (fun j h4 h5 h6 => congrArg C (hc j h4 h5 h6))
  have H := quadRow_congr_slots p _ _ hslot (C z) (⟨0,1⟩ : HSplit A h) i
  exact congrArg (fun p : HSplit A h × HSplit A h => (p.1.im,p.2.im)) H

end
end QS.NineRowsGenericFibreProof
