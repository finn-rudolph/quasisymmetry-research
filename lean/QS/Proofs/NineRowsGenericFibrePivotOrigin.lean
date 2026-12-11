module

public import QS.Lib.NineRowsGenericFibreTableMap
public import QS.Proofs.NineRowsGenericFibreCollisionCentre
public import QS.Data.CertDetC6
import QS.Lib.CertChart
import Mathlib.Tactic.FinCases

/-! C6 in the normalization of the packed C1 polynomials. Only the
simultaneous radial and velocity top contributes to the constant Jacobian. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

def originPivot (R : Type) [CommRing R] : QuadPivot R := ⟨0,-1,0,1,0,0⟩
def originLetters {R : Type} [CommRing R] (d : Direction) (j : ℕ) : R :=
  if h : j<7 then ![1,(dirNat d 1:R),(dirNat d 2:R),1,0,0,0] ⟨j,h⟩ else 0

def bothTop (i : Fin 9) (m : ℕ) := inState i m && packedVelocity m == velocityTarget i

def originRow (d : Direction) (i : Fin 9) : PivotTrace ℚ :=
  let o := PivotTrace.ops (0:ℚ) 0 0
  let X := traceSlots (originPivot ℚ) (originLetters d)
  o.sum (((storedRow i).filter (fun t => bothTop i t.2)).map (fun t => packedValue o X 21 [t]))

private theorem const_mul {R : Type} [CommRing R] (x s t a b : R) :
    PivotTrace.mul x s t (.constant a) (.constant b)=.constant (a*b) := by
  simp [PivotTrace.mul,PivotTrace.constant,PivotTrace.remainder]

