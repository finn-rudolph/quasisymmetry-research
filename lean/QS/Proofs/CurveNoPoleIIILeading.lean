module

public import QS.Proofs.CurveNoPoleIIIResidues
public import QS.Proofs.CurveNoPoleIIIExponent
public import QS.Proofs.CurveNoPoleIIIIndicial
import QS.Lib.CertChart
import Mathlib.Tactic

/-! The two leading equations used by the frozen exponent closing identity
follow directly from the polar residues of the actual curve germ. -/

public section
namespace QS.CurveNoPoleIIIProof
open TStar Cert Cert.Data.M155Alt3FirstExponentClosing0

private theorem lead_eq0 (x : ℕ → ℂ) :
    let X := x 24
    let W := x 26
    eval x eq0 = W^2*(517*W^2+3179*X^2+1308) - 4*(9*X^2+1)*(583*X^2-5) := by
  simp only [eq0,eq0_0,List.flatten_cons,List.flatten_nil,List.append_nil,eval_cons,eval_nil]
  repeat' rw [mono_eq_prod_of_lt x (N := 27) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit]; ring

private theorem lead_eq1 (x : ℕ → ℂ) :
    let X := x 24
    let W := x 26
    eval x eq1 = -W*(4*X^2-W^2)*(64*X^2-16*W^2-29) := by
  simp only [eq1,eq1_0,List.flatten_cons,List.flatten_nil,List.append_nil,eval_cons,eval_nil]
  repeat' rw [mono_eq_prod_of_lt x (N := 27) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit]; ring

theorem leading {k : Constants ℂ} (g : RamifiedChart k) (hk : k.dl*k.hF ≠ 0) (d : ℕ) :
    let x := RegularExpr.env g d
    x 25 = -2*x 24 ∧ eval x eq0 = 0 ∧ eval x eq1 = 0 := by
  let x := RegularExpr.env g d
  have head (i : Fin 3) : x (24+i) = (g.A i).constantCoeff :=
    (RegularExpr.env_head g d i).trans (PowerSeries.coeff_zero_eq_constantCoeff_apply _)
  obtain ⟨hM,hW⟩ := g.residues hk
  change x 25 = -2*x 24 ∧ eval x eq0 = 0 ∧ eval x eq1 = 0
  rw [lead_eq0,lead_eq1,show x 25 = _ from head 1,show x 24 = _ from head 0,show x 26 = _ from head 2]
  refine ⟨hM,?_⟩
  rcases hW with ⟨w,h|h⟩|⟨h₁,h₂⟩
  · simp [w,h]
  · simp [w,h]
  · have hx : (g.A 0).constantCoeff^2 = -3711/57904 := by linear_combination h₁/57904
    have hw : (g.A 2).constantCoeff^2 = -119795/57904 := by linear_combination h₂/57904
    rw [hx,hw]
    norm_num

end QS.CurveNoPoleIIIProof
