module

public import QS.Lib.AlgLargeTiltFrame
import QS.Lib.LargeTiltSeriesClassify
import QS.Data.LargeTiltSeries

/-!
Large tilt at the origin for 13 and 20. Both chart applications use
this same theorem over arbitrary extension fields of ℂ.
-/

namespace QS.LargeTilt

/-- X153 H on an Euler arc. The checked pressure equations through index
22 determine all resonant slots. Their model arcs are unique to every
order. See gen/large_tilt_series.py for the integer multipliers. -/
public theorem classification : Classification :=
  Series.classification_of Series.Data.verified Series.Data.tests

end QS.LargeTilt
