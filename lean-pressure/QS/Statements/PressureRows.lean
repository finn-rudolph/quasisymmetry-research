module

public import QS.Defs.PhysicalPressureRows

@[expose] public section

namespace QS

/-- [b29712d1], X162/disk §3, cartesian.py and terminal.py, X152/REVIEW
and X28 H0–H6. A gauged equilibrium disk gives Riccati and all ten
level-six rows. On smooth inputs the newest pairs give the stated increments. -/
def PressureRows : Prop :=
  (∀ (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) (d : BoozerDisk),
    IsBoozerDisk U B p d → d.InGauge →
      ∃ c : TransportPairs, d.HasRadialSplit c ∧ d.HasPressureRows c) ∧
  (∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → Pressure.HasIncrementsOn d J)

end QS
