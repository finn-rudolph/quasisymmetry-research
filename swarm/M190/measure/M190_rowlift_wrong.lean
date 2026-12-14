import QS.Lib.RowLiftRowC
/-! M190 controls for the reduced-row certificates. Expected: the two `right` examples compile and the three
`wrong` examples fail (`decide` reports that the proposition evaluates to `false`). -/
open QS.Cert QS.RowLift

/-- One coefficient changed by one. -/
noncomputable def bump (p : CPoly) : CPoly := match p with | t :: r => (t.1 + 1, t.2) :: r | [] => []

/-- right: the actual certificate of row C. -/
example : checkSum cert_C = true := by decide +kernel

/-- right: the actual second jet of Q2. -/
example : checkDeriv 0 0 rates jet_Q2_1 jet_Q2_2 = true := by decide +kernel

/-- wrong: the second jet of Q2 with one coefficient changed. -/
example : checkDeriv 0 0 rates jet_Q2_1 (bump jet_Q2_2) = true := by decide +kernel

/-- wrong: certificate C with that changed jet. -/
example : checkSum [(mult_C_0, jet_C32_0), (mult_C_1, jet_Q2_0), (mult_C_2, jet_Q2_1),
    (mult_C_3, bump jet_Q2_2), (mult_C_4, jet_C_0), (guardK, guard1_C), (guardN, guard2_C)] = true := by
  decide +kernel

/-- wrong: certificate C with one coefficient of the guard multiplier changed. -/
example : checkSum [(mult_C_0, jet_C32_0), (mult_C_1, jet_Q2_0), (mult_C_2, jet_Q2_1),
    (mult_C_3, jet_Q2_2), (mult_C_4, jet_C_0), (guardK, bump guard1_C), (guardN, guard2_C)] = true := by
  decide +kernel
