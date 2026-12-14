module

public import QS.Lib.PressureQuarticFinal

/-! M213. **The four stage checks of degree 4 and the input row `C₄₃`.**

`c43_identified` is `QS.PressureInput.c43_input`'s statement, from `c43_of_checksU` (every link proved) and five
Boolean kernel computations on the literal tables of `PressureQuarticTables`:

- `c43_final` (`PressureQuarticFinal`): proved by `decide +kernel` (about 30 s);
- `a4_check`, `b4_check`, `pu_check`, `pv_check` below: named lemmas with the exact Boolean statement, **open on the
  workstation** (`sorry`). Each is one `decide +kernel` evaluation of the frozen operations at degree 4; on the
  workstation's 4 GB the evaluation of `a4_check` was killed for memory after 57 s (`swarm/M213/NOTES.md`). Their
  replays are `lean-pressure/cert/M213/Stage*.lean` (cluster request `stages`, `swarm/M213/cluster/README.md`),
  which prove exactly these statements by `decide +kernel` (with `maxRecDepth` raised: the default 512 stops the
  evaluation). Once a replay passes, the `sorry` here becomes `by decide +kernel` with the same option.

The mirror `lean-pressure/gen/pressure_quartic_tables.py --check` evaluates the same stages in Python and confirms
that all four hold (and that corrupted inputs break the final identity). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureRowModel QS.PressureInput

noncomputable section

/-- **Stage `a4` (open: kernel evaluation above 4 GB).** The longitudinal correction of
`beforeFree d 4 (shape d 3)` recomputed from the frozen operations agrees with the literal `a4L`.
Replay: `lean-pressure/cert/M213/StageA.lean`. -/
theorem a4_check : eqvO aStage a4L = true := sorry

/-- **Stage `b4` (open: kernel evaluation above 4 GB).** The Jacobian correction, given `a4L`.
Replay: `lean-pressure/cert/M213/StageB.lean`. -/
theorem b4_check : eqvO (bStage a4L) b4L = true := sorry

/-- **Stage `pu04` (open).** `[v⁴] Pu d F` from `F` modulo `u²`. Replay: `lean-pressure/cert/M213/StagePu.lean`. -/
theorem pu_check : eqvO (puStage a4L b4L) pu04L = true := sorry

/-- **Stage `pv13` (open).** `[u v³] Pv d F` from `F` modulo `u³`. Replay: `lean-pressure/cert/M213/StagePv.lean`. -/
theorem pv_check : eqvO (pvStage a4L b4L) pv13L = true := sorry

/-- **The input row `C₄₃`** (the statement of `QS.PressureInput.c43_input`), up to the four stage checks. -/
theorem c43_identified : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := fun _ _ h hR hP =>
  c43_of_checksU h hR hP a4_check b4_check pu_check pv_check c43_final

end

end QS.PressureQuartic
