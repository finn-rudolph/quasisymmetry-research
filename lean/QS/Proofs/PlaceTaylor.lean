module

public import QS.Statements.PlaceTaylor
import QS.Lib.IntegralDerivationTaylor

public theorem QS.PlaceTaylor.proof : QS.PlaceTaylor := by
  intro _ _ _ _ F _ _ _ _ _ D _ ν hp hr
  exact TStar.integral_taylor F D hp hr.1
