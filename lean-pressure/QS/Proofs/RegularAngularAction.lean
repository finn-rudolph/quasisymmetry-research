module

public import QS.Statements.RegularAngularAction
import QS.Proofs.JointBoozerAtlas
import QS.Proofs.RegularActionMain

/-! Lane M202. Companion 02 (`statements/RegularAngularAction.md`) from companion 01.

The construction and all conditions are in the `RegularAction*` modules; see
`QS.RegularAction.exists_action` (`RegularActionMain`) for the assembly and
`QS.RegularAction.IsRegularAngularAction.reverse` (`RegularActionReverse`) for the reversal clause.
01 enters only through its frozen statement `QS.JointBoozerAtlas`, via `QS.JointBoozerAtlas.proof`. -/

public theorem QS.RegularAngularAction.proof : QS.RegularAngularAction :=
  QS.RegularAction.regularAngularAction_of_atlas QS.JointBoozerAtlas.proof
