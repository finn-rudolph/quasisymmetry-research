module

public import QS.Lib.PressureFastBF
public import QS.Data.PressureFastRow3Data

/-! M209. Row 3, fast route, check 1 of 2, one kernel evaluation: `W` of `beforeFree d 3` (a full table),
compared with the literal `w3`, and the coefficients `[Pu]₁₂`, `[Pv]₂₁` only, hence the coefficient `u v` of the
terminal polynomial of `beforeFree d 3` (`column d … 3 1`, the input of the free term of `advance d 3`), compared
with the literal `tc3`, both up to scale and the guards (`eqvT`, `eqvO`) (`QS/Data/PressureFastRow3Data.lean`,
`lean-pressure/gen/pressure_fast_tables.py`).
M205 computes `Pu`, `Pv` of `beforeFree d 3` as whole tables in two modules (`PressureInputRow3{PU,X3}`), each
forming `W` again. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

/-- `W` of `beforeFree d 3`. -/
def fastW3 : TTab := WO 3 (pilotIns 3) fastBF3

/-- The coefficient `u v` of the terminal polynomial of `beforeFree d 3`, computed. -/
def fastTC : OTab :=
  termAtO 3 1 1 (PuAtOf 1 2 (pilotIns 3) fastW3 fastBF3) (PvAtOf 2 1 (pilotIns 3) fastW3 fastBF3)

/-- The literal of `fastTC`. -/
def tcL : OTab := some (tc3_N, tc3_T)

/-- The literal of `fastW3`. -/
def w3L : TTab := ⟨some (w3N_N, w3N_T), some (w3L_N, w3L_T), some (w3T_N, w3T_T)⟩

def fastTCCheck : Bool := eqvT fastW3 w3L && eqvO fastTC tcL

theorem fastTC_check : fastTCCheck = true := by decide +kernel

section Sound

variable {d : PressureData} {J : Set ℝ}

/-- `W` of `beforeFree d 3` is represented by the literal `w3`. -/
theorem rep_w3L (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    RepT (vars d) J 3 (Pressure.W d (Pressure.beforeFree d 3 (Pressure.shape d 2))) w3L := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hc := fastTC_check
  simp only [fastTCCheck, Bool.and_eq_true] at hc
  exact repT_eqv hI.env.guards (rep_W hI ((rep_fastBF3 h hR hP).mono (by unfold B; norm_num))) hc.1

theorem rep_tcL (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    Rep (vars d) J B (Pressure.axial (Pressure.coeff
      (Pressure.terminal d (Pressure.beforeFree d 3 (Pressure.shape d 2)) 3) (3 - 1 - 1) 1)) tcL := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hBF := rep_fastBF3 h hR hP
  have hW : RepT (vars d) J 3 (Pressure.W d (Pressure.beforeFree d 3 (Pressure.shape d 2))) fastW3 :=
    rep_W hI (hBF.mono (by unfold B; norm_num))
  have hBF4 := hBF.mono (n := B) (m := 3 + 1) (by unfold B; norm_num)
  have hc := fastTC_check
  simp only [fastTCCheck, Bool.and_eq_true] at hc
  exact rep_eqv hI.env.guards (rep_termAt (m := 3) (i := 1) (j := 1) (by norm_num)
    (rep_PuAtOf hI hW hBF4 (i := 1) (j := 2) (by norm_num) 0)
    (rep_PvAtOf hI hW hBF4 (i := 2) (j := 1) (by norm_num) 0) B) hc.2

end Sound

end

end QS.PressureInput
