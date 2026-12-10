module

public import QS.Lib.VelocityTorus

namespace QS.TStar.Grading

public theorem torusComparison0 : torusCompare 0 = true := by decide +kernel

public theorem torusComparison3 : torusCompare 3 = true := by decide +kernel

public theorem torusComparison6 : torusCompare 6 = true := by decide +kernel

end QS.TStar.Grading
