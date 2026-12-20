module

public import QS.Statements.IsodynamicNonzeroPairingJoin
import QS.Proofs.IsodynamicJoinInputs
import QS.Proofs.IsodynamicJoinFixedModes
import QS.Proofs.IsodynamicJoinTests
import QS.Proofs.IsodynamicJoinGlue
import QS.Proofs.IsodynamicJoinMean
import QS.Proofs.IsodynamicJoinOrder
import QS.Proofs.ZeroJoinLocal
import QS.Proofs.ZeroJoinLeaves
import QS.Proofs.ZeroJoinSlab
import Mathlib.Order.Interval.Set.OrdConnected
import Mathlib.Topology.MetricSpace.Pseudo.Real
import Mathlib.Topology.MetricSpace.Thickening

/-! Lane M317. B4.4c, `QS.IsodynamicNonzeroPairingJoin` (M280 B4.4 §§2, 5; M181 Theorem 2;
M287 §1.3). The assembly follows companion 34's `zeroJoin_local` (`ZeroJoinLocal.lean`):

* A4 (`IsodynamicJoinInputs.proof`) gives the profile `α`, the neighbourhood `U` and the
  inputs on both sides for all small radii;
* A2: the speed `a(t₀) ≠ 0` from the adapted reference (`IsoJoin.speed_ne_zero`);
* A1: the orbit at `t₀` from the family translation;
* A3: the exact transverse order (`IsoJoin.exactOrder_of_family`, open);
* Proposition A (`IsodynamicJoinTests.proof`) at every point of the join, hence 34's
  `Uniform` and its high-mode estimate (`IsoJoin.high_modes`);
* Proposition B (`IsodynamicJoinFixedModes.proof`), converted to Cartesian modes
  (`IsoJoin.fixed_modes`);
* the zero mode (`joinCore_mean_mode`, 34's proof without leaves or zero pairing);
* 34's summation `eq_zero_on_slab_of_modes`, `exists_open_of_slabs` and the collar. -/

namespace QS

open Set Metric

/-- 34's `collar_of_open` (`ZeroPairingJoin.lean`, private there), verbatim. -/
private theorem collar_of_open {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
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

namespace IsoJoin

variable {d : IsoJoin}

/-- **Local vanishing at a nonzero-pairing join of finite order.** `K = R` on an open set
containing the joining leaf. -/
theorem local_rotation (ok : d.Valid) (hA : d.A d.t₀ ≠ 0) {X : ℝ → ℝ × ℝ → E3} {M N : ℤ}
    (tr : IsFamilyTranslation d.V d.B d.s d.I X M N d.Φ d.K)
    (ord : ∃ n, ¬ HasFluxStrengthJet d.B X d.t₀ n) :
    ∃ W : Set E3, IsOpen W ∧ d.S ⊆ W ∧ ∀ x ∈ W, d.K x = rotationField d.o d.e x := by
  have core := ok.toCore
  obtain ⟨c, hc⟩ := center core
  -- A4: one profile and neighbourhood for all small radii and both sides
  obtain ⟨α, U, hα, ha, r₁, hr₁, hin⟩ := IsodynamicJoinInputs.proof d ok c hc
  -- A2, A1, the pairing and the jets
  have speed := speed_ne_zero ok ha
  have orb : d.Orbit := ⟨X d.t₀, M, N, tr.family.chart _ core.mem, tr.orbit _ core.mem⟩
  have hαc : α c ≠ 0 := by rwa [hα]
  have jets : d.Jets α := (hin r₁ ⟨hr₁, le_rfl⟩ 1 (Or.inl rfl)).jets
  -- A3 and Proposition A
  obtain ⟨j, hj⟩ := exactOrder_of_family ok tr.family ord ha jets
  have vis : ∀ x ∈ d.S, d.Tests α x :=
    IsodynamicJoinTests.proof d core orb speed c hc α U hαc ha jets j hj
  -- the zero mode and Proposition B
  have jc : JoinCore d.V d.B d.p d.s d.I d.Φ d.K d.Ψ d.A d.a d.o d.e d.t₀ :=
    ⟨core.band, core.action, core.unit, core.mem, speed, core.flat⟩
  obtain ⟨r₂, hr₂, H0⟩ := joinCore_mean_mode jc hc
  obtain ⟨r₃, hr₃, H1⟩ := IsodynamicJoinFixedModes.proof d ok hA c hc α U ha
  -- the collar radius
  have hScpt : IsCompact d.S := core.band.label.compact d.t₀ core.mem
  have hV : IsOpen d.V := core.band.label.isOpen
  obtain ⟨r₄, hr₄, hr₄V⟩ := hScpt.exists_cthickening_subset_open hV fun x hx => hx.1
  set r := min r₁ (min r₂ (min r₃ r₄)) with hrdef
  have hr : 0 < r := lt_min hr₁ (lt_min hr₂ (lt_min hr₃ hr₄))
  have hr1 : r ∈ Ioc 0 r₁ := ⟨hr, min_le_left _ _⟩
  have hr2 : r ∈ Ioc 0 r₂ := ⟨hr, (min_le_right _ _).trans (min_le_left _ _)⟩
  have hr3 : r ∈ Ioc 0 r₃ :=
    ⟨hr, (min_le_right _ _).trans ((min_le_right _ _).trans (min_le_left _ _))⟩
  have hrV : cthickening r d.S ⊆ d.V :=
    (cthickening_mono ((min_le_right _ _).trans ((min_le_right _ _).trans
      (min_le_right _ _))) d.S).trans hr₄V
  have hΨ : ContinuousOn d.Ψ d.V := core.action.primitive.smooth.continuousOn
  have hv : ContinuousOn (d.K - rotationField d.o d.e) (cthickening r d.S) :=
    (core.action.action.generator_smooth.continuousOn.sub
      (contDiff_rotationField d.o d.e).continuous.continuousOn).mono hrV
  obtain ⟨W, hWo, hSW, -, hW⟩ := exists_open_of_slabs core.unit hΨ (rotates core) hr hrV hc
    (v := d.K - rotationField d.o d.e) fun τ hτ => by
      have hinτ := hin r hr1 τ hτ
      obtain ⟨n₀, hn₀⟩ := high_modes core ha hinτ vis
      exact eq_zero_on_slab_of_modes core.unit hScpt (rotates core) hv (H0 r hr2 τ hτ)
        (fun n hn => fixed_modes core ha hinτ ((H1 r hr3).2 τ hτ n hn)) hn₀
  exact ⟨W, hWo, hSW, fun x hx => sub_eq_zero.1 (hW x hx)⟩

end IsoJoin
end QS

public theorem QS.IsodynamicNonzeroPairingJoin.proof : QS.IsodynamicNonzeroPairingJoin := by
  intro d ok hA X M N tr ord D hD hmem
  obtain ⟨W, hWo, hSW, hW⟩ := QS.IsoJoin.local_rotation ok hA tr ord
  exact QS.collar_of_open ok.band hD hmem hWo hSW hW
