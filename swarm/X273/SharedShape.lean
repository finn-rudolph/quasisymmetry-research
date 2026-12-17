module
import QS.Lib.ClockProfileReuse

open QS.ClockProfile
open QS.ClockProfile.Kind

#print axioms row_eq_cached
#print axioms Agrees.checked
#print axioms Agrees.apply_both

example (s : Kind) (h : @decide s.Agrees s.agreesTest = true) : s.Agrees :=
  @of_decide_eq_true _ s.agreesTest h

example (s : Kind) (h : @decide s.Cached s.cachedTest = true) : s.Cached :=
  @of_decide_eq_true _ s.cachedTest h

example (ha : fast.Agrees) (hc : fast.Cached)
    (hp : fast.row = fast.cachedRow → fast.Projection)
    {g D W E F R c : ℂ} (hg : QS.ClockCurve.Curve.fastEq g = 0)
    (h : QS.ClockCurve.Curve.Mixed.Jet.Eight
      (QS.ClockCurve.Curve.Mixed.Jet.fast g D W E F c) R) : False :=
  fast_exclusion (ha.checked hc) (hp (row_eq_cached ha.2.2)) hg h

example (ha : linear.Agrees) (hc : linear.Cached)
    (hp : linear.row = linear.cachedRow → linear.Projection)
    {g D W E F R c : ℂ} (hg : QS.ClockCurve.Curve.linearEq g = 0)
    (h : QS.ClockCurve.Curve.Mixed.Jet.Eight
      (QS.ClockCurve.Curve.Mixed.Jet.linear g D W E F c) R) : False :=
  linear_exclusion (ha.checked hc) (hp (row_eq_cached ha.2.2)) hg h
