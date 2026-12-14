module

public import QS.Statements.ZeroPairingJoin
import QS.Proofs.ZeroJoinLeaves
import QS.Proofs.ZeroJoinLocal
import Mathlib.Order.Interval.Set.OrdConnected
import Mathlib.Topology.MetricSpace.Pseudo.Real

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). Assembly of the frozen theorem.

`zeroJoin_local` gives `K = R` on an open set `W` around the joining leaf (X155/continuation
§§1–4; open: `zeroJoin_orbit_comparison`, `zeroJoin_fixed_mode`, `zeroJoin_high_modes`). Leaf continuity
(`leaves_subset_of_open`, proved from compact connected regular levels) puts every full leaf
with label near `t₀` inside `W`. A symmetric interval around `t₀` inside `D` is the collar. -/

namespace QS

/-- The collar from a neighbourhood: if `K = R` on an open set containing the joining leaf,
then on all full leaves of a two-sided open interval around `t₀` inside `D`. -/
theorem collar_of_open {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (band : IsRegularBand V B p s I) {K : E3 → E3} {o e : E3} {D : Set ℝ}
    (hD : IsBandInterval I D) {t₀ : ℝ} (ht₀ : t₀ ∈ D) {W : Set E3} (hW : IsOpen W)
    (hSW : leaf V s t₀ ⊆ W) (hKW : ∀ x ∈ W, K x = rotationField o e x) :
    ∃ E : Set ℝ, IsBandInterval D E ∧ t₀ ∈ E ∧ MatchesRotationOn V s E K o e := by
  obtain ⟨δ, hδ, hleaf⟩ := leaves_subset_of_open band (hD.1 ht₀) hW hSW
  obtain ⟨δ', hδ', hball⟩ := Metric.isOpen_iff.1 hD.2.1 t₀ ht₀
  set ρ := min δ δ'
  have hρ : 0 < ρ := lt_min hδ hδ'
  have hmem : t₀ ∈ Set.Ioo (t₀ - ρ) (t₀ + ρ) := ⟨by linarith, by linarith⟩
  refine ⟨Set.Ioo (t₀ - ρ) (t₀ + ρ), ⟨fun t ht => hball ?_, isOpen_Ioo, Set.ordConnected_Ioo,
    ⟨t₀, hmem⟩⟩, hmem, fun t ht x hx => hKW x (hleaf t ?_ hx)⟩
  · rw [Metric.mem_ball, Real.dist_eq, abs_lt]
    constructor <;> linarith [ht.1, ht.2, min_le_right δ δ']
  · rw [abs_lt]
    constructor <;> linarith [ht.1, ht.2, min_le_left δ δ']

end QS

public theorem QS.ZeroPairingJoin.proof : QS.ZeroPairingJoin := by
  intro V B p s I band leaves Φ K Ψ A a act o e he D hD t₀ ht₀ hA hflat
  have h : QS.ZeroJoinSetting V B p s I Φ K Ψ A a o e t₀ :=
    ⟨band, leaves, act, he, hD.1 ht₀, hA, hflat⟩
  obtain ⟨W, hWo, hSW, -, hW⟩ := QS.zeroJoin_local h
  exact QS.collar_of_open band hD ht₀ hWo hSW hW
