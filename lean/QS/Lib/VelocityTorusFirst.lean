module

public import QS.Lib.VelocityTorus

namespace QS.TStar.Grading

public theorem torusComparison1 : torusCompare 1 = true := by decide +kernel

public theorem torusComparison4 : torusCompare 4 = true := by decide +kernel

public theorem torusComparison7 : torusCompare 7 = true := by decide +kernel

end QS.TStar.Grading
