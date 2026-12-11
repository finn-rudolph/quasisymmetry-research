module

public import QS.Lib.FrenetExpansionRows
public import QS.Data.FrenetW31Expansion

namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

public theorem W31Division : divisionCheck 31 W31Den W31Shift 1 0 Expansion.rel
    (mixedRaw true) expandedW31 W31Cs = true := by decide +kernel

public theorem W31Bound : expandedW31.all (fun t => t.2 < 256^31) = true := by decide +kernel

end QS.TStar.Frenet.Expansion
