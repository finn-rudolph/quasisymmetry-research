module

public import QS.Lib.PressureQuarticFinal
public import QS.Lib.PressureQuarticStageA
public import QS.Lib.PressureQuarticStageB
public import QS.Lib.PressureQuarticStagePuN
public import QS.Lib.PressureQuarticStagePuL
public import QS.Lib.PressureQuarticStagePuT
public import QS.Lib.PressureQuarticStagePuD
public import QS.Lib.PressureQuarticStagePvWN
public import QS.Lib.PressureQuarticStagePvWL
public import QS.Lib.PressureQuarticStagePvN
public import QS.Lib.PressureQuarticStagePvL
public import QS.Lib.PressureQuarticStagePvT
public import QS.Lib.PressureQuarticStagePvD

/-! M213. **The input row `C₄₃` from the checks of degree 4.**

`c43_identified` is `QS.PressureInput.c43_input`'s statement, from `c43_of_checksS` (every link proved) and
Boolean kernel computations on the literal tables of `PressureQuarticTables`:

- `c43_final`, `puSum_check`, `pvSum_check` (`PressureQuarticFinal`) and the eight pieces of the two entries
  `[v⁴] Pu d F`, `[u v³] Pv d F` (`PressureQuarticStagePu{N,L,T,D}`, `…StagePv{N,L,T,D}`), one per module: proved
  by `decide +kernel`, each within the workstation's 4 GB (7-44 s each);
- `a4_check`, `b4_check` (`PressureQuarticStage{A,B}`) and the two components of `W d F` modulo `u²` that the
  pieces `pvN_check`, `pvL_check` use (`pvWN_check`, `pvWL_check`, `PressureQuarticStagePvW{N,L}`): named lemmas
  with the exact Boolean statement, **open on the workstation** (`sorry`): one `decide +kernel` evaluation each,
  killed for memory at 4 GB (the import alone takes 2.3-3.2 GB). Their replays are
  `lean-pressure/cert/M213/Stage{A,B,PvWN,PvWL}.lean` (cluster requests `stages`, `full_check`,
  `swarm/M213/cluster/README.md`), which prove exactly these statements by `decide +kernel` with `maxRecDepth`
  raised; `swarm/M213/cluster/proofs.patch` puts these proofs in place of the `sorry`s.

The mirror `lean-pressure/gen/pressure_quartic_tables.py --check` evaluates the same stages in Python and confirms
that they hold (and that corrupted inputs break the final identity). -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureRowModel QS.PressureInput

noncomputable section

/-- **The input row `C₄₃`** (the statement of `QS.PressureInput.c43_input`), up to `a4_check`, `b4_check`,
`pvWN_check`, `pvWL_check`. -/
theorem c43_identified : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := fun _ _ h hR hP =>
  c43_of_checksS h hR hP a4_check b4_check puN_check puL_check puT_check puD_check puSum_check pvWN_check
    pvN_check pvWL_check pvL_check pvT_check pvD_check pvSum_check c43_final

end

end QS.PressureQuartic
