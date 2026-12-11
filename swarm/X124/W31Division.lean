module

public import QS.Lib.FrenetExpansionRows
public import QS.Data.FrenetW31Expansion

namespace QS.TStar.Frenet.Expansion
open Cert Cert.ChartRowCert

public theorem W31DivisionReplay : divisionCheck 31 W31Den W31Shift 1 0 Expansion.rel
    (mixedRaw true) expandedW31 W31Cs = true := by decide +kernel

end QS.TStar.Frenet.Expansion
