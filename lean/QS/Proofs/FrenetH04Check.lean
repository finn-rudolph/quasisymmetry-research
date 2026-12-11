module

public import QS.Data.JetRowsH04
public import QS.Lib.FrenetExpansionRows
public import QS.Data.FrenetH04Expansion

namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

public theorem H04Division : divisionCheck 31 H04Den H04Shift 1 0 Expansion.rel
    JetRows.H04 expandedH04 H04Cs = true := by decide +kernel

public theorem H04Bound : expandedH04.all (fun t => t.2 < 256^31) = true := by decide +kernel

end QS.TStar.Frenet.Expansion
