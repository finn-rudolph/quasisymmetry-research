module

import QS.Lib.RowLiftAltRowNEq
import QS.Lib.RowLiftRowN

/-! M193. Controls for the Laurent check of row `N` (`QS.RowLiftAlt.checkLaurent`, `QS/Lib/RowLiftAltRowN.lean`).

1. **Same statement.** `QS.RowLiftAlt.row_N` and `row_N_model` have exactly the types of M190's
   `QS.RowLift.row_N` and `row_N_model` (`rfl` by proof irrelevance; it fails to elaborate if the types differ).
2. **Negative controls.** The kernel proves that the check evaluates to `false` for
   - one coefficient of `jet_Q2_4` changed by one (this jet occurs in one pair only, so the identity is false);
   - the multiplier `mult_N_20` dropped from the pair of `jet_Q2_3` (the identity is false);
   - the jet `jet_Q2_4` (degree 12 in `ki`) given the shift 0: the substitution is still sound, but `ki` is
     not cleared, so the sum does not cancel;
   - the overflow bound violated (`S = 250`: digit `k` plus `S` reaches 256), where `lauAllOk` fails.
   For the corrupted jet, `#guard_msgs` also requires the kernel's rejection of the false claim `= true`. -/

open QS.Cert QS.RowLift QS.RowLiftAlt

universe u

example : @QS.RowLift.row_N.{u} = @QS.RowLiftAlt.row_N.{u} := rfl

example : @QS.RowLift.row_N_model.{u} = @QS.RowLiftAlt.row_N_model.{u} := rfl

/-- One coefficient of a polynomial changed by one. -/
noncomputable def bumpL (p : CPoly) : CPoly := match p with | t :: r => (t.1 + 1, t.2) :: r | [] => []

/-- `spec_N` with one coefficient of `jet_Q2_4` changed by one. -/
noncomputable def badJetSpecN : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((4, 0), mult_N_0, jet_C43_0),
   ((0, 2), mult_N_1, bumpL jet_Q2_4),
   ((4, 2), mult_N_2 ++ mult_N_6 ++ mult_N_16 ++ mult_N_20, jet_Q2_3),
   ((4, 2), mult_N_3 ++ mult_N_7 ++ mult_N_14 ++ mult_N_19 ++ mult_N_23, jet_Q2_2),
   ((8, 2), mult_N_4 ++ mult_N_8 ++ mult_N_13 ++ mult_N_18 ++ mult_N_22, jet_Q2_1),
   ((8, 2), mult_N_5 ++ mult_N_9 ++ mult_N_11 ++ mult_N_17 ++ mult_N_21, jet_Q2_0),
   ((6, 1), mult_N_10 ++ mult_N_27, jet_C_1),
   ((6, 1), mult_N_12 ++ mult_N_26, jet_C_0),
   ((2, 1), mult_N_15, jet_C_2),
   ((2, 0), mult_N_24, jet_M_1),
   ((2, 0), mult_N_25, jet_M_0),
   ((4, 0), mult_N_28, jet_N_0)]

/-- `spec_N` without the multiplier `mult_N_20` of `jet_Q2_3`. -/
noncomputable def dropSpecN : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((4, 0), mult_N_0, jet_C43_0),
   ((0, 2), mult_N_1, jet_Q2_4),
   ((4, 2), mult_N_2 ++ mult_N_6 ++ mult_N_16, jet_Q2_3),
   ((4, 2), mult_N_3 ++ mult_N_7 ++ mult_N_14 ++ mult_N_19 ++ mult_N_23, jet_Q2_2),
   ((8, 2), mult_N_4 ++ mult_N_8 ++ mult_N_13 ++ mult_N_18 ++ mult_N_22, jet_Q2_1),
   ((8, 2), mult_N_5 ++ mult_N_9 ++ mult_N_11 ++ mult_N_17 ++ mult_N_21, jet_Q2_0),
   ((6, 1), mult_N_10 ++ mult_N_27, jet_C_1),
   ((6, 1), mult_N_12 ++ mult_N_26, jet_C_0),
   ((2, 1), mult_N_15, jet_C_2),
   ((2, 0), mult_N_24, jet_M_1),
   ((2, 0), mult_N_25, jet_M_0),
   ((4, 0), mult_N_28, jet_N_0)]

/-- `spec_N` with the jet `jet_Q2_4` given the shift `(0, 0)`, below its `ki` degree 12. -/
noncomputable def badShiftSpecN : List ((ℕ × ℕ) × CPoly × CPoly) :=
  [((4, 0), mult_N_0, jet_C43_0),
   ((12, 2), mult_N_1, jet_Q2_4),
   ((4, 2), mult_N_2 ++ mult_N_6 ++ mult_N_16 ++ mult_N_20, jet_Q2_3),
   ((4, 2), mult_N_3 ++ mult_N_7 ++ mult_N_14 ++ mult_N_19 ++ mult_N_23, jet_Q2_2),
   ((8, 2), mult_N_4 ++ mult_N_8 ++ mult_N_13 ++ mult_N_18 ++ mult_N_22, jet_Q2_1),
   ((8, 2), mult_N_5 ++ mult_N_9 ++ mult_N_11 ++ mult_N_17 ++ mult_N_21, jet_Q2_0),
   ((6, 1), mult_N_10 ++ mult_N_27, jet_C_1),
   ((6, 1), mult_N_12 ++ mult_N_26, jet_C_0),
   ((2, 1), mult_N_15, jet_C_2),
   ((2, 0), mult_N_24, jet_M_1),
   ((2, 0), mult_N_25, jet_M_0),
   ((4, 0), mult_N_28, jet_N_0)]

/-! The kernel proves that each corrupted check evaluates to `false` (a proof of `= false`, not only a failure
to prove `= true`). The bounds of the first three still pass, so they fail in the product sum itself. -/

example : lauAllOk i_k i_nu lauS_N lauT_N badJetSpecN = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N badJetSpecN = false := by decide +kernel

example : lauAllOk i_k i_nu lauS_N lauT_N dropSpecN = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N dropSpecN = false := by decide +kernel

example : lauAllOk i_k i_nu lauS_N lauT_N badShiftSpecN = true := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni lauS_N lauT_N badShiftSpecN = false := by decide +kernel

example : lauAllOk i_k i_nu 250 lauT_N spec_N = false := by decide +kernel

example : checkLaurent i_k i_ki i_nu i_ni 250 lauT_N spec_N = false := by decide +kernel

-- The false claim `= true` for the corrupted jet: `#guard_msgs` requires the kernel's rejection.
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
