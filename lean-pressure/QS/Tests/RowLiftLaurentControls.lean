module

import QS.Lib.RowLiftRowC
import QS.Lib.RowLiftRowM
import QS.Lib.RowLiftRowN

/-! M200 (after M193's `RowLiftAltControls`, revision ac420cd). Controls for the Laurent certificates of the rows
`C`, `M`, `N` (`QS.RowLiftAlt.checkLaurent`, data `QS/Data/RowLiftLau*.lean`, checks `QS.RowLift.sumL_*`).

For every row the kernel proves that the check evaluates to `false` (a proof of `= false`, not only a failure to
prove `= true`) for
- one coefficient of one jet changed by one (the jet occurs in one pair only, so the identity is false);
- one multiplier dropped (for `C` and `M` with its pair, for `N` from the joined multipliers of `jet_Q2_3`);
- the jet of largest `ki` degree given the shift `(0, 0)`: the substitution is still sound, but `ki` is not
  cleared, so the sum does not cancel;
- the overflow bound violated (`S = 250`: digit `k` plus `S` reaches 256), where `lauAllOk` fails.
The bounds of the first three still pass, so they fail in the product sum itself. For the corrupted jets of
`C` and `N`, `#guard_msgs` also requires the kernel's rejection of the false claim `= true`. -/

open QS.Cert QS.RowLift QS.RowLiftAlt

/-- One coefficient of a polynomial changed by one. -/
noncomputable def bumpL (p : CPoly) : CPoly := match p with | t :: r => (t.1 + 1, t.2) :: r | [] => []

/-! ### Row `C` -/

/-- `spec_C` with one coefficient of `jet_Q2_2` changed by one. -/
noncomputable def badJetSpecC : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((2, 0), mult_C_0, jet_C32_0),
   ((2, 0), mult_C_4, jet_C_0),
   ((4, 1), mult_C_2, jet_Q2_1),
   ((0, 1), mult_C_3, bumpL jet_Q2_2),
   ((4, 1), mult_C_1, jet_Q2_0)]

/-- `spec_C` without the pair of `jet_Q2_1` (multiplier `mult_C_2`). -/
noncomputable def dropSpecC : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((2, 0), mult_C_0, jet_C32_0),
   ((2, 0), mult_C_4, jet_C_0),
   ((0, 1), mult_C_3, jet_Q2_2),
   ((4, 1), mult_C_1, jet_Q2_0)]

/-- `spec_C` with `jet_Q2_2` (degree 8 in `ki`) given the shift `(0, 0)`. -/
noncomputable def badShiftSpecC : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((2, 0), mult_C_0, jet_C32_0),
   ((2, 0), mult_C_4, jet_C_0),
   ((4, 1), mult_C_2, jet_Q2_1),
   ((8, 1), mult_C_3, jet_Q2_2),
   ((4, 1), mult_C_1, jet_Q2_0)]

example : lauAllOk i_k i_nu lauS_C lauT_C badJetSpecC = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_C lauT_C badJetSpecC = false := by decide +kernel

example : lauAllOk i_k i_nu lauS_C lauT_C dropSpecC = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_C lauT_C dropSpecC = false := by decide +kernel

example : lauAllOk i_k i_nu lauS_C lauT_C badShiftSpecC = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_C lauT_C badShiftSpecC = false := by decide +kernel

example : lauAllOk i_k i_nu 250 lauT_C spec_C = false := by decide +kernel

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (checkLaurent i_k i_ki i_nu i_ni lauS_C lauT_C badJetSpecC = true) = true →
    decide (checkLaurent i_k i_ki i_nu i_ni lauS_C lauT_C badJetSpecC = true) = true
-/
#guard_msgs in
example : checkLaurent i_k i_ki i_nu i_ni lauS_C lauT_C badJetSpecC = true := by decide +kernel

/-! ### Row `M` -/

/-- `spec_M` with one coefficient of `jet_C32_1` changed by one. -/
noncomputable def badJetSpecM : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((0, 0), mult_M_6, jet_M_0),
   ((4, 1), mult_M_1, jet_C32_0),
   ((0, 0), mult_M_0, jet_Q3_0),
   ((2, 2), mult_M_5, jet_Q2_2),
   ((6, 2), mult_M_4, jet_Q2_1),
   ((4, 1), mult_M_2, bumpL jet_C32_1),
   ((6, 2), mult_M_3, jet_Q2_0)]

/-- `spec_M` without the pair of `jet_Q2_1` (multiplier `mult_M_4`). -/
noncomputable def dropSpecM : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((0, 0), mult_M_6, jet_M_0),
   ((4, 1), mult_M_1, jet_C32_0),
   ((0, 0), mult_M_0, jet_Q3_0),
   ((2, 2), mult_M_5, jet_Q2_2),
   ((4, 1), mult_M_2, jet_C32_1),
   ((6, 2), mult_M_3, jet_Q2_0)]

/-- `spec_M` with `jet_Q3_0` (degree 10 in `ki`, 2 in `ni`) given the shift `(0, 0)`. -/
noncomputable def badShiftSpecM : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((0, 0), mult_M_6, jet_M_0),
   ((4, 1), mult_M_1, jet_C32_0),
   ((10, 2), mult_M_0, jet_Q3_0),
   ((2, 2), mult_M_5, jet_Q2_2),
   ((6, 2), mult_M_4, jet_Q2_1),
   ((4, 1), mult_M_2, jet_C32_1),
   ((6, 2), mult_M_3, jet_Q2_0)]

