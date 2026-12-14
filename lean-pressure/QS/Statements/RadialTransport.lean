module

public import QS.Defs.DiskTransport

@[expose] public section

namespace QS

/-- [75fd8d98, b29712d1], X162/disk §§1–2, force_free item 3 and X164/REVIEW.
Force gives the mean and two gauges. Any finite homogeneous signal forces
an initial rational plateau with a common clock for all its pairs. -/
def RadialTransport : Prop :=
  ∀ (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) (d : BoozerDisk),
    IsBoozerDisk U B p d →
      d.HasRadialForce ∧
      (∃ (e : BoozerDisk) (V : ℝ → ℝ),
        IsBoozerDisk U B p e ∧ d.IsGaugeChange e V ∧ e.InGauge) ∧
      (d.InGauge → ∃ c : TransportPairs, d.HasRadialSplit c)

end QS
