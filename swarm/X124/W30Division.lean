module

import QS.Lib.FrenetExpansionRows
import QS.Data.FrenetW30Expansion

namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

-- The only open numerical identity used by RegularSlope.
-- This module imports only the checker and data and can be run on its own.
theorem W30DivisionReplay : divisionCheck 31 W30Den W30Shift 1 0 Expansion.rel
    (mixedRaw false) expandedW30 W30Cs = true := by decide +kernel

end QS.TStar.Frenet.Expansion
