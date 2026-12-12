module

public import QS.Proofs.NineRowsGenericFibreTruncatedRows
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Recover the original thirteen profile coefficients from the collision
parameters. The three velocity letters are supplied by the quadratic lift. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

theorem decoded_three {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ) (c : CollisionCase)
    (hK : c=.k135 ∨ profileK k=0) (Z H : A) :
    let X := collisionInput σ k Z H
    rawThree X c 0=σ k.omF ∧ rawThree X c 1=σ k.lFG ∧ rawThree X c 2=σ k.mFGG := by
  let X := collisionInput σ k Z H
  have hF : 4+X 6=σ k.omF := by
    change 4+σ (k.omF-4)=_
    rw [map_sub,map_ofNat]; ring
  have hkk : (if c=.k135 then X 9 else 0)=σ (profileK k) := by
    split
    · rfl
    next hc => rw [hK.resolve_left hc,map_zero]
  have hrat : algebraMap ℚ A (1/2)=σ ((1:ℂ)/2) := by
    have he := DFunLike.congr_fun (Subsingleton.elim (algebraMap ℚ A) (σ.comp (algebraMap ℚ ℂ))) (1/2)
    exact he.trans (congrArg σ (by norm_num : algebraMap ℚ ℂ (1/2)=(1:ℂ)/2))
  refine ⟨hF,?_,?_⟩
  · change algebraMap ℚ A (1/2)*((if c=.k135 then X 9 else 0)-(4+X 6)*σ k.omG)=σ k.lFG
    rw [hkk,hF,hrat,← map_mul,← map_sub,← map_mul]
    congr 1; unfold profileK; ring
  · change σ (k.mFGG+k.omF*k.lGG)-(4+X 6)*σ k.lGG=σ k.mFGG
    rw [hF,map_add,map_mul]; ring

theorem quadSlots_congr {A : Type} [CommRing A] (p : QuadPivot A) (x y : ℕ → A)
    (h : ∀ j, j≠4 → j≠5 → j≠6 → x j=y j) : quadSlots p x=quadSlots p y := by
  funext j; unfold quadSlots; split <;> first | rfl | rename_i j h₄ h₅ h₆; rw [h _ h₄ h₅ h₆]

theorem quadRow_congr_slots {A : Type} [CommRing A] [Algebra ℚ A] (p : QuadPivot A) (x y : ℕ → A)
    (h : quadSlots p x=quadSlots p y) (z h₀ : A) (i : Fin 9) : quadRow p x z h₀ i=quadRow p y z h₀ i := by
  unfold quadRow; rw [h]

theorem decoded_slots {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ) (hd : k.dl=1)
    (c : CollisionCase) (hK : c=.k135 ∨ profileK k=0) (q : Fin 3 → A) (y : Fin 5 → A)
    (hpos : ∀ j,q j=(dirNat c.direction j:A)) (ha : y 0=1) (z h : A) :
    ∀ j, j≠4 → j≠5 → j≠6 →
      rawInput σ k q y j=fixedSlots (collisionInput σ k z h) c j := by
  let X := collisionInput σ k z h
  obtain ⟨hF,hL,hM⟩ := decoded_three σ k c hK z h
  intro j
  by_cases hj : j<21
  · suffices H : ∀ j : Fin 21, j.val≠4 → j.val≠5 → j.val≠6 → rawInput σ k q y j=fixedSlots X c j from H ⟨j,hj⟩
    intro j h₄ h₅ h₆
    fin_cases j <;> first
      | rfl
      | exact hF.symm
      | exact hL.symm
      | exact hM.symm
      | exact ha
      | exact hpos 1
      | exact hpos 2
      | exact (h₄ rfl).elim
      | exact (h₅ rfl).elim
      | exact (h₆ rfl).elim
      | change q 0=1; rw [hpos,show dirNat c.direction 0=1 by cases c <;> rfl,Nat.cast_one]
      | change σ k.dl=1; rw [hd,map_one]
  · intro _ _ _
    simp [rawInput,profileAt,fixedSlots,hj,show ¬j<7 by omega]

theorem reduced_divided_input {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (φ : A →+* B) (σ : ℂ →+* A) (k : Constants ℂ) (hd : k.dl=1) (c : CollisionCase)
    (hK : c=.k135 ∨ profileK k=0) (q : Fin 3 → A) (y : Fin 5 → A)
    (hpos : ∀ j,φ (q j)=(dirNat c.direction j:B)) (ha : y 0=1) (z h U : A)
    (hU : φ U=straightU c (φ ∘ collisionInput σ k z h)) (i : Fin 9) :
    let x := collisionInput σ k z h
    let v := dividedQuad (movingLift c x U) (rawInput σ k q y) z i
    (φ v.1,φ v.2)=dividedQuad (finitePivot c (splitInput (φ ∘ x))) (fixedSlots (φ ∘ x) c) (φ z) i := by
  let x := collisionInput σ k z h
  let S := HSplit A h
  let T := HSplit B (φ h)
  let F := scalarSplitMap φ h
  let C := algebraMap A S
  let C' := algebraMap B T
  let p := movingLift c x U
  let p' := finitePivot c (splitInput (φ ∘ x))
  let H : S := ⟨0,1⟩
  let Y := rawInput σ k q y
  have hp : p.map F=p' := movingLift_map φ c x U hU
  have hx : φ ∘ x=collisionInput (φ.comp σ) k (φ z) (φ h) := by
    funext j; cases j with | zero => rfl | succ j => cases j <;> rfl
  have hy : φ ∘ Y=rawInput (φ.comp σ) k (φ ∘ q) (φ ∘ y) := by
    funext j
    by_cases hj : j<7
    · suffices H : ∀ j : Fin 7, φ (Y j)=rawInput (φ.comp σ) k (φ ∘ q) (φ ∘ y) j from H ⟨j,hj⟩
      intro j; fin_cases j <;> first | rfl | exact map_pow φ _ 2
    · simp [Y,rawInput,Function.comp_def,hj]
  have hl := decoded_slots (φ.comp σ) k hd c hK (φ ∘ q) (φ ∘ y) hpos ((congrArg φ ha).trans (map_one φ)) (φ z) (φ h)
  have he : ∀ j, j≠4 → j≠5 → j≠6 → (F ∘ C ∘ Y) j=(C' ∘ fixedSlots (φ ∘ x) c) j := by
    intro j h4 h5 h6
    have hj := hl j h4 h5 h6
    rw [← hx,← hy] at hj
    change (⟨φ (Y j),φ 0⟩ : T) = ⟨_,0⟩
    rw [map_zero]; exact congrArg (fun a : B => (⟨a,0⟩ : T)) hj
  have hslot := quadSlots_congr p' _ _ he
  have Hz : F (C z)=C' (φ z) := by apply QuadraticAlgebra.ext <;> first | rfl | exact map_zero φ
  have HH : F H=(⟨0,1⟩ : T) := QuadraticAlgebra.ext (map_zero φ) (map_one φ)
  have heq := quadRow_map F p (C ∘ Y) (C z) H i
  rw [hp,Hz,HH] at heq
  have hrow := quadRow_congr_slots p' _ _ hslot (C' (φ z)) (⟨0,1⟩ : T) i
  exact congrArg (fun v : T × T => (v.1.im,v.2.im)) (heq.trans hrow)

end
end QS.NineRowsGenericFibreProof
