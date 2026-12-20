module

public import QS.Defs.IsodynamicTests

/-! Lane M318, B4.4b. The two join-specific inputs of the high-mode estimate at zero pairing,
open as named lemmas. Everything else in B4.4b is reduced to A4 and 34's machinery
(`IsodynamicZeroJoinModes`, `IsodynamicZeroJoinMean`). -/

public section

namespace QS.IsoZeroJoin

variable {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} {c : ℝ}

/-- **Open: the central orbit at zero pairing** (M287 A1, X318 result, note 1 for writers).
The joining leaf has a joint chart `Y` (`HasIsodynamicJoin.chart`). Solve its two constant
Boozer rows for the real vector `k` with row values `A t₀ = 0`, `a t₀`
(`JointBoozerChange.chart_det_ne_zero`, `chart_fderiv`); `a t₀ ≠ 0` by `no_common_zero`.
The decomposition and `B ≠ 0` give `DY(u) k = K(Y u)`. The path `Y(u + v k)` and the action
orbit solve the same ODE, so they agree. Period `2π` and `fibers` make `k` integral, and
freeness excludes a common factor. 34 reads this orbit in `lines_return`
(`ZeroJoinHighPath.lean:91`) through `HasAngularLeaves` and `act.orbit`. -/
theorem central_orbit (ok : d.Valid) (hA : d.A d.t₀ = 0) : d.Orbit := sorry

/-- **Open: the four tests at zero pairing on an isodynamic join** (M287 §5, accepted in
outline by M287 REVIEW R4c, Z6 ACCEPTED; M181 Theorem 1).
This is 34's `Meridian.High.Join.tests` (`ZeroJoinHighGeometry.lean`) with the angular leaf at
`t₀` replaced by the central orbit and constant strength on the joining leaf:
`J`, `Δ` and `quad` as in 34 (`Basic`, `First`; they never read strength variation);
`obs` by `View.constants` and Z1–Z6 of M287 §5 in place of `Max`, `Inflection` and
`Second.exclude`. The speed `a t₀ ≠ 0` comes from `no_common_zero`. A writer needs 34's
`Join` re-based without `ZeroJoinSetting.leaves` (M287 §1.2 `Join₀`, also needed by M317). -/
theorem zero_tests (core : d.Core) (orb : d.Orbit) (iso : HasConstantStrength d.S d.B)
    (hA : d.A d.t₀ = 0) (hc : d.Center c) (hα : α c = 0) (ha : d.Adapted α U)
    (jets : d.Jets α) : ∀ x ∈ d.S, d.Tests α x := sorry

end QS.IsoZeroJoin
