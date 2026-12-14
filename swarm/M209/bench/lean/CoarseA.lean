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

theorem checkA_ok : checkA = true := by decide +kernel

end

end QS.PressureInput.M209Coarse
