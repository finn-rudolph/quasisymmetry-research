module

public import QS.Lib.PressureInputPilot
public import QS.Lib.PressureInputEqv
public import QS.Data.PressureInputRow3Data
public import QS.Data.PressureInputRow3DataW
public import QS.Data.PressureInputRow3DataX
public import QS.Data.RowLiftJetC32
public import QS.Data.RowLiftJetQ3
import QS.Lib.CertUnit
import QS.Lib.CertSum

/-! M209 benchmark (not part of the package): **the coarse split of row 3**, M205's literal checkpoints
(`QS/Data/PressureInputRow3Data{,W,X}.lean`) but three heavy kernel checks instead of nine:
`CoarseA` (shape of degree 2 and the three corrections of `beforeFree d 3`), `CoarseB` (`Pu`, `Pv` of
`beforeFree d 3`, sharing `W`), `CoarseC` (`W`, `Pu`, `Pv` of the shape of degree 3). `CoarseFinal` has the two
final comparisons and derives M205's identities from the three checks (`c32_of`, `q3_of`). Each file is
self-contained (the literal names are repeated). Compile from `lean-pressure/` with
`lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false ../swarm/M209/bench/lean/<file>.lean`. -/

namespace QS.PressureInput.M209Coarse

open QS QS.Cert QS.PressureRowModel QS.PressureInput QS.PressureInput.Data

noncomputable section

def x2L : TTab := ⟨some (x2N_N, x2N_T), some (x2L_N, x2L_T), some (x2T_N, x2T_T)⟩
def ttL : OTab := some (tt_N, tt_T)
def aL : OTab := some (a3_N, a3_T)
def bL : OTab := some (b3_N, b3_T)
def bf3T : TTab := ⟨addO x2L.N aL, subO x2L.L bL, subO x2L.T ttL⟩
def pu3L : OTab := some (pu3_N, pu3_T)
def pv3L : OTab := some (pv3_N, pv3_T)
def x3T : TTab := advTOf (pilotIns 3) 3 bf3T (termOf 3 pu3L pv3L 3)
def wxL : TTab := ⟨some (wxN_N, wxN_T), some (wxL_N, wxL_T), some (wxT_N, wxT_T)⟩
def puxL : OTab := some (pux_N, pux_T)
def pvxL : OTab := some (pvx_N, pvx_T)
def term3T : OTab := termOf 3 puxL pvxL 3

/-- Stage A of the coarse split. -/
def checkA : Bool :=
  eqvT (shapeO 3 (pilotIns 3) 2) x2L &&
  eqvO (mulO B (cstO 3 [(1, 0)]) (hcO 3 (eulerO 3 (pilotIns 3) x2L))) ttL &&
  eqvO (mulR B (pilotIns 3).k2i (hcO 3 (longO 3 (pilotIns 3) ⟨x2L.N, x2L.L, subO x2L.T ttL⟩))) aL &&
  eqvO (mulR B (pilotIns 3).k (intVO (Nat.factorial 3)
    (hcO (3 - 1) (jacO (3 - 1) (pilotIns 3) ⟨addO x2L.N aL, x2L.L, subO x2L.T ttL⟩)))) bL

/-- Stage B: `Pu`, `Pv` of `beforeFree d 3` in one evaluation (shared `W`). -/
def checkB : Bool := eqvO (PuO 3 (pilotIns 3) bf3T) pu3L && eqvO (PvO 3 (pilotIns 3) bf3T) pv3L

/-- Stage C: `W`, `Pu`, `Pv` of the shape of degree 3. -/
def checkC : Bool :=
  eqvT (WO 3 (pilotIns 3) x3T) wxL && eqvO (PuOf 3 (pilotIns 3) wxL x3T) puxL &&
  eqvO (PvOf 3 (pilotIns 3) wxL x3T) pvxL

theorem final_ok : (finalCheck 64 64 QS.RowLift.jet_C32_0 24 0 0 2 term3T &&
    finalCheck 64 64 QS.RowLift.jet_Q3_0 24 (256 ^ 2) 2 0 term3T) = true := by
  decide +kernel

section Sound

variable {d : PressureData} {J : Set ℝ}

/-- The terminal table of row 3 from the three coarse checks (the same split lemmas as M205). -/
theorem rep_term3_of (hA : checkA = true) (hB : checkB = true) (hC : checkC = true)
    (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    Rep (vars d) J 3 (Pressure.terminal d (Pressure.shape d 3) 3) term3T := by
  simp only [checkA, checkB, checkC, Bool.and_eq_true] at hA hB hC
  obtain ⟨⟨⟨hx2, htt⟩, ha⟩, hb⟩ := hA
  obtain ⟨hpu, hpv⟩ := hB
  obtain ⟨⟨hwx, hpux⟩, hpvx⟩ := hC
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hG := hI.env.guards
  have hn : 3 + 2 ≤ B := by unfold B; norm_num
  have hX2 : RepT (vars d) J B (Pressure.shape d 2) x2L := repT_eqv hG (rep_shape hI hn 2 (by norm_num)) hx2
  have hBF : RepT (vars d) J B (Pressure.beforeFree d 3 (Pressure.shape d 2)) bf3T :=
    rep_bf_split hI hX2 le_rfl (by norm_num) hn htt ha hb
  have hX3 : RepT (vars d) J B (Pressure.shape d 3) x3T :=
    rep_adv_split hI hBF le_rfl (by norm_num) hn hpu hpv
  exact rep_terminal_splitW hI (hX3.mono (by unfold B; norm_num)) le_rfl (by norm_num) hwx hpux hpvx

theorem c32_of (hA : checkA = true) (hB : checkB = true) (hC : checkC = true)
    (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C32_0 l = 24 * Pressure.C d 3 2 l := by
  intro l hl
  have hg := pilot_guards h hl
  have hc := finalCheck_sound (rep_term3_of hA hB hC h hR hP) (Bool.and_eq_true _ _ ▸ final_ok).1
    (by norm_num) hl hg.1 hg.2
  rw [mono_zero] at hc
  have hv : val (vars d) l QS.RowLift.jet_C32_0 = inputValue d QS.RowLift.jet_C32_0 l := rfl
  rw [← hv, hc]
  unfold Pressure.C Pressure.column Pressure.coeff
  have hk : key 0 2 = Finsupp.single 0 (3 - 1 - 2) + Finsupp.single 1 2 := rfl
  rw [hk]
  push_cast
  ring

theorem q3_of (hA : checkA = true) (hB : checkB = true) (hC : checkC = true)
    (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    ∀ l ∈ J, inputValue d QS.RowLift.jet_Q3_0 l = 12 * Pressure.Q d 3 l := by
  intro l hl
  have hg := pilot_guards h hl
  have hc := finalCheck_sound (rep_term3_of hA hB hC h hR hP) (Bool.and_eq_true _ _ ▸ final_ok).2
    (by norm_num) hl hg.1 hg.2
  rw [mono_unit] at hc
  have hv : val (vars d) l QS.RowLift.jet_Q3_0 = inputValue d QS.RowLift.jet_Q3_0 l := rfl
  rw [← hv, hc]
  unfold Pressure.Q Pressure.C Pressure.column Pressure.coeff
  have hn : vars d 2 l = d.profiles.n := rfl
  have hk : key 2 0 = Finsupp.single 0 (3 - 1 - 0) + Finsupp.single 1 0 := rfl
  rw [hn, hk]
  push_cast
  ring

end Sound

end

end QS.PressureInput.M209Coarse
