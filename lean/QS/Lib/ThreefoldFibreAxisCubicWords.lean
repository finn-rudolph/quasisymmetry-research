module

public import QS.Lib.ThreefoldFibreAxisJets
import Mathlib.Tactic.Eval
meta import QS.Lib.ThreefoldFibreAxisTrim
meta import QS.Data.TStar4

/-! Cache the words surviving the cubic cutoff before substituting their
coefficients. Each cached list is definitionally checked against the original
filter in the kernel. The witnesses contain only the source's own words. -/

@[expose] public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading

def cubicWords (side rowOne : Bool) : List (List (ℤ × ℕ)) :=
  match side,rowOne with
  | false,false => eval% (retainedTable false 2 4 4 Data.R0_Xi).chunks
  | true,false => eval% (retainedTable true 2 4 4 Data.R0_Xi).chunks
  | false,true => eval% (retainedTable false 2 4 5 Data.R1_W12).chunks
  | true,true => eval% (retainedTable true 2 4 5 Data.R1_W12).chunks

-- The comparisons decode velocity exponents for the 31 frozen chunks of W12.
set_option maxHeartbeats 1800000 in
theorem cubic_row_words (side rowOne : Bool) :
    (retainedTable side 2 4 (if rowOne then 5 else 4) (if rowOne then Data.R1_W12 else Data.R0_Xi)).chunks =
      cubicWords side rowOne := by
  cases side <;> cases rowOne <;> as_aux_lemma => decide +kernel

end QS.ThreefoldFibreProof
