module

public import QS.Lib.ThreefoldFibreAxisJets
import QS.Lib.ThreefoldFibreAxisCubicWords

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading

private theorem table_zero (s : Bool) : retainedTable s 2 4 4 Data.R0_Xi =
    { Data.R0_Xi with chunks := cubicWords s false } := by
  change {Data.R0_Xi with chunks := (retainedTable s 2 4 4 Data.R0_Xi).chunks} = _
  exact congrArg (fun t => {Data.R0_Xi with chunks := t}) (cubic_row_words s false)

private theorem table_one (s : Bool) : retainedTable s 2 4 5 Data.R1_W12 =
    { Data.R1_W12 with chunks := cubicWords s true } := by
  change {Data.R1_W12 with chunks := (retainedTable s 2 4 5 Data.R1_W12).chunks} = _
  exact congrArg (fun t => {Data.R1_W12 with chunks := t}) (cubic_row_words s true)

open Cert.Place
noncomputable section
private def cached (s : Bool) : Bool :=
  let o := axisJetOps 4
  let run v h (V S : ℤ) (T : TermTable) :=
    if V=4 then axisTable o v h V S {Data.R0_Xi with chunks := cubicWords s false}
    else if V=5 then axisTable o v h V S {Data.R1_W12 with chunks := cubicWords s true}
    else axisTable o v h V S (retainedTable s 2 4 V T)
  let err := o.add (axisRowRun o run s .cubic cpVar)
    (o.mul (o.rat (-1)) (axisExpected o s .cubic cpVar))
  match err with
  | none => false
  | some p => p.num.all (fun _ => false)

private theorem cached_eq (s : Bool) : axisCheck s .cubic = cached s := by
  simp only [axisCheck,axisSymbolic,cached,axisRowRun,axisCheckedTable,ite_true,table_zero,table_one]
  rfl

-- The degree-three comparison uses the kernel-checked filters of the two frozen rows.
set_option maxRecDepth 12000 in
-- Kernel reduction sums the surviving cubic products from both seed tables.
set_option maxHeartbeats 8000000 in
theorem axis_cubic_check (side : Bool) : axisCheck side .cubic = true := by
  rw [cached_eq]
  cases side <;> as_aux_lemma => decide +kernel

end
end QS.ThreefoldFibreProof
