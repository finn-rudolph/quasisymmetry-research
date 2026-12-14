module

public import QS.Defs.PressureArc

@[expose] public section

namespace QS

/-- [b2332274, 121e6f10], X85 constant_curvature, X151 Q, R, closed and REVIEW §§5–6.
With particular degrees one to three, P6 forces constant curvature, torsion
and tilt and eliminates both transported quartic pairs, even with free shear. -/
def QuarticRigidity : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.ParticularThrough J 3 → Pressure.P6 d J →
    d.ConstantOn J ∧ d.modes.AbsentOn J 4 2 ∧ d.modes.AbsentOn J 4 4

end QS
