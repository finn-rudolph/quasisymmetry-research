module

import QS.Lib.ClockQuadraticExample

open QS.ClockQuadraticExample QS.PressureInput

-- The two reciprocal and conic reductions are separate. A nonzero
-- coefficient of a single z is untouched by the energy relation.
example : lowerTerm 1 (256^6) = [(1, 256^6)] := by decide +kernel
example : lowerTerm 1 (256^6 + 256^6) = energy := by decide +kernel
example : lowerTerm 1 (254 + 256^6 + 256^6) = [(1, 254 + 256^6 + 256^6)] := by
  decide +kernel
example : columns 2 none = false := by decide +kernel
example : columns 2 (some (0, [])) = false := by decide +kernel
example : zeroRow [(-2, 0), (1, 256^2 + 256^3)] = false := by decide +kernel
example : zeroRow [(1, 256^6)] = false := by decide +kernel
-- Smallest complete stage of the production identity.
example : columns 2 (terminalO 2 inputs second 2) = true := by decide +kernel
