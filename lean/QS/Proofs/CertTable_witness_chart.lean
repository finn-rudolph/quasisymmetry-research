module

public import QS.Statements.CertTable_witness_chart
import QS.Lib.CertChart

namespace QS

open Cert

public theorem CertTable_witness_chart.proof : CertTable_witness_chart :=
  fun k => ⟨chart_pos k, chart_neg k⟩

end QS
