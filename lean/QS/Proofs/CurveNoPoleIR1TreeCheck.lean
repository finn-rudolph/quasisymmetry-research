module

public import QS.Data.CurveNoPoleIR1Tree

namespace QS.CurveNoPoleIProof

set_option maxRecDepth 32000 in
-- The 204-node certificate includes the full Sylvester and gcd Bezout combinations.
set_option maxHeartbeats 12000000 in
public theorem r1_tree_check : Cert.Branch.check R1Tree.cert = true := by decide +kernel

end QS.CurveNoPoleIProof
