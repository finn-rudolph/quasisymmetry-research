module

public import QS.Proofs.NineRowsGenericFibreTangentLine
public import QS.Proofs.NineRowsGenericFibreDoublePrecision

/-! The axial candidate keeps the entire moving first h-layer in its
two constant velocity coordinates. The next coefficients are taken
from the provisional straight-line pivot. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

def firstPivot (j : Fin 6) := afterH (CollisionCase.g135.pivot j)

def layerTerm {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v : A) (j : Fin 6) :=
  v+x 1*(afterH (firstPivot j)).qeval x

def layeredPivot {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v e : A) : QuadPivot (HSplit A (x 1)) :=
  anchor (x 1) (boundaryPivot 0)
    ⟨⟨0,layerTerm x v 0⟩,⟨0,(firstPivot 1).qeval x⟩,⟨0,layerTerm x e 2⟩,
      ⟨0,(firstPivot 3).qeval x⟩,⟨0,layerTerm x 0 4⟩,⟨0,(firstPivot 5).qeval x⟩⟩

theorem layered_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (φ : A →+* B) (x : ℕ → A) (v e : A) :
    (layeredPivot x v e).map (scalarSplitMap φ (x 1))=layeredPivot (φ ∘ x) (φ v) (φ e) := by
  unfold layeredPivot anchor QuadPivot.map boundaryPivot layerTerm
  simp only [scalarSplitMap,RingHom.coe_mk,MonoidHom.coe_mk,OneHom.coe_mk,map_add,map_mul,map_zero,map_one,map_neg,
    mul_zero,neg_zero,face_qeval_map,Function.comp_apply]

theorem dividedQuad_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B] (f : A →+* B)
    {h : A} (p : QuadPivot (HSplit A h)) (y : ℕ → A) (z : A) (i : Fin 9) :
    let D := dividedQuad p y z i
    (f D.1,f D.2)=dividedQuad (p.map (scalarSplitMap f h)) (f ∘ y) (f z) i := by
  let F := scalarSplitMap f h
  let C := algebraMap A (HSplit A h)
  let C' := algebraMap B (HSplit B (f h))
  have hc (a : A) : F (C a)=C' (f a) := QuadraticAlgebra.ext rfl (map_zero f)
  have hy : F ∘ C ∘ y = C' ∘ f ∘ y := funext (fun j => hc (y j))
  have hH : F ⟨0,1⟩=⟨0,1⟩ := QuadraticAlgebra.ext (map_zero f) (map_one f)
  have H := quadRow_map F p (C ∘ y) (C z) ⟨0,1⟩ i
  rw [hc,hy,hH] at H
  exact congrArg (fun w : HSplit B (f h) × HSplit B (f h) => (w.1.im,w.2.im)) H

theorem layered_origin {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] (f : A →+* B)
    (x : ℕ → A) (v e : A) (hh : f (x 1)=0) :
    ((layeredPivot x v e).map (splitEnd (x 1)).toRingHom).map f=originPivot B := by
  simp [layeredPivot,anchor,boundaryPivot,QuadPivot.map,originPivot,splitEnd_apply,hh]

theorem layered_s {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v e : A) :
    let p := (layeredPivot x v e).map (splitEnd (x 1)).toRingHom
    x 1^2 ∣ p.s0 ∧ x 1 ∣ p.s1 := by
  constructor
  · refine ⟨(afterH (firstPivot 4)).qeval x,?_⟩
    simp [layeredPivot,anchor,boundaryPivot,QuadPivot.map,layerTerm,splitEnd_apply]; ring
  · refine ⟨(firstPivot 5).qeval x,?_⟩
    simp [layeredPivot,anchor,boundaryPivot,QuadPivot.map,splitEnd_apply,mul_comm]

theorem quad_constant {A : Type} [CommRing A] [Algebra ℚ A] (p : QuadPivot A) (y : ℕ → A) (z h : A)
    (i : Fin 9) (h₀ : p.s0=0) :
    (quadRow p y z h i).1=familyRow i (Prod.fst ∘ quadSlots p y) z h := by
  let f : A × A → A := Prod.fst
  have t : TableMap ((ringOps A).quadratic p.s0 p.s1) (ringOps A) f := by
    constructor
    · intro; rfl
    · intro; intro; rfl
    · intro a b; simp [f,TableOps.quadratic,ringOps,h₀]
  let e : (ringOps A).Represents A := ⟨(·=·),fun _ => rfl,fun a b => congrArg₂ (·+·) a b,fun a b => congrArg₂ (·*·) a b⟩
  exact (t.recipe i (quadSlots p y) (z,0) (h,0)).trans
    (familyRecipe_read e _ _ _ _ _ _ _ (fun _ => rfl) rfl rfl)

theorem layered_at_zero {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v e : A) (hx : x 1=0) :
    let p := layeredPivot x v e
    let H : HSplit A (x 1) := ⟨0,1⟩
    p.s0=0 ∧ p.v0=H*algebraMap A _ v ∧ p.e0=H*algebraMap A _ e ∧ H^2=0 := by
  simp [layeredPivot,layerTerm,anchor,boundaryPivot,QuadraticAlgebra.ext_iff,QuadraticAlgebra.re_mul,
    QuadraticAlgebra.im_mul,pow_two,hx]

end
end QS.NineRowsGenericFibreProof
