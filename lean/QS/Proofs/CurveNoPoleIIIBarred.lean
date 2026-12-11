module

public import QS.Proofs.CurveNoPoleIIIRowCheck
import Mathlib.Tactic

namespace QS.CurveNoPoleIIIProof
open Cert Cert.ChartJet TStar

private theorem cancel (xs : CPoly) : addP xs (negP xs) = [] := by
  induction xs with
  | nil => rfl
  | cons t xs ih =>
    rw [addP_cons,show negP (t::xs) = (-t.1,t.2)::negP xs from rfl]
    change (bif Nat.blt t.2 t.2 then _ else bif Nat.beq t.2 t.2 then
      (bif intIsZero (t.1 + -t.1) then addP xs (negP xs) else _) else _) = []
    simp [ih,intIsZero]

private theorem same_derivative (q : CPoly) (hc : compsOk q comps 0 = true) (n : ℕ) :
    checkDeriv B n comps q (derivD B n comps q) = true := by
  rw [checkDeriv,hc,cancel]; rfl

public theorem sixth_packed (k : Constants ℂ) :
    Packed k sixthBarred (512*s5Den) 5 (ChartRows.ringJet k true 6) := by
  let x := chartVal k
  let β := mono x B
  let y := ChartRows.ringJet k true 5
  have H := checkDeriv_sound B 4 comps s5 _ (same_derivative s5 (by decide +kernel) 4)
    x (scaled k) (comps_correct k) (other_constant k)
  have hn : noCarry (orAll ([(1,B+256^5)] : CPoly)) (orAll s5) = true := by decide +kernel
  have hs : eval x s5 = (s5Den : ChartRing)*β^4*y := packed_s5 k
  change eval x (addP _ _) = ((512*s5Den : ℕ) : ChartRing)*β^5*(D k y+x 5*y)
  rw [eval_addP,H,eval_shiftP x _ _ _ (fun t ht => noCarry_terms hn (s := (1,B+256^5)) List.mem_cons_self ht),
    mono_add_unit x B 5 (by decide),hs]
  change β*(512*D k ((s5Den : ChartRing)*β^4*y)) -
    4*((s5Den : ChartRing)*β^4*y)*(512*D k β) +
    512*(β*x 5)*((s5Den : ChartRing)*β^4*y) = _
  simp only [Derivation.leibniz,Derivation.leibniz_pow,(D k).map_natCast,smul_eq_mul,
    nsmul_eq_mul,Nat.cast_mul,Nat.cast_ofNat]
  ring

end QS.CurveNoPoleIIIProof
