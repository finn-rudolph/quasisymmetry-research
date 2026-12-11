module
import QS.Proofs.HierarchyCoefficientCheck
meta import QS.Proofs.HierarchyCoefficientCheck
import QS.Statements.Hierarchy
meta import QS.Statements.Hierarchy

/-! A diagnostic for M145 (13), runnable without the stored coefficient candidates.
The theorem `checked_row` gives the semantics of each test. The compiled replay
below is supplementary to the kernel proofs in `QS.Proofs.HierarchyCoefficients`.
Run from the repository root with `swarm/sw lean X123 lake lean ../swarm/X123/replay.lean`. -/

open QS QS.Hierarchy QS.Hierarchy.Coefficients

private def compareRow (label : String) (n : ℕ) (w : Bool) (i j : ℕ) (r : Cert.CPoly) (den : ℕ) :
    IO Unit := do
  unless checkRow n (stages n) w i j r den do
    throw <| IO.userError s!"{label}: elimination or exact row comparison failed"
  IO.println s!"{label}: exact match ({r.length} numerator terms)"

#eval do
  compareRow "W11" 3 true 1 1 JetRows.W11 JetRows.W11_den
  compareRow "H03" 3 false 0 3 JetRows.H03 JetRows.H03_den
  compareRow "H12" 3 false 1 2 JetRows.H12 JetRows.H12_den
  compareRow "W12" 4 true 1 2 JetRows.W12 JetRows.W12_den
  compareRow "H04" 4 false 0 4 JetRows.H04 JetRows.H04_den
  compareRow "H13" 4 false 1 3 JetRows.H13 JetRows.H13_den
  compareRow "H22" 4 false 2 2 JetRows.H22 JetRows.H22_den
