module

public import QS.Lib.PressureQuarticKeySound
public import QS.Lib.PressureQuarticKeyXN
public import QS.Lib.PressureQuarticKeyXL
public import QS.Lib.PressureQuarticKeyXT
public import QS.Lib.PressureQuarticKeyPN
public import QS.Lib.PressureQuarticKeyPL
public import QS.Lib.PressureQuarticKeyPT
public import QS.Lib.PressureQuarticKeyA
public import QS.Lib.PressureQuarticKeyM
public import QS.Lib.PressureQuarticKeyB
public import QS.Lib.PressureQuarticKeyWN
public import QS.Lib.PressureQuarticKeyWL
public import QS.Lib.PressureQuarticFinal
public import QS.Lib.PressureQuarticStagePuN
public import QS.Lib.PressureQuarticStagePuL
public import QS.Lib.PressureQuarticStagePuT
public import QS.Lib.PressureQuarticStagePuD
public import QS.Lib.PressureQuarticStagePvN
public import QS.Lib.PressureQuarticStagePvL
public import QS.Lib.PressureQuarticStagePvT
public import QS.Lib.PressureQuarticStagePvD
import Mathlib.Tactic.IntervalCases

/-! M220. **The input row `C₄₃` from the keyed checks of degree 4.**

`c43_identified_keys` is `QS.PressureInput.c43_input`'s statement (and M213's `c43_identified`'s), from
`c43_of_keys` (`PressureQuarticKeySound`, every link proved) and Boolean kernel computations, each by
`decide +kernel` in its own declaration:

- the keyed checks of M220 (`PressureQuarticKey{XN,XL,XT,PN,PL,PT,A,M,B,WN,WL}`, at most 3.3 GB per module on the
  workstation), which replace M213's four whole-table checks `a4_check`, `b4_check`, `pvWN_check`, `pvWL_check`
  (21-29 GB each); their modules `PressureQuarticStage{A,B,PvWN,PvWL}` and M213's assembly `PressureQuarticChecks`
  are no longer in `QS/` (cluster replays: `cert/M213/Stage*.lean`, and M213's whole route with `c43_identified`
  in `cert/M220/RouteM213.lean`);
- M213's eleven other checks, unchanged and on the same literals `a4L`, `b4L`, `wvNL`, `wvLL`: the pieces
  `pu{N,L,T,D}_check`, `pv{N,L,T,D}_check` (`PressureQuarticStagePu*`, `…StagePv{N,L,T,D}`), `puSum_check`,
  `pvSum_check` and `c43_final` (`PressureQuarticFinal`). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureRowModel QS.PressureInput

noncomputable section

theorem xl_checks : ∀ c, c ≤ 2 → keyChk (comp (XlL 4 quarticIns Yt) c) (comp xlYT c) (keysU 3 4) = true := by
  intro c hc
  interval_cases c
  exacts [xlN_check, xlL_check, xlT_check]

theorem pa_checks : ∀ c i, c ≤ 2 → i ≤ 3 → eqvO (paExpr c i) (paL c i) = true := by
  intro c i hc hi
  interval_cases c <;> interval_cases i
  exacts [paN0_check, paN1_check, paN2_check, paN3_check, paL0_check, paL1_check, paL2_check, paL3_check,
    paT0_check, paT1_check, paT2_check, paT3_check]

theorem aKey_checks : ∀ i, i ≤ 3 → eqvO (aKey i) (coeffO i (4 - i) a4L) = true := by
  intro i hi
  interval_cases i
  exacts [aKey0_check, aKey1_check, aKey2_check, aKey3_check]

theorem mn_checks : ∀ c, c ≤ 2 → keyChk (minorK c) (mnL c) (keysU 2 3) = true := by
  intro c hc
  interval_cases c
  exacts [mn0_check, mn1_check, mn2_check]

theorem bKey_checks : ∀ i, i ≤ 2 → eqvO (bKey i) (coeffO i (4 - i) b4L) = true := by
  intro i hi
  interval_cases i
  exacts [bKey0_check, bKey1_check, bKey2_check]

/-- **The input row `C₄₃`** (the statement of `QS.PressureInput.c43_input`), by the keyed route. -/
theorem c43_identified_keys : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := fun _ _ h hR hP =>
  c43_of_keys h hR hP xl_checks pa_checks aKey_checks aEmpty_check mn_checks bKey_checks bEmpty_check wN_check
    wL_check puN_check puL_check puT_check puD_check puSum_check pvN_check pvL_check pvT_check pvD_check pvSum_check
    c43_final

end

end QS.PressureQuartic
