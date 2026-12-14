module

public import QS.Lib.PressureInputQ2
public import QS.Lib.PressureInputRow3
public import QS.Data.RowLiftJetC43
public import QS.Lib.PressureQuarticKeyChecks

/-! M205, M213, M220. **The input identification of M201's model** (`QS.PressureRowModel.InputIdentification`), from
the four input rows:

- `Q₂`: `q2_input` (`QS/Lib/PressureInputQ2.lean`), proved;
- `C₃₂`, `Q₃`: `c32_input`, `q3_input` (`QS/Lib/PressureInputRow3.lean`), proved;
- `C₄₃`: `c43_input` below, from M220's `c43_identified_keys` (`QS/Lib/PressureQuarticKeyChecks.lean`), proved: every
  link, and Boolean kernel checks of degree 4 on literal tables, each module within 3.3 GB on the workstation. M220's
  keyed checks replace M213's four whole-table checks `a4_check`, `b4_check`, `pvWN_check`, `pvWL_check` (21-29 GB
  each, cluster only), whose modules are no longer in `QS/`; M213's route stays available as the cluster replays
  `cert/M213/Stage{A,B,PvWN,PvWL}.lean` and `cert/M220/RouteM213.lean` (`swarm/M220/result.md`).

All four hypotheses are only `RegularOn J`, `RatesOn J` and `PilotRegime d`; no row of 19 is assumed.

M213's route for `C₄₃` (`QS/Lib/PressureQuartic*.lean`): the shortcut `5 C₄₃ = [u v³] Pv d F - 4 [v⁴] Pu d F`,
`F = beforeFree d 4 (shape d 3)` (`five_C43`, proved for every `d`), so the terminal polynomial of degree 4 and
the cubic modes it contains are never needed; 44 variables (M201's 39 and `b 4 0`, `b₃₁`, `b₃₃`, `P7`, `T7`), the
sources through degree 4, a pilot instance of degree 4, and the two entries computed modulo `u²`, `u³`. M220 checks
the corrections `a4`, `b4` of `F` modulo `u⁴`, `u³` and `W d F` modulo `u²` one coefficient at a time. -/

@[expose] public section

namespace QS.PressureInput

open QS QS.PressureRowModel

/-- The input row `C₄₃` in the pilot regime: M220's `c43_identified_keys` (see the module docstring). -/
theorem c43_input : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l :=
  QS.PressureQuartic.c43_identified_keys

/-- **M201's remaining obligation**, from the four input rows. -/
theorem inputIdentification : InputIdentification := fun d J h hR hP l hl =>
  ⟨q2_input h hR hP l hl, c32_input h hR hP l hl, q3_input h hR hP l hl, c43_input d J h hR hP l hl⟩

/-- M201's physical end-to-end statement with the identification discharged. -/
theorem physical_reduced_identified {D : BoozerDisk} {c : TransportPairs} (h : D.HasPressureRows c)
    (hj : D.profiles.j₂ = 0 ∧ D.profiles.j₄ = 0) :
    (∀ l, inputValue (D.rowData c) QS.RowLift.jet_C_0 l = 0) ∧
      (∀ l, inputValue (D.rowData c) QS.RowLift.jet_M_0 l = 0) ∧
      ∀ l, inputValue (D.rowData c) QS.RowLift.jet_N_0 l = 0 :=
  physical_reduced inputIdentification h hj

end QS.PressureInput
