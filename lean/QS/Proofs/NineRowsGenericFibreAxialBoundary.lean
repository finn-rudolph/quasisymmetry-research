module

public import QS.Proofs.NineRowsGenericFibreLayeredPivot
import Mathlib.Tactic.LinearCombination

/-! Transfer the nine first-layer cancellations to the constant component
of the moving quadratic row. Only the two constant velocities enter. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

def tangentInput {A : Type} (y : ℕ → A) (z : A) (j : ℕ) := if j=0 then z else y j

theorem axial_letters {A : Type} [CommRing A] [Algebra ℚ A] (y : ℕ → A) (z : A)
    (hy0 : y 0=1) (hy3 : y 3=1) (hy7 : y 7=1) (hy12 : y 12=4) (hy15 : y 15=(-2)*y 13) :
    ∀ j, j≠4 → j≠5 → j≠6 → tangentLetters (ringOps A) (tangentInput y z) j=y j := by
  intro j h4 h5 h6
  simp only [tangentLetters,tangentInput,ringOps,map_one,map_neg,map_ofNat]
  split
  next h =>
    rcases (show j=0 ∨ j=3 ∨ j=7 by omega) with h|h|h <;> subst j <;> first | exact hy0.symm | exact hy3.symm | exact hy7.symm
  split
  next h => subst j; exact hy12.symm
  split
  next h => subst j; exact hy15.symm
  next _ => rw [if_neg (by omega)]

theorem ring_rep_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B] (f : A →+* B) :
    ∃ r : (ringOps A).Represents B, r.rel=(fun a b => f a=b) := by
  refine ⟨⟨fun a b => f a=b,?_,?_,?_⟩,rfl⟩
  · exact DFunLike.congr_fun (Subsingleton.elim (f.comp (algebraMap ℚ A)) (algebraMap ℚ B))
  · intro a b x y ha hb; exact (map_add f a b).trans (congrArg₂ (·+·) ha hb)
  · intro a b x y ha hb; exact (map_mul f a b).trans (congrArg₂ (·*·) ha hb)

theorem tangent_factors_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (x : ℕ → A) (j : Fin 3) :
    f (tangentFactors (ringOps A) x j)=tangentFactors (ringOps B) (f ∘ x) j := by
  obtain ⟨r,hr⟩ := ring_rep_map f
  simpa only [hr] using tangent_factors_rep r x (f ∘ x) (fun _ => by rw [hr]; rfl) j

theorem projected_slots {A : Type} [CommRing A] (p : QuadPivot A) (y L : ℕ → A) (v e h : A)
    (hy : ∀ j, j≠4 → j≠5 → j≠6 → L j=y j) (hV : p.v0=h*v) (hE : p.e0=h*e) :
    Prod.fst ∘ quadSlots p y=pointSlots L v e h := by
  funext j
  by_cases h4 : j=4
  · subst j; rfl
  by_cases h5 : j=5
  · subst j; exact hV
  by_cases h6 : j=6
  · subst j; exact hE
  simp only [Function.comp_apply,pointSlots,h4,h5,h6,ite_false]
  unfold quadSlots; split <;> first | contradiction | exact (hy _ h4 h5 h6).symm

theorem layered_constant_zero {A : Type} [CommRing A] [Algebra ℚ A] (x y : ℕ → A) (z v e : A) (hx : x 1=0)
    (hy0 : y 0=1) (hy3 : y 3=1) (hy7 : y 7=1) (hy12 : y 12=4) (hy15 : y 15=(-2)*y 13)
    (hunit : IsUnit (tangentFactors (ringOps A) (tangentInput y z) 0))
    (hV : tangentFactors (ringOps A) (tangentInput y z) 0*v=tangentFactors (ringOps A) (tangentInput y z) 1)
    (hE : tangentFactors (ringOps A) (tangentInput y z) 0*e=tangentFactors (ringOps A) (tangentInput y z) 2)
    (i : Fin 9) : (dividedQuad (layeredPivot x v e) y z i).1=0 := by
  let S := HSplit A (x 1)
  let C := algebraMap A S
  let Y := C ∘ y
  let X := tangentInput Y (C z)
  let L := tangentLetters (ringOps S) X
  let p := layeredPivot x v e
  let H : S := ⟨0,1⟩
  have hx' : C ∘ tangentInput y z=X := by funext j; by_cases h : j=0 <;> simp [X,Y,tangentInput,h]
  have hf (j : Fin 3) : C (tangentFactors (ringOps A) (tangentInput y z) j)=tangentFactors (ringOps S) X j :=
    (tangent_factors_map ..).trans (congrArg (fun s => tangentFactors (ringOps S) s j) hx')
  have h0 : Y 0=1 := (congrArg C hy0).trans (map_one C)
  have h3 : Y 3=1 := (congrArg C hy3).trans (map_one C)
  have h12 : Y 12=4 := (congrArg C hy12).trans (map_ofNat C 4)
  have hy := axial_letters Y (C z) h0 h3 ((congrArg C hy7).trans (map_one C)) h12
    ((congrArg C hy15).trans (by simp only [Y,Function.comp_apply,map_mul,map_neg,map_ofNat]))
  obtain ⟨hs,hv,he,hn⟩ := layered_at_zero x v e hx
  have hrow := quad_constant p Y (C z) H i hs
  rw [projected_slots p Y L (C v) (C e) H hy hv he] at hrow
  have hz := tangent_family_line X (C v) (C e) H (hf 0 ▸ hunit.map C)
    (by rw [← hf,← hf,← map_mul,hV]) (by rw [← hf,← hf,← map_mul,hE]) hn i
  have hboundary := boundary_quad_zero Y 0 0 (C z) h0 h3 (by simpa using h12) (by simp) i
  have hbase := (quad_constant (boundaryPivot (0:S)) Y (C z) 0 i rfl).symm.trans (congrArg Prod.fst hboundary)
  have hs₀ : (boundaryPivot (0:S)).v0=0*C v := by simp [boundaryPivot]
  have hs₁ : (boundaryPivot (0:S)).e0=0*C e := by simp [boundaryPivot]
  rw [projected_slots _ Y L _ _ _ hy hs₀ hs₁] at hbase
  have hq : (quadRow p Y (C z) H i).1=0 := hrow.trans (hz.trans hbase)
  exact congrArg QuadraticAlgebra.im hq

end
end QS.NineRowsGenericFibreProof
