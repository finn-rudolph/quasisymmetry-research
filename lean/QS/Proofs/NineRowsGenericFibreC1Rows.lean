module

public import QS.Proofs.NineRowsGenericFibreC1
public import QS.Data.NZeroC1Group0
public import QS.Data.NZeroC1Group1
public import QS.Data.NZeroC1Group2
import QS.Proofs.NZeroC1Row0Accept
import QS.Proofs.NZeroC1Row1Accept
import QS.Proofs.NZeroC1Row2Accept
import QS.Proofs.NZeroC1Row3Accept
import QS.Proofs.NZeroC1Row4Accept
import QS.Proofs.NZeroC1Row5Accept
import QS.Proofs.NZeroC1Row6Accept
import QS.Proofs.NZeroC1Row7Accept
import QS.Proofs.NZeroC1Row8Accept
import QS.Lib.CertDeriv
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof

open Cert Cert.Data.NZeroC1 TStar

noncomputable section

@[expose] def storedRow : Fin 9 → CPoly := ![row0,row1,row2,row3,row4,row5,row6,row7,row8]
@[expose] def storedDen : Fin 9 → ℤ := ![den0,den1,den2,den3,den4,den5,den6,den7,den8]

private def connection (m : ℤ) := (m : ChartRing) * (coord .a - 2*coord .c)

private theorem log_value (k : Constants ℂ) (j : Fin 3) :
    eval (chartVal k) ((![log0,log1,log2] : Fin 3 → CPoly) j) =
      fieldDen * mono (chartVal k) bias * connection ((![0,1,-1] : Fin 3 → ℤ) j) := by
  let x := chartVal k
  have h1 : mono x 1052944 = mono x bias * coord .c :=
    mono_add_unit x bias 1 (by decide)
  have h3 : mono x 17829904 = mono x bias * coord .a :=
    mono_add_unit x bias 3 (by decide)
  fin_cases j
  · change eval x log0 = (fieldDen : ChartRing) * _ * connection 0
    simp [connection, log0, log0_0]
  · change eval x log1 = (fieldDen : ChartRing) * mono x bias * connection 1
    rw [show log1 = [(-1024,1052944),(512,17829904)] from rfl]
    simp only [eval_cons, eval_nil, h1, h3, connection, fieldDen, Int.cast_ofNat,
      Int.cast_neg, Int.cast_one]
    ring
  · change eval x log2 = (fieldDen : ChartRing) * mono x bias * connection (-1)
    rw [show log2 = [(1024,1052944),(-512,17829904)] from rfl]
    simp only [eval_cons, eval_nil, h1, h3, connection, fieldDen, Int.cast_ofNat,
      Int.cast_neg, Int.cast_one]
    ring

/-- C1 at all nine indices in the chart, with the frozen ordinary derivation
and the two opposite charges. The exponent of the common bias is explicit. -/
theorem stored_rows_at_one (k : Constants ℂ) (hd : k.dl = 1) (i : Fin 9) :
    representsRow k (storedRow i) (storedDen i) (i.val%3+1) (chargedRow k i) := by
  have step := represents_next k hd
  have h0 := represents_seed k hd 0 NZeroC1Row0Accept.proof.1 NZeroC1Row0Accept.proof.2
  have h1 := step 1 row0 row1 log0 den0 den1 (by decide) _ _ h0 (log_value k 0)
    NZeroC1Row1Accept.proof.1 NZeroC1Row1Accept.proof.2
  have h2 := step 2 row1 row2 log0 den1 den2 (by decide) _ _ h1 (log_value k 0)
    NZeroC1Row2Accept.proof.1 NZeroC1Row2Accept.proof.2
  have h3 := represents_seed k hd 1 NZeroC1Row3Accept.proof.1 NZeroC1Row3Accept.proof.2
  have h4 := step 1 row3 row4 log1 den3 den4 (by decide) _ _ h3 (log_value k 1)
    NZeroC1Row4Accept.proof.1 NZeroC1Row4Accept.proof.2
  have h5 := step 2 row4 row5 log1 den4 den5 (by decide) _ _ h4 (log_value k 1)
    NZeroC1Row5Accept.proof.1 NZeroC1Row5Accept.proof.2
  have h6 := represents_seed k hd 2 NZeroC1Row6Accept.proof.1 NZeroC1Row6Accept.proof.2
  have h7 := step 1 row6 row7 log2 den6 den7 (by decide) _ _ h6 (log_value k 2)
    NZeroC1Row7Accept.proof.1 NZeroC1Row7Accept.proof.2
  have h8 := step 2 row7 row8 log2 den7 den8 (by decide) _ _ h7 (log_value k 2)
    NZeroC1Row8Accept.proof.1 NZeroC1Row8Accept.proof.2
  fin_cases i
  · exact h0
  · exact h1
  · exact h2
  · exact h3
  · exact h4
  · exact h5
  · exact h6
  · exact h7
  · exact h8

end
end QS.NineRowsGenericFibreProof
