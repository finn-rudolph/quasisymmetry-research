module

public import QS.Defs.DiskTransport

/-! Lane M254. The change of gauge of companion 18: `θ̃ = θ + c q`, `l̃ = l + V(ψ)` with
`c = -c03` and `V' = (⟨β⟩ - 2 c I)/G`, on a possibly smaller disk. -/

namespace QS
namespace DiskRadial

open BoozerDisk Real Set
open scoped ContDiff

/-- **Open (X162/disk §1, gauge paragraph).** -/
public theorem gauge_step {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}
    (hd : IsBoozerDisk U B p d) (hF : d.HasRadialForce) :
    ∃ (e : BoozerDisk) (V : ℝ → ℝ), IsBoozerDisk U B p e ∧ d.IsGaugeChange e V ∧ e.InGauge :=
  sorry

end DiskRadial
end QS
