module

public import QS.Lib.FrenetExpansionRows
public import QS.Data.FrenetW30Expansion

namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

public theorem W30Division : divisionCheck 31 W30Den W30Shift 1 0 Expansion.rel
    (mixedRaw false) expandedW30 W30Cs = true := by decide +kernel

public theorem W30Bound : expandedW30.all (fun t => t.2 < 256^31) = true := by decide +kernel

end QS.TStar.Frenet.Expansion
