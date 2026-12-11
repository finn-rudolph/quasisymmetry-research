module

public import QS.Lib.FrenetExpansionRows
public import QS.Data.FrenetH03Expansion

namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

public theorem H03Division : divisionCheck 31 H03Den H03Shift 1 0 Expansion.rel
    JetRows.H03 expandedH03 H03Cs = true := by decide +kernel

public theorem H03Bound : expandedH03.all (fun t => t.2 < 256^31) = true := by decide +kernel

end QS.TStar.Frenet.Expansion
