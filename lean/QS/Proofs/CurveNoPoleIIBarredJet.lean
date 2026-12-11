module

public import QS.Proofs.ChartNormalizedJets
public import QS.Data.CurveNoPoleIIBarredJet
import QS.Lib.CertBlockDeriv
import Mathlib.Tactic
import QS.Proofs.CurveNoPoleIIJetBlock0
import QS.Proofs.CurveNoPoleIIJetBlock1
import QS.Proofs.CurveNoPoleIIJetBlock2
import QS.Proofs.CurveNoPoleIIJetBlock3
import QS.Proofs.CurveNoPoleIIJetBlock4
import QS.Proofs.CurveNoPoleIIJetBlock5
import QS.Proofs.CurveNoPoleIIJetBlock6
import QS.Proofs.CurveNoPoleIIJetBlock7
import QS.Proofs.CurveNoPoleIIJetBlock8
import QS.Proofs.CurveNoPoleIIJetBlock9
import QS.Proofs.CurveNoPoleIIJetBlock10

public section
namespace QS.CurveNoPoleIIProof
open Cert Cert.ChartJet TStar
noncomputable section

private def parts : List CPoly := [jetBlock0, jetBlock1, jetBlock2, jetBlock3, jetBlock4, jetBlock5, jetBlock6, jetBlock7, jetBlock8, jetBlock9, jetBlock10]

-- Compare the balanced sum of the eleven checked blocks with the primitive numerator.
set_option maxHeartbeats 4000000 in
private theorem sum_check : isNil (addP (sumAll parts) (negP
    (addP (shiftP 64 0 sixthBarred) (shiftP (-512) (B + 256^5) s5)))) = true := by
  decide +kernel

theorem sixthBarred_packed (k : Constants ℂ) :
    Packed k sixthBarred sixthDen 5 (ChartRows.ringJet k true 6) := by
  let x := chartVal k
  let β := mono x B
  let z := ChartRows.ringJet k true 5
  have e := checkDeriv_blocks_sound x (scaled k) (ps := [s5_0, s5_1, s5_2, s5_3, s5_4, s5_5, s5_6, s5_7, s5_8, s5_9, s5_10])
    (qs := parts) (.cons jetBlock0_check (.cons jetBlock1_check (.cons jetBlock2_check (.cons jetBlock3_check (.cons jetBlock4_check (.cons jetBlock5_check (.cons jetBlock6_check (.cons jetBlock7_check (.cons jetBlock8_check (.cons jetBlock9_check (.cons jetBlock10_check (.nil))))))))))))
    (comps_correct k) (other_constant k)
  have hs := congrArg (eval x) (isNil_eq_true sum_check)
  rw [eval_addP, eval_negP, eval_nil, add_neg_eq_zero] at hs
  rw [hs,eval_addP,eval_shiftP x _ 0 sixthBarred (fun t _ i => by simpa [digit] using digit_lt t.2 i),
    eval_shiftP x _ _ s5 (fun t ht => noCarry_terms (q := [(1,B+256^5)]) (p := s5)
      (by decide +kernel) (s := (1,B+256^5)) List.mem_cons_self ht),mono_zero,mul_one,
    mono_add_unit x B 5 (by decide +kernel)] at e
  change (64 : ℤ) * eval x sixthBarred + (-512 : ℤ) * (β * x 5) * eval x s5 =
    β * scaled k (eval x s5) - (4 : ℕ) * eval x s5 * scaled k β at e
  have hp : eval x s5 = (16384 : ChartRing) * β^4 * z := packed_s5 k
  rw [hp] at e
  change _ = β * (512 * D k ((16384 : ChartRing) * β^4 * z)) -
    (4 : ℕ) * ((16384 : ChartRing) * β^4 * z) * (512 * D k β) at e
  rw [Derivation.leibniz,Derivation.leibniz,Derivation.leibniz_pow] at e
  simp only [smul_eq_mul,Nat.cast_ofNat,Int.cast_neg,Int.cast_ofNat] at e
  rw [show D k (16384 : ChartRing) = 0 from (D k).map_natCast 16384] at e
  change eval x sixthBarred = (131072 : ChartRing) * β^5 * (D k z + x 5 * z)
  have hu : IsUnit (64 : ChartRing) := by
    rw [← show algebraMap ℚ ChartRing 64 = 64 from map_natCast _ 64]
    exact ((isUnit_iff_ne_zero.mpr (by norm_num) : IsUnit (64 : ℚ)).map (algebraMap ℚ ChartRing))
  apply hu.mul_left_cancel
  linear_combination e

end
end QS.CurveNoPoleIIProof
