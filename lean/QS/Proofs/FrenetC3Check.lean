module

public import QS.Lib.FrenetExpansionRows
public import QS.Data.FrenetC3Expansion

namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

public theorem C3Division : divisionCheck 31 C3Den C3Shift 1 0 Expansion.rel
    JetRows.C3 expandedC3 C3Cs = true := by decide +kernel

public theorem C3Bound : expandedC3.all (fun t => t.2 < 256^31) = true := by decide +kernel

end QS.TStar.Frenet.Expansion
