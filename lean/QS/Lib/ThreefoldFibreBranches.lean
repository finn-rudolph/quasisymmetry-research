module

public import Mathlib.Data.Fin.VecNotation
public import QS.Statements.M152StaticM148Prop3Side1W1ReductionAccept
public import QS.Statements.M152StaticM148Prop3Side1W2ReductionAccept
public import QS.Statements.M152StaticM148Prop3Side1W3ReductionAccept
public import QS.Statements.M152StaticM148Prop3Side2W1ReductionAccept
public import QS.Statements.M152StaticM148Prop3Side2W2ReductionAccept
public import QS.Statements.M152StaticM148Prop3Side2W3ReductionAccept
import QS.Proofs.M152StaticM148Prop3Side1W1ReductionAccept
import QS.Proofs.M152StaticM148Prop3Side1W2ReductionAccept
import QS.Proofs.M152StaticM148Prop3Side1W3ReductionAccept
import QS.Proofs.M152StaticM148Prop3Side2W1ReductionAccept
import QS.Proofs.M152StaticM148Prop3Side2W2ReductionAccept
import QS.Proofs.M152StaticM148Prop3Side2W3ReductionAccept
import QS.Proofs.CertBranchSound
import QS.Lib.CertElimUniversal
import QS.Lib.CertTable
import Mathlib.Tactic.FinCases
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Evaluation of M152's six M148 Prop. 3 reductions. Side 1 has v as
the polar coordinate, side 2 has u. Band 0 is the quadratic growth regime;
bands 1 and 2 have the same normalized target. -/

public section
namespace QS.ThreefoldFibreProof
open Cert Cert.Data

@[expose] noncomputable def axisCert (mirror : Bool) (band : Fin 3) : Branch.Certificate :=
  if mirror then ![M152StaticM148Prop3Side2W1Reduction.cert,M152StaticM148Prop3Side2W2Reduction.cert,
    M152StaticM148Prop3Side2W3Reduction.cert] band
  else ![M152StaticM148Prop3Side1W1Reduction.cert,M152StaticM148Prop3Side1W2Reduction.cert,
    M152StaticM148Prop3Side1W3Reduction.cert] band

private theorem axisCert_checked (mirror : Bool) (band : Fin 3) :
    Branch.check (axisCert mirror band) = true := by
  cases mirror <;> fin_cases band
  · exact M152StaticM148Prop3Side1W1ReductionAccept.proof.1
  · exact M152StaticM148Prop3Side1W2ReductionAccept.proof.1
  · exact M152StaticM148Prop3Side1W3ReductionAccept.proof.1
  · exact M152StaticM148Prop3Side2W1ReductionAccept.proof.1
  · exact M152StaticM148Prop3Side2W2ReductionAccept.proof.1
  · exact M152StaticM148Prop3Side2W3ReductionAccept.proof.1

variable {F : Type*} [Field F] [CharZero F]

@[expose] def axisSlope (mirror : Bool) (x : ℕ → F) := if mirror then x 3 else x 2
@[expose] def polarVelocity (mirror : Bool) (x : ℕ → F) := if mirror then x 2 else x 3
@[expose] def freePosition (mirror : Bool) (x : ℕ → F) := if mirror then x 6 else x 8
@[expose] def axisRelation (mirror : Bool) (band : Fin 3) (x : ℕ → F) :=
  let u := axisSlope mirror x
  96*u^2+104*u-81 + (if band = 0 then (256*u+328)*polarVelocity mirror x*freePosition mirror x else 0)

private theorem axis_nonzero_input (mirror : Bool) (band : Fin 3) (x : ℕ → F)
    (ha : x 1 = 1) (hμ : polarVelocity mirror x ≠ 0) (ht : x 4 ≠ 0) (hc : x 6 ≠ 0) (hd : x 8 ≠ 0) :
    ∀ g ∈ (axisCert mirror band).nonzero, eval x g ≠ 0 := by
  have he (j : ℕ) : eval x [(1,256^j)] = x j := by simp [Cert.eval,mono_unit]
  have hgo (j : ℕ) (hj : x j ≠ 0)
      (g : CPoly) (hg : g = [(1,256^j)]) : eval x g ≠ 0 := hg ▸ he j ▸ hj
  cases mirror <;> fin_cases band <;> intro g hg
  all_goals
    change g ∈ [_,_,_,_,_] at hg
    simp only [List.mem_cons,List.mem_nil_iff,or_false] at hg
    rcases hg with h | h | h | h | h
    · exact hgo 1 (ha ▸ one_ne_zero) _ h
    · first | exact hgo 3 hμ _ h | exact hgo 2 hμ _ h
    · exact hgo 4 ht _ h
    · exact hgo 6 hc _ h
    · exact hgo 8 hd _ h

