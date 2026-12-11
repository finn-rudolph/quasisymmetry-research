module

public import QS.Statements.M152StaticM148Prop2ReductionAccept
import QS.Proofs.M152StaticM148Prop2Closings
import QS.Lib.CertBranchEval
import QS.Lib.CertElimUniversal
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Type (a) of M148 Prop. 2. M160's nine-row hypothesis gives only the
combination of the two weight-ten forms. Use the cofactor identity before
setting its individual terms to zero. -/

public section
namespace QS.ThreefoldFibreProof
open Cert Cert.Data

variable {F : Type*} [Field F] [CharZero F]

private theorem antidiagonal_identity (x : ℕ → F) :
    eval x M152StaticM148Prop2Reduction.target =
      (x 4)^2 * eval x M152StaticM148Prop2WeightsT5.cert.form.num -
        eval x M152StaticM148Prop2WeightsT3.cert.form.num := by
  have H := M152StaticM148Prop2Closings.proof
  unfold M152StaticM148Prop2Closings Branch.check at H
  rw [Bool.and_eq_true] at H
  have ht := H.2
  have hcheck : Branch.checkCombination 1 M152StaticM148Prop2Reduction.target
      [(M152StaticM148Prop2Reduction.co0,M152StaticM148Prop2WeightsT5.cert.form.num),
       (M152StaticM148Prop2Reduction.co1,M152StaticM148Prop2WeightsT3.cert.form.num)] = true := ht
  have h := (Branch.combination_eval hcheck x).2
  have hc0 : eval x M152StaticM148Prop2Reduction.co0 = (x 4)^2 := by
    simp only [M152StaticM148Prop2Reduction.co0,M152StaticM148Prop2Reduction.co0_0,
      List.flatten_cons,List.flatten_nil,List.append_nil,Cert.eval,List.map_cons,List.map_nil,
      List.sum_cons,List.sum_nil,one_mul,add_zero]
    rw [mono_fin x (r := 5) (by decide)]
    norm_num [digit,Fin.prod_univ_succ]
  have hc1 : eval x M152StaticM148Prop2Reduction.co1 = -1 := by
    change eval x [(-1,0)] = _
    simpa using Branch.eval_intTerm x (-1)
  simpa [hc0,hc1,sub_eq_add_neg] using h

private theorem antidiagonal_target (x : ℕ → F) :
    eval x M152StaticM148Prop2Reduction.target = -8*(x 1)^5*(x 4)^3*(x 6)*(x 8)*(x 6+x 8) := by
  simp only [M152StaticM148Prop2Reduction.target,M152StaticM148Prop2Reduction.target_0,
    List.flatten_cons,List.flatten_nil,List.append_nil,Cert.eval,List.map_cons,List.map_nil,
    List.sum_cons,List.sum_nil]
  simp (disch := decide) only [mono_fin x (r := 9)]
  norm_num [digit,Fin.prod_univ_succ] <;> ring

/-- T3 and T5 have denominators 384 and 64 respectively. Thus the hypothesis
is precisely vanishing of the top of E3 = R3-(t²/6)R5, with denominators
cleared. All four factors divided out here are explicit. -/
theorem antidiagonal_sum_zero (x : ℕ → F) (hm : x 1 ≠ 0) (ht : x 4 ≠ 0)
    (hc : x 6 ≠ 0) (hd : x 8 ≠ 0)
    (he : (x 4)^2 * eval x M152StaticM148Prop2WeightsT5.cert.form.num =
      eval x M152StaticM148Prop2WeightsT3.cert.form.num) : x 6 + x 8 = 0 := by
  have h := antidiagonal_identity x
  rw [antidiagonal_target,he,sub_self] at h
  exact (mul_eq_zero.mp h).resolve_left (mul_ne_zero
    (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ hm)) (pow_ne_zero _ ht)) hc) hd)

end QS.ThreefoldFibreProof
