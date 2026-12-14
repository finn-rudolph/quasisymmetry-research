module

public import QS.Lib.PressureQuarticTables

/-! M213. One kernel check per module (pvWL_check): the component `L` of `W d F` modulo `u²` (`wPv`), recomputed
from the frozen operations and compared with the literal table `wvLL` (`QS/Data/PressureQuarticDataWvL.lean`),
which the piece `pvL_check` uses. **Open on the workstation** (named `sorry`): the `decide +kernel` evaluation was
killed at the 4 GB cap after about 50 s (almost all of it is `Xl` of `F` modulo `u²`: 9.3k terms from 3k); the
same component evaluated alone (without the comparison) peaked at 3.84 GB. The cluster replay
`lean-pressure/cert/M213/StagePvWL.lean` proves exactly this statement by `decide +kernel` (`maxRecDepth`
raised); `swarm/M213/cluster/proofs.patch` puts that proof here. -/

@[expose] public section

namespace QS.PressureQuartic

open QS QS.Cert QS.PressureInput

noncomputable section

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- **(open: kernel evaluation above 4 GB).** The component `L` of `W d F` modulo `u²` agrees with the literal
table. Replay: `lean-pressure/cert/M213/StagePvWL.lean`. -/
theorem pvWL_check : eqvO (comp (wPv a4L b4L) 1) wvLL = true := by decide +kernel

end

end QS.PressureQuartic
