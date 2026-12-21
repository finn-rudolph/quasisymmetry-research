module

public import QS.Proofs.DefiniteCircleAssembly
public import QS.Statements.PressureP6Rigidity
import QS.Proofs.ClosedFrenetCircle
import QS.Proofs.DefiniteBoozerDisk
import QS.Proofs.RadialTransport
import QS.Proofs.PressureRows
import QS.Proofs.PressureP6Rigidity

namespace QS

/-- Until retirement of 29, use its conclusion on the whole real axis. -/
public theorem DefiniteCircle.proof : DefiniteCircle :=
  DefiniteCircle.of_physical_rows ClosedFrenetCircle.proof DefiniteBoozerDisk.proof
    RadialTransport.proof PressureRows.proof fun d reg compat h6 =>
      PressureP6Rigidity.proof d Set.univ Set.univ_nonempty isPreconnected_univ reg compat h6

end QS
