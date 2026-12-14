module

public import QS.Defs.PressureArc

@[expose] public section

namespace QS

/-- [b2332274, dca0c785, e775be49, 497c0ed0, f7336e11], X162/proof §§3–4,
X165/REVIEW_1, companion 29. On a smooth connected arc, P6 and the finite
transport conditions force curvature, torsion and tilt to be constant. -/
def PressureP6Rigidity : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J →
    d.RegularOn J → d.CompatibleOn J → Pressure.P6 d J → d.ConstantOn J

end QS
