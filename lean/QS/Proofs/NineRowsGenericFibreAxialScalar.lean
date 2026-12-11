module

public import QS.Proofs.NineRowsGenericFibreNormMinor

/-! The axial residual constants contain h once g=0. Compute the
minor directly after that division, including its pure z term. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def axialConstant (j : Fin 4) : Poly :=
  let p := (CollisionCase.g135.residual j).1
  ⟨(p.num.filter fun t => digit t.2 6 == 0).map (fun t => (t.1,t.2-256)),p.den⟩

def axialLinear (j : Fin 4) : Poly :=
  let p := (CollisionCase.g135.residual j).2
  ⟨p.num.filter (fun t => digit t.2 6 == 0),p.den⟩

def axialEdge : Poly :=
  ⟨edgeMinorAxial.num.filter (fun t => digit t.2 6 == 0),edgeMinorAxial.den⟩

def axialProgram : Option Poly :=
  let o := lightOps (faceWeight 2 3) 18
  scalarTable o .g135 false (o.rat 0) (o.rat 0) (fun j => some (axialConstant j)) (fun j => some (axialLinear j))

-- These four divided constants use only terms with at least one factor h.
theorem axial_positive (j : Fin 4) :
    ((CollisionCase.g135.residual j).1.num.all fun t => decide (digit t.2 6=0 → 0<digit t.2 1))=true := by
  fin_cases j <;> decide +kernel

theorem eval_at_zero_slot {A : Type} [CommRing A] (x : ℕ → A) (j : ℕ) (hx : x j=0) (l : CPoly) :
    eval x (l.filter (fun t => digit t.2 j == 0))=eval x l := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [List.filter_cons]
    split
    · rw [eval_cons,eval_cons,ih]
    next hd =>
      have h : digit a.2 j ≠ 0 := by simpa using hd
      have he : mono x a.2=0 := by
        apply Finset.prod_eq_zero (Finset.mem_range.mpr (lt_of_not_ge (fun hm => h (digit_eq_zero_of_le hm))))
        rw [hx,zero_pow h]
      rw [eval_cons,he,mul_zero,zero_add,ih]

theorem axial_edge_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (hx : x 6=0) :
    axialEdge.qeval x=edgeMinorAxial.qeval x := by
  unfold Poly.qeval axialEdge
  rw [eval_at_zero_slot x 6 hx]

theorem axialProgram_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
    (hz : ∀ a b, 18 < faceWeight 2 3 a+faceWeight 2 3 b → mono x a*mono x b=0) :
    polyRep x axialProgram (scalarValue .g135 false 0 0 (fun j => (axialConstant j).qeval x)
      (fun j => (axialLinear j).qeval x)) := by
  let t := lightRep x _ 18 hz
  have hP (p : Poly) (h : 0<p.den) : t.rel (some p) (p.qeval x) := by
    intro s hs; cases Option.some.inj hs; exact ⟨h,rfl⟩
  have hp (j : Fin 4) : 0<(axialConstant j).den ∧ 0<(axialLinear j).den := by fin_cases j <;> decide +kernel
  have h0 : t.rel ((lightOps (faceWeight 2 3) 18).rat 0) 0 := by simpa only [map_zero] using t.rat 0
  unfold axialProgram
  apply scalarTable_read t .g135 false (P := fun j => some (axialConstant j)) (Q := fun j => some (axialLinear j)) h0 h0
  · exact fun j => hP _ (hp j).1
  · exact fun j => hP _ (hp j).2

-- All four pairs are multiplied after setting g=0 and cancelling one h.
set_option maxRecDepth 12000 in
set_option maxHeartbeats 1600000 in
theorem axial_scalar_check : matchesPoly axialProgram axialEdge = true := by decide +kernel

theorem axial_scalar_zero {A : Type} [CommRing A] (u : A) (a b : Fin 4 → A)
    (hv : ∀ j, a j+b j*u=0) : scalarValue .g135 false 0 0 a b=0 := by
  have he (j : Fin 4) : a j = -(b j*u) := eq_neg_of_add_eq_zero_left (hv j)
  simp [scalarValue,he]
  <;> ring

end
end QS.NineRowsGenericFibreProof
