module

public import QS.Lib.PressureQuarticFinal
public import QS.Lib.PressureQuarticStageA
public import QS.Lib.PressureQuarticStageB
public import QS.Lib.PressureQuarticStagePu
public import QS.Lib.PressureQuarticStagePv

/-! M213. **The input row `C₄₃` from the five checks of degree 4.**

`c43_identified` is `QS.PressureInput.c43_input`'s statement, from `c43_of_checksU` (every link proved) and five
Boolean kernel computations on the literal tables of `PressureQuarticTables`:

- `c43_final` (`PressureQuarticFinal`): proved by `decide +kernel` (8 s, 2.3 GB with the import);
- `a4_check`, `b4_check`, `pu_check`, `pv_check` (`PressureQuarticStage{A,B,Pu,Pv}`, one per module): named lemmas
  with the exact Boolean statement, **open on the workstation** (`sorry`). Each is one `decide +kernel` evaluation
  of the frozen operations at degree 4. On the workstation's 4 GB the evaluations of `a4_check` and `pu_check` were
  killed for memory after 57 s and 52 s (the import alone takes 3.2 GB; `swarm/M213/NOTES.md`). Their replays are
  `lean-pressure/cert/M213/Stage*.lean` (cluster request `stages`, `swarm/M213/cluster/README.md`), which prove
  exactly these statements by `decide +kernel` with `maxRecDepth` raised (the default 512 stops the evaluation).
  `swarm/M213/cluster/proofs.patch` puts these proofs in place of the `sorry`s.

The mirror `lean-pressure/gen/pressure_quartic_tables.py --check` evaluates the same stages in Python and confirms
that all four hold (and that corrupted inputs break the final identity). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureRowModel QS.PressureInput

noncomputable section

/-- **The input row `C₄₃`** (the statement of `QS.PressureInput.c43_input`), up to the four stage checks. -/
theorem c43_identified : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := fun _ _ h hR hP =>
  c43_of_checksU h hR hP a4_check b4_check pu_check pv_check c43_final

end

end QS.PressureQuartic
