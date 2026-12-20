module

public import QS.Statements.IsodynamicZeroPairingJoin
import QS.Statements.IsodynamicJoinInputs
import QS.Proofs.IsodynamicJoinInputs
import QS.Proofs.IsodynamicZeroJoinModes
import QS.Proofs.IsodynamicZeroJoinMean
import QS.Proofs.IsodynamicZeroJoinTests
import QS.Proofs.IsodynamicCentralOrbit
import QS.Proofs.ZeroJoinLocal
import QS.Proofs.ZeroJoinLeaves
import Mathlib.Order.Interval.Set.OrdConnected
import Mathlib.Topology.MetricSpace.Pseudo.Real

/-! Lane M318, B4.4b (`statements/IsodynamicZeroPairingJoin.md`). Assembly.

34's route (`ZeroPairingJoin.lean`, `zeroJoin_local`) without `ZeroJoinSetting`:
A4 (`IsodynamicJoinInputs.proof`) gives one adapted profile and the inputs on both sides at a
radius `r₀`. On each side the zero mode (`IsoZeroJoin.mean_mode`), the fixed nonzero modes
(`IsoZeroJoin.fixed_mode`, 34's `Family`) and the high modes (`IsoZeroJoin.high_modes`, 34's
`Uniform`, with the tests `IsoZeroJoin.zero_tests` and the central orbit
`IsoZeroJoin.central_orbit`) feed 34's summation
`eq_zero_on_slab_of_modes`; `exists_open_of_slabs` gives `K = R` on an open set around the
joining leaf, and leaf continuity gives the collar inside `D`. No order hypothesis: at zero
pairing the tests need none (M287 §5). -/

public section

namespace QS.IsoZeroJoin

open Set Metric

variable {d : IsoJoin}

/-- The collar from a neighbourhood (the file-private `collar_of_open` of
`ZeroPairingJoin.lean`, copied). -/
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

/-- **Local vanishing at zero pairing.** `K = R` on an open set containing the joining leaf. -/
theorem local_eq (ok : d.Valid) (hA : d.A d.t₀ = 0) :
    ∃ W : Set E3, IsOpen W ∧ d.S ⊆ W ∧ W ⊆ d.V ∧
      ∀ x ∈ W, d.K x = rotationField d.o d.e x := by
  have core := ok.toCore
  obtain ⟨ψr, -, -, hψr⟩ := core.action.radial
  have hc : d.Center (ψr d.t₀) := fun x hx => by rw [hψr x hx.1, hx.2]
  obtain ⟨α, U, hα, ha, r₀, hr₀, hin⟩ := IsodynamicJoinInputs.proof d ok _ hc
  have hα0 : α (ψr d.t₀) = 0 := hα.trans hA
  have vis := zero_tests core (central_orbit ok) ok.leaves.constant hA hc hα0 ha
  have hr : r₀ ∈ Ioc 0 r₀ := ⟨hr₀, le_rfl⟩
  have hrV : cthickening r₀ d.S ⊆ d.V :=
    (hin r₀ hr 1 (Or.inl rfl)).slabs.inside.trans ha.subset
  have hΨ : ContinuousOn d.Ψ d.V := core.action.primitive.smooth.continuousOn
  have hv : ContinuousOn (d.K - rotationField d.o d.e) (cthickening r₀ d.S) :=
    (contDiffOn_departure core).continuousOn.mono hrV
  obtain ⟨W, hWo, hSW, hWV, hW⟩ := exists_open_of_slabs core.unit hΨ (leaf_rotates core) hr₀
    hrV hc (v := d.K - rotationField d.o d.e) fun σ hσ => by
      have h := hin r₀ hr σ hσ
      obtain ⟨n₀, hn₀⟩ := high_modes core ha h (vis h.jets)
      exact eq_zero_on_slab_of_modes core.unit (compact core) (leaf_rotates core) hv
        (mean_mode core hr₀ hrV h.slabs.reach)
        (fun n hn => fixed_mode core hα0 ha h hr₀ hσ hn) hn₀
  exact ⟨W, hWo, hSW, hWV, fun x hx => sub_eq_zero.1 (hW x hx)⟩

end QS.IsoZeroJoin

end

public theorem QS.IsodynamicZeroPairingJoin.proof : QS.IsodynamicZeroPairingJoin := by
  intro d ok hA D hD ht₀
  obtain ⟨W, hWo, hSW, -, hW⟩ := QS.IsoZeroJoin.local_eq ok hA
  exact QS.IsoZeroJoin.collar_of_open ok.band hD ht₀ hWo hSW hW
