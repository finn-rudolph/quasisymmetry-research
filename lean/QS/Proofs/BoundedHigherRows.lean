module

public import QS.Proofs.BoundedCoordinates

namespace QS.TStar.Bounded

public theorem ordinary_four_radial : checkOrdinary .radial 4 = true := by decide +kernel
public theorem ordinary_four_trace : checkOrdinary .trace 4 = true := by decide +kernel
public theorem ordinary_four_cubic : checkOrdinary .cubic 4 = true := by decide +kernel
public theorem ordinary_four_mixed : checkOrdinary .mixed 4 = true := by decide +kernel
public theorem ordinary_two_quartic : checkOrdinary .quartic 2 = true := by decide +kernel

end QS.TStar.Bounded
