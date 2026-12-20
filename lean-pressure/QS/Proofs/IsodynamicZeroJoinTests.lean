module

public import QS.Defs.IsodynamicTests

/-! Lane M318, B4.4b. The join-specific input of the high-mode estimate at zero pairing,
open as a named lemma. Everything else in B4.4b is reduced to A4 and 34's machinery
(`IsodynamicZeroJoinModes`, `IsodynamicZeroJoinMean`, `IsodynamicCentralOrbit`). -/

public section

namespace QS.IsoZeroJoin

variable {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} {c : ℝ}

/-- **Open: the four tests at zero pairing on an isodynamic join** (M287 §5, accepted in
outline by M287 REVIEW R4c, Z6 ACCEPTED; M181 Theorem 1).
This is 34's `Meridian.High.Join.tests` (`ZeroJoinHighGeometry.lean`) with the angular leaf at
`t₀` replaced by the central orbit and constant strength on the joining leaf:
`J`, `Δ` and `quad` as in 34 (`Basic`, `First`; they never read strength variation);
`obs` by `View.constants` and Z1–Z6 of M287 §5 in place of `Max`, `Inflection` and
`Second.exclude`. The speed `a t₀ ≠ 0` comes from `no_common_zero`. A writer needs 34's
`Join` re-based without `ZeroJoinSetting.leaves` (M287 §1.2 `Join₀`, also needed by M317).
The orbit hypothesis is supplied by `IsoZeroJoin.central_orbit` (proved). -/
theorem zero_tests (core : d.Core) (orb : d.Orbit) (iso : HasConstantStrength d.S d.B)
    (hA : d.A d.t₀ = 0) (hc : d.Center c) (hα : α c = 0) (ha : d.Adapted α U)
    (jets : d.Jets α) : ∀ x ∈ d.S, d.Tests α x := sorry

end QS.IsoZeroJoin