-- The longest target has five monomials, each decoded on the first nine letters.
set_option maxRecDepth 4096 in
-- Decoding the branch targets repeatedly reduces the evaluation of the first nine letters.
set_option maxHeartbeats 1200000 in
private theorem axis_target_value (mirror : Bool) (band : Fin 3) (x : ℕ → F) (ha : x 1 = 1) :
    eval x ((axisCert mirror band).target.getD []) =
      (if mirror then -2 else -6) * (polarVelocity mirror x)^6 * (x 4)^5 * (x 6)^3 * (x 8)^3 *
        axisRelation mirror band x := by
  cases mirror <;> fin_cases band
  on_goal 1 =>
    change eval x M152StaticM148Prop3Side1W1Reduction.rootTarget = _
    unfold M152StaticM148Prop3Side1W1Reduction.rootTarget M152StaticM148Prop3Side1W1Reduction.rootTarget_0
  on_goal 2 =>
    change eval x M152StaticM148Prop3Side1W2Reduction.rootTarget = _
    unfold M152StaticM148Prop3Side1W2Reduction.rootTarget M152StaticM148Prop3Side1W2Reduction.rootTarget_0
  on_goal 3 =>
    change eval x M152StaticM148Prop3Side1W3Reduction.rootTarget = _
    unfold M152StaticM148Prop3Side1W3Reduction.rootTarget M152StaticM148Prop3Side1W3Reduction.rootTarget_0
  on_goal 4 =>
    change eval x M152StaticM148Prop3Side2W1Reduction.rootTarget = _
    unfold M152StaticM148Prop3Side2W1Reduction.rootTarget M152StaticM148Prop3Side2W1Reduction.rootTarget_0
  on_goal 5 =>
    change eval x M152StaticM148Prop3Side2W2Reduction.rootTarget = _
    unfold M152StaticM148Prop3Side2W2Reduction.rootTarget M152StaticM148Prop3Side2W2Reduction.rootTarget_0
  on_goal 6 =>
    change eval x M152StaticM148Prop3Side2W3Reduction.rootTarget = _
    unfold M152StaticM148Prop3Side2W3Reduction.rootTarget M152StaticM148Prop3Side2W3Reduction.rootTarget_0
  all_goals
    simp only [axisRelation, axisSlope, polarVelocity, freePosition,
      Bool.false_eq_true, ite_false, ite_true,
      List.flatten_cons,List.flatten_nil,List.append_nil,Cert.eval,List.map_cons,List.map_nil,
      List.sum_cons,List.sum_nil]
    simp (disch := decide) only [mono_fin x (r := 9)]
    norm_num [digit, Fin.prod_univ_succ, Fin.val_zero, Fin.val_succ,ha] <;> ring

/-- Soundness applied to the original weighted form numerators L₀,L₁,X
gives the normalized second-order equation, including both ramified bands. -/
theorem axis_relation_of_forms (mirror : Bool) (band : Fin 3) (x : ℕ → F)
    (ha : x 1 = 1) (hμ : polarVelocity mirror x ≠ 0) (ht : x 4 ≠ 0) (hc : x 6 ≠ 0) (hd : x 8 ≠ 0)
    (hf : ∀ p ∈ (axisCert mirror band).equations, eval x p = 0) :
    axisRelation mirror band x = 0 := by
  let c := axisCert mirror band
  have H := CertBranchSound.proof c (axisCert_checked mirror band) F x hf
    (axis_nonzero_input mirror band x ha hμ ht hc hd)
  have hh : eval x (c.target.getD []) = 0 := by
    cases he : c.target with
    | none => rw [he] at H; exact H.elim
    | some t => simpa only [he,Option.getD_some] using H
  change eval x ((axisCert mirror band).target.getD []) = 0 at hh
  rw [axis_target_value mirror band x ha] at hh
  have hco : (if mirror then -2 else -6 : F) ≠ 0 := by split <;> norm_num
  exact (mul_eq_zero.mp hh).resolve_left (mul_ne_zero
    (mul_ne_zero (mul_ne_zero (mul_ne_zero hco (pow_ne_zero _ hμ)) (pow_ne_zero _ ht)) (pow_ne_zero _ hc))
    (pow_ne_zero _ hd))

end QS.ThreefoldFibreProof
