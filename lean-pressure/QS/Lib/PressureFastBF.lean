module

public import QS.Lib.PressureFastKey
public import QS.Lib.PressureInputRow3X2
-- Build order only (nothing of it is used): `lake build` runs two modules side by side under a 5 GB share, and
-- `PressureFastTC` (3.2 GB anonymous) next to M205's `PressureInputRow3PU` (3.9 GB) would exceed it. This import
-- makes the fast chain start after M205's. Drop it if M205's row-3 stages are removed.
import QS.Lib.PressureInputRow3

/-! M209. Row 3, the three corrections of `beforeFree d 3` in **one** kernel check (M205: three modules
`PressureInputRow3{EU,LO,BF}`), against M205's literals `tt`, `a3`, `b3`
(`QS/Data/PressureInputRow3Data.lean`). The Euler correction comes from `Pu`, `Pv` of the shape of degree 2
through degree 2 only (`eulerLowO`; M205 computes them through degree 3 and discards the cubic part). The shape
of degree 2 is M205's checked literal `x2L` (`PressureInputRow3X2`). -/

@[expose] public section

namespace QS.PressureInput

open QS QS.Cert QS.PressureRowModel QS.PressureInput.Data

noncomputable section

def fastTT : OTab := some (tt_N, tt_T)

def fastA : OTab := some (a3_N, a3_T)

def fastB : OTab := some (b3_N, b3_T)

/-- `beforeFree d 3` of the shape of degree 2 (the same table as M205's `bf3T`). -/
def fastBF3 : TTab := ⟨addO x2L.N fastA, subO x2L.L fastB, subO x2L.T fastTT⟩

/-- The three corrections of `beforeFree d 3`, one evaluation. -/
def fastBFCheck : Bool :=
  eqvO (mulO B (cstO 3 [(1, 0)]) (hcO 3 (eulerLowO 2 (pilotIns 3) x2L))) fastTT &&
  eqvO (mulR B (pilotIns 3).k2i (hcO 3 (longO 3 (pilotIns 3) ⟨x2L.N, x2L.L, subO x2L.T fastTT⟩))) fastA &&
  eqvO (mulR B (pilotIns 3).k (intVO (Nat.factorial 3)
    (hcO (3 - 1) (jacO (3 - 1) (pilotIns 3) ⟨addO x2L.N fastA, x2L.L, subO x2L.T fastTT⟩)))) fastB

theorem fastBF_check : fastBFCheck = true := by decide +kernel

section Sound

variable {d : PressureData} {J : Set ℝ}

theorem rep_fastBF3 (h : d.RegularOn J) (hR : d.RatesOn J) (hP : PilotRegime d) :
    RepT (vars d) J B (Pressure.beforeFree d 3 (Pressure.shape d 2)) fastBF3 := by
  have hI := pilotIns_ok h hR hP (n := 3) (by norm_num) (by norm_num)
  have hG := hI.env.guards
  have hn : 3 + 2 ≤ B := by unfold B; norm_num
  have hX2 : RepT (vars d) J B (Pressure.shape d 2) x2L :=
    repT_eqv hG (rep_shape hI hn 2 (by norm_num)) x2_check
  have hc := fastBF_check
  simp only [fastBFCheck, Bool.and_eq_true] at hc
  obtain ⟨⟨htt, ha⟩, hb⟩ := hc
  exact rep_bf_splitE hI hX2 le_rfl (by norm_num) hn
    (rep_eulerLow (hI.mono (k := 2) (by norm_num) (by norm_num)) (hX2.mono (by unfold B; norm_num)))
    htt ha hb

end Sound

end

end QS.PressureInput