example : lauAllOk i_k i_nu lauS_M lauT_M badJetSpecM = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_M lauT_M badJetSpecM = false := by decide +kernel

example : lauAllOk i_k i_nu lauS_M lauT_M dropSpecM = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_M lauT_M dropSpecM = false := by decide +kernel

example : lauAllOk i_k i_nu lauS_M lauT_M badShiftSpecM = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_M lauT_M badShiftSpecM = false := by decide +kernel

example : lauAllOk i_k i_nu 250 lauT_M spec_M = false := by decide +kernel

/-! ### Row `N` (M193's controls, now on M190's multipliers `mult_N_i`) -/

/-- `spec_N` with one coefficient of `jet_Q2_4` changed by one. -/
noncomputable def badJetSpecN : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((4, 2), mult_N_2 ++ mult_N_6 ++ mult_N_16 ++ mult_N_20, jet_Q2_3),
   ((0, 2), mult_N_1, bumpL jet_Q2_4),
   ((4, 0), mult_N_0, jet_C43_0),
   ((4, 2), mult_N_3 ++ mult_N_7 ++ mult_N_14 ++ mult_N_19 ++ mult_N_23, jet_Q2_2),
   ((8, 2), mult_N_4 ++ mult_N_8 ++ mult_N_13 ++ mult_N_18 ++ mult_N_22, jet_Q2_1),
   ((8, 2), mult_N_5 ++ mult_N_9 ++ mult_N_11 ++ mult_N_17 ++ mult_N_21, jet_Q2_0),
   ((6, 1), mult_N_10 ++ mult_N_27, jet_C_1),
   ((2, 1), mult_N_15, jet_C_2),
   ((4, 0), mult_N_28, jet_N_0),
   ((2, 0), mult_N_24, jet_M_1),
   ((2, 0), mult_N_25, jet_M_0),
   ((6, 1), mult_N_12 ++ mult_N_26, jet_C_0)]

/-- `spec_N` without the multiplier `mult_N_20` of `jet_Q2_3`. -/
noncomputable def dropSpecN : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((4, 2), mult_N_2 ++ mult_N_6 ++ mult_N_16, jet_Q2_3),
   ((0, 2), mult_N_1, jet_Q2_4),
   ((4, 0), mult_N_0, jet_C43_0),
   ((4, 2), mult_N_3 ++ mult_N_7 ++ mult_N_14 ++ mult_N_19 ++ mult_N_23, jet_Q2_2),
   ((8, 2), mult_N_4 ++ mult_N_8 ++ mult_N_13 ++ mult_N_18 ++ mult_N_22, jet_Q2_1),
   ((8, 2), mult_N_5 ++ mult_N_9 ++ mult_N_11 ++ mult_N_17 ++ mult_N_21, jet_Q2_0),
   ((6, 1), mult_N_10 ++ mult_N_27, jet_C_1),
   ((2, 1), mult_N_15, jet_C_2),
   ((4, 0), mult_N_28, jet_N_0),
   ((2, 0), mult_N_24, jet_M_1),
   ((2, 0), mult_N_25, jet_M_0),
   ((6, 1), mult_N_12 ++ mult_N_26, jet_C_0)]

/-- `spec_N` with `jet_Q2_4` (degree 12 in `ki`) given the shift `(0, 0)`. -/
noncomputable def badShiftSpecN : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((4, 2), mult_N_2 ++ mult_N_6 ++ mult_N_16 ++ mult_N_20, jet_Q2_3),
   ((12, 2), mult_N_1, jet_Q2_4),
   ((4, 0), mult_N_0, jet_C43_0),
   ((4, 2), mult_N_3 ++ mult_N_7 ++ mult_N_14 ++ mult_N_19 ++ mult_N_23, jet_Q2_2),
   ((8, 2), mult_N_4 ++ mult_N_8 ++ mult_N_13 ++ mult_N_18 ++ mult_N_22, jet_Q2_1),
   ((8, 2), mult_N_5 ++ mult_N_9 ++ mult_N_11 ++ mult_N_17 ++ mult_N_21, jet_Q2_0),
   ((6, 1), mult_N_10 ++ mult_N_27, jet_C_1),
   ((2, 1), mult_N_15, jet_C_2),
   ((4, 0), mult_N_28, jet_N_0),
   ((2, 0), mult_N_24, jet_M_1),
   ((2, 0), mult_N_25, jet_M_0),
   ((6, 1), mult_N_12 ++ mult_N_26, jet_C_0)]

example : lauAllOk i_k i_nu lauS_N lauT_N badJetSpecN = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N badJetSpecN = false := by decide +kernel

example : lauAllOk i_k i_nu lauS_N lauT_N dropSpecN = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N dropSpecN = false := by decide +kernel

example : lauAllOk i_k i_nu lauS_N lauT_N badShiftSpecN = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N badShiftSpecN = false := by decide +kernel

example : lauAllOk i_k i_nu 250 lauT_N spec_N = false := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni 250 lauT_N spec_N = false := by decide +kernel

/--
error: (kernel) application type mismatch
  id (Eq.refl true)
argument has type
  true = true
but function has type
  decide (checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N badJetSpecN = true) = true →
    decide (checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N badJetSpecN = true) = true
-/
#guard_msgs in
example : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N badJetSpecN = true := by decide +kernel
