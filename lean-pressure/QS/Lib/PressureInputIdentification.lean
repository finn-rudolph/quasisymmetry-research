module

public import QS.Lib.PressureInputQ2
public import QS.Lib.PressureInputRow3
public import QS.Data.RowLiftJetC43
public import QS.Lib.PressureQuarticChecks

/-! M205, M213. **The input identification of M201's model** (`QS.PressureRowModel.InputIdentification`), from
the four input rows:

- `Q₂`: `q2_input` (`QS/Lib/PressureInputQ2.lean`), proved;
- `C₃₂`, `Q₃`: `c32_input`, `q3_input` (`QS/Lib/PressureInputRow3.lean`), proved;
- `C₄₃`: `c43_input` below, from M213's `c43_identified` (`QS/Lib/PressureQuarticChecks.lean`): every link is
  proved; four Boolean kernel checks of degree 4 (`a4_check`, `b4_check`, `pu_check`, `pv_check`) are named
  `sorry` lemmas there, open on the workstation for memory, with cluster replays in `lean-pressure/cert/M213/`.

All four hypotheses are only `RegularOn J`, `RatesOn J` and `PilotRegime d`; no row of 19 is assumed.

M213's route for `C₄₃` (`QS/Lib/PressureQuartic*.lean`): the shortcut `5 C₄₃ = [u v³] Pv d F - 4 [v⁴] Pu d F`,
`F = beforeFree d 4 (shape d 3)` (`five_C43`, proved for every `d`), so the terminal polynomial of degree 4 and
the cubic modes it contains are never needed; 44 variables (M201's 39 and `b 4 0`, `b₃₁`, `b₃₃`, `P7`, `T7`), the
sources through degree 4, a pilot instance of degree 4, and the two entries computed modulo `u²`, `u³`. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.PressureRowModel

/-- The input row `C₄₃` in the pilot regime: M213's `c43_identified` (up to its four stage checks, see the module
docstring). -/
theorem c43_input : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l :=
  QS.PressureQuartic.c43_identified

/-- **M201's remaining obligation**, from the four input rows (`C₄₃` up to M213's four stage checks). -/
theorem inputIdentification : InputIdentification := fun d J h hR hP l hl =>
  ⟨q2_input h hR hP l hl, c32_input h hR hP l hl, q3_input h hR hP l hl, c43_input d J h hR hP l hl⟩

/-- M201's physical end-to-end statement with the identification discharged (up to `c43_input`). -/
theorem physical_reduced_identified {D : BoozerDisk} {c : TransportPairs} (h : D.HasPressureRows c)
    (hj : D.profiles.j₂ = 0 ∧ D.profiles.j₄ = 0) :
    (∀ l, inputValue (D.rowData c) QS.RowLift.jet_C_0 l = 0) ∧
      (∀ l, inputValue (D.rowData c) QS.RowLift.jet_M_0 l = 0) ∧
      ∀ l, inputValue (D.rowData c) QS.RowLift.jet_N_0 l = 0 :=
  physical_reduced inputIdentification h hj

end QS.PressureInput