private theorem tracePow {R : Type} [CommRing R] [Algebra ℚ R] (x s t a : R) (n : ℕ) :
    tablePower (PivotTrace.ops x s t) (.constant a) n=.constant (a^n) := by
  induction n with
  | zero => simp [tablePower,TableOps.product,PivotTrace.ops]
  | succ n ih => rw [tablePower,List.replicate_succ,TableOps.product,List.foldr_cons]
                 change PivotTrace.mul _ _ _ _ (tablePower _ _ n)=_
                 rw [ih,const_mul,pow_succ']

private theorem trace_mul_one {R : Type} [CommRing R] (x s t : R) (p : PivotTrace R) :
    PivotTrace.mul x s t p (.constant 1)=p ∧ PivotTrace.mul x s t p (.constant 0)=.constant 0 := by
  cases p; simp [PivotTrace.mul,PivotTrace.constant,PivotTrace.remainder]

private theorem packed_single_congr {D : Type} (o : TableOps D) (X Y : ℕ → D) (t : ℤ × ℕ)
    (h : ∀ j, digit t.2 j ≠ 0 → X j=Y j) : packedValue o X 21 [t]=packedValue o Y 21 [t] := by
  have he : (List.range 21).map (fun j => o.product (List.replicate (digit t.2 j) (X j))) =
      (List.range 21).map (fun j => o.product (List.replicate (digit t.2 j) (Y j))) := by
    apply List.map_congr_left
    intro j _
    by_cases hv : digit t.2 j=0
    · rw [hv,List.replicate_zero,List.replicate_zero]
    · rw [h j hv]
  simp only [packedValue,List.map_cons,List.map_nil,he]

theorem trace_at_origin {R : Type} [CommRing R] [Algebra ℚ R] (y : ℕ → R) (d : Direction)
    (hy : ∀ j < 7, y j=originLetters d j) (i : Fin 9) :
    traceRow (originPivot R) y 0 0 i=PivotTrace.map (algebraMap ℚ R) (originRow d i) := by
  let o := PivotTrace.ops (0:R) 0 0
  let α := algebraMap ℚ R
  let X := traceSlots (originPivot R) y
  let Y := PivotTrace.map α ∘ traceSlots (originPivot ℚ) (originLetters d)
  have hy4 : y 4=0 := hy 4 (by decide)
  have hf (j : ℕ) (hj : j<7) : X j=Y j := by
    suffices H : ∀ j : Fin 7, X j=Y j from H ⟨j,hj⟩
    intro j
    have hy' := hy j j.isLt
    fin_cases j <;> simp_all [X,Y,traceSlots,originPivot,originLetters,Function.comp_def,PivotTrace.map,
      PivotTrace.constant,PivotTrace.coord,PivotTrace.vCoord,PivotTrace.eCoord]
  let f (t : ℤ × ℕ) := o.mul (o.mul (packedValue o X 21 [t]) (tablePower o (.constant 0) (stateTarget i-packedState t.2)))
    (tablePower o (.constant 0) (velocityTarget i-packedVelocity t.2))
  have he (l : CPoly) (hl : ∀ t ∈ l, t ∈ storedRow i) :
      o.sum (l.map f)=o.sum ((l.filter (fun t => bothTop i t.2)).map fun t => packedValue o Y 21 [t]) := by
    induction l with
    | nil => rfl
    | cons t l ih =>
      rw [List.map_cons,TableOps.sum,List.foldr_cons]
      change o.add (f t) (o.sum (l.map f))=_
      rw [ih (fun a ha => hl a (.tail t ha)),List.filter_cons]
      obtain ⟨_,hv,hs⟩ := packed_bounds i t (hl _ List.mem_cons_self)
      have hh (p : PivotTrace R) := trace_mul_one (0:R) 0 0 p
      split
      next ht =>
        obtain ⟨hts,htv⟩ : packedState t.2=stateTarget i ∧ packedVelocity t.2=velocityTarget i := by simpa [bothTop,inState] using ht
        have hmem : t ∈ stateSlice i := List.mem_filter.mpr ⟨hl _ List.mem_cons_self,beq_iff_eq.mpr hts⟩
        have h7 : t.2<256^7 := of_decide_eq_true ((Bool.and_eq_true_iff.mp ((Bool.and_eq_true_iff.mp
          (List.all_eq_true.mp (state_fits i) t hmem)).1)).1)
        have hxy := packed_single_congr o X Y t (fun j h => hf j (by
          by_contra! hle
          exact h (digit_eq_zero_of_lt_pow (lt_of_lt_of_le h7 (Nat.pow_le_pow_right (by decide) hle)))))
        simp only [List.map_cons,TableOps.sum,List.foldr_cons]
        congr 1
        simp only [f,hts,htv,Nat.sub_self]
        change PivotTrace.mul _ _ _ (PivotTrace.mul _ _ _ _ (tablePower (PivotTrace.ops (0:R) 0 0) (.constant 0) 0)) (tablePower (PivotTrace.ops (0:R) 0 0) (.constant 0) 0)=_
        rw [tracePow,pow_zero]
        rw [(hh _).1,(hh _).1]
        exact hxy
      next ht =>
        have hf0 : f t=PivotTrace.constant 0 := by
          unfold f
          simp only [o,tracePow]
          change PivotTrace.mul _ _ _ (PivotTrace.mul _ _ _ _ (.constant ((0:R)^_))) (.constant ((0:R)^_))=_
          by_cases hvel : packedVelocity t.2=velocityTarget i
          · have hr : packedState t.2≠stateTarget i := by intro h; exact ht (by simp [bothTop,inState,h,hvel])
            rw [zero_pow (by omega : stateTarget i-packedState t.2≠0),(hh _).2,hvel,Nat.sub_self,pow_zero,(hh _).1]
          · rw [zero_pow (by omega : velocityTarget i-packedVelocity t.2≠0),(hh _).2]
        rw [hf0]
        cases o.sum ((l.filter (fun t => bothTop i t.2)).map fun t => packedValue o Y 21 [t])
        simp [o,PivotTrace.ops,PivotTrace.add,PivotTrace.constant]
  unfold traceRow familyRecipe
  rw [hy4]
  change o.sum ((storedRow i).map f)=_
  rw [he _ (fun _ hh => hh)]
  unfold originRow
  rw [(PivotTrace.tableMap α 0 0 0).sum]
  simp only [map_zero,List.map_map,Function.comp_def,TableMap.packed (PivotTrace.tableMap α 0 0 0)]
  rfl

end
end QS.NineRowsGenericFibreProof
