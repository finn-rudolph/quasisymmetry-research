module

public import QS.Lib.FrenetExpansionRows
public import QS.Data.FrenetW11Expansion

namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

public theorem W11Division : divisionCheck 31 W11Den W11Shift 1 0 Expansion.rel
    JetRows.W11 expandedW11 W11Cs = true := by decide +kernel

public theorem W11Bound : expandedW11.all (fun t => t.2 < 256^31) = true := by decide +kernel

end QS.TStar.Frenet.Expansion
