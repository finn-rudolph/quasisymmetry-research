module

public import QS.Defs.DiskTransport
import QS.Proofs.DiskRadialBasic
import QS.Proofs.DiskRadialCalc
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-! Lane M254. The change of gauge of companion 18: `θ̃ = θ + c q`, `l̃ = l + V(ψ)` with
`c = -c03` and `V' = (⟨β⟩ - 2 c I)/G`, on a smaller disk where `G > 0`.

The new disk `shiftDisk d c V δ'` has position `X ∘ Ψ` with `Ψ(l', z') = (l' - V(ψ), T_{-cq} z')`,
strength `b ∘ T_{-cq}` and radial coefficient `β ∘ Ψ - 2 c I - G V_ψ`. -/

namespace QS
namespace DiskRadial

open BoozerDisk Real Set Filter Topology
open scoped ContDiff

/-- The old coordinates of a new point. -/
public noncomputable def unshift (c : ℝ) (V : ℝ → ℝ) (y : ℝ × ℝ × ℝ) : ℝ × ℝ × ℝ :=
  (y.1 - V (ψ y.2), turn (-c * q y.2) y.2)

/-- The translated disk. -/
public noncomputable def shiftDisk (d : BoozerDisk) (c : ℝ) (V : ℝ → ℝ) (δ' : ℝ) : BoozerDisk where
  δ := δ'
  g := d.g
  X := fun y => d.X (unshift c V y)
  b := fun z => d.b (turn (-c * q z) z)
  β := fun y => d.β (unshift c V y) - 2 * c * d.I (ψ y.2) -
    d.G (ψ y.2) * BoozerDisk.slope V (ψ y.2)
  G := d.G
  I := d.I
  J := d.J
  omega := d.omega
  pPhys := d.pPhys

public theorem ψ_unshift (c : ℝ) (V : ℝ → ℝ) (y : ℝ × ℝ × ℝ) :
    ψ (unshift c V y).2 = ψ y.2 := by
  simp [unshift, ψ_turn]

public theorem q_unshift (c : ℝ) (V : ℝ → ℝ) (y : ℝ × ℝ × ℝ) :
    q (unshift c V y).2 = q y.2 := by
  simp [unshift, q_turn]

/-- `Ψ` undoes the change of the statement. -/
public theorem unshift_shift (c : ℝ) (V : ℝ → ℝ) (y : ℝ × ℝ × ℝ) :
    unshift c V (y.1 + V (ψ y.2), turn (c * q y.2) y.2) = y := by
  simp only [unshift, ψ_turn, q_turn, turn_turn, neg_mul, neg_add_cancel, turn_zero,
    add_sub_cancel_right]

/-! ### A primitive with a prescribed smooth derivative -/

public theorem exists_primitive {δ : ℝ} (hδ : 0 < δ) {g : ℝ → ℝ}
    (hg : ContDiffOn ℝ ∞ g (Ico 0 δ)) :
    ∃ V : ℝ → ℝ, V 0 = 0 ∧ ContDiffOn ℝ ∞ V (Ico 0 δ) ∧ ∀ h ∈ Ico 0 δ, HasDerivAt V (g h) h := by
  set g' : ℝ → ℝ := fun s => g (max s 0) with hg'
  have hmax : ∀ s ∈ Iio δ, max s 0 ∈ Ico 0 δ := fun s hs =>
    ⟨le_max_right _ _, max_lt hs hδ⟩
  have hgc : ContinuousOn g' (Iio δ) :=
    hg.continuousOn.comp (by fun_prop) hmax
  have hint : ∀ h ∈ Iio δ, IntervalIntegrable g' MeasureTheory.volume 0 h := by
    intro h hh
    apply ContinuousOn.intervalIntegrable
    refine hgc.mono (fun s hs => ?_)
    rcases le_total 0 h with h0 | h0
    · rw [uIcc_of_le h0] at hs; exact lt_of_le_of_lt hs.2 hh
    · rw [uIcc_of_ge h0] at hs; exact lt_of_le_of_lt hs.2 hδ
  have hder : ∀ h ∈ Iio δ, HasDerivAt (fun h => ∫ s in (0 : ℝ)..h, g' s) (g' h) h := by
    intro h hh
    exact intervalIntegral.integral_hasDerivAt_right (hint h hh)
      (hgc.stronglyMeasurableAtFilter isOpen_Iio h hh) (hgc.continuousAt (isOpen_Iio.mem_nhds hh))
  have hgg : ∀ h ∈ Ico 0 δ, g' h = g h := fun h hh => by simp [hg', max_eq_left hh.1]
  refine ⟨fun h => ∫ s in (0 : ℝ)..h, g' s, by simp, ?_, fun h hh => ?_⟩
  · have hu : UniqueDiffOn ℝ (Ico 0 δ) := uniqueDiffOn_Ico _ _
    rw [contDiffOn_infty_iff_derivWithin hu]
    refine ⟨fun h hh => (hder h hh.2).differentiableAt.differentiableWithinAt, ?_⟩
    refine hg.congr (fun h hh => ?_)
    rw [(hder h hh.2).hasDerivWithinAt.derivWithin (hu h hh), hgg h hh]
  · rw [← hgg h hh]; exact hder h hh.2

public theorem slope_of_hasDerivAt {V : ℝ → ℝ} {h v : ℝ} (hh : 0 ≤ h) (hV : HasDerivAt V v h) :
    BoozerDisk.slope V h = v :=
  hV.hasDerivWithinAt.derivWithin (uniqueDiffOn_Ici 0 h hh)

/-! ### The open steps -/

variable {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}

/-- **Open.** The translated disk is again a normalized Boozer disk of the same equilibrium:
the coordinate change has unit Jacobian, preserves `∂_l + ω R` and transforms the covariant
pairings as `G dl + I dθ + β dψ` does. -/
public theorem shift_isBoozerDisk (hd : IsBoozerDisk U B p d) {c δ' : ℝ} {V : ℝ → ℝ}
    (hδ' : 0 < δ') (hδδ : δ' ≤ d.δ) (hV0 : V 0 = 0) (hV : ContDiffOn ℝ ∞ V (Ico 0 δ'))
    (hVd : ∀ h ∈ Ico 0 δ', DifferentiableAt ℝ V h) :
    IsBoozerDisk U B p (shiftDisk d c V δ') := sorry

/-- **Open.** The cubic coefficient of strength moves by `c`, since the old linear strength
contributes `+ c q v` at degree three. -/
public theorem shift_c03 (hd : IsBoozerDisk U B p d) {c δ' : ℝ} {V : ℝ → ℝ} (hδ' : 0 < δ') :
    (shiftDisk d c V δ').c03 = d.c03 + c := sorry

/-! ### The gauges -/

public theorem shift_isGaugeChange {δ' : ℝ} {V : ℝ → ℝ} (hδδ : δ' ≤ d.δ) (hV0 : V 0 = 0)
    (hV : ContDiffOn ℝ ∞ V (Ico 0 δ')) :
    d.IsGaugeChange (shiftDisk d (-d.c03) V δ') V where
  smaller := hδδ
  same_scale := rfl
  same_profiles := fun _ _ => ⟨rfl, rfl, rfl, rfl, rfl⟩
  smooth := hV
  origin := hV0
  change := by
    intro y _
    have hu := unshift_shift (-d.c03) V y
    dsimp only
    refine ⟨?_, ?_, ?_⟩
    · show d.X (unshift (-d.c03) V (y.1 + V (ψ y.2), turn (-d.c03 * q y.2) y.2)) = d.X y
      rw [hu]
    · show d.b (turn (-(-d.c03) * q (turn (-d.c03 * q y.2) y.2)) (turn (-d.c03 * q y.2) y.2)) =
        d.b y.2
      rw [q_turn, turn_turn, neg_neg, neg_mul, add_neg_cancel, turn_zero]
    · show d.β (unshift (-d.c03) V (y.1 + V (ψ y.2), turn (-d.c03 * q y.2) y.2)) -
        2 * -d.c03 * d.I (ψ (turn (-d.c03 * q y.2) y.2)) -
        d.G (ψ (turn (-d.c03 * q y.2) y.2)) * BoozerDisk.slope V (ψ (turn (-d.c03 * q y.2) y.2)) =
        d.β y - 2 * -d.c03 * d.I (ψ y.2) - d.G (ψ y.2) * BoozerDisk.slope V (ψ y.2)
      rw [hu, ψ_turn]

/-- The angular mean of the new radial coefficient. -/
public theorem shift_mean (hd : IsBoozerDisk U B p d) {c δ' : ℝ} {V : ℝ → ℝ}
    (hδδ : δ' ≤ d.δ) {y : ℝ × ℝ × ℝ} (hy : ψ y.2 < δ') :
    mean (shiftDisk d c V δ').β y = mean d.β (unshift c V y) - 2 * c * d.I (ψ y.2) -
      d.G (ψ y.2) * BoozerDisk.slope V (ψ y.2) := by
  have hβs : ContDiffOn ℝ ∞ d.β {y : ℝ × ℝ × ℝ | ψ y.2 < d.δ} := by
    rw [← domain_eq]; exact hd.smooth_radial
  set w := turn (-c * q y.2) y.2 with hw
  have hwd : ψ w < d.δ := by rw [hw, ψ_turn]; exact lt_of_lt_of_le hy hδδ
  have e1 : ∀ t : ℝ, (shiftDisk d c V δ').β (y.1, turn t y.2) =
      d.β (y.1 - V (ψ y.2), turn t w) - (2 * c * d.I (ψ y.2) +
        d.G (ψ y.2) * BoozerDisk.slope V (ψ y.2)) := by
    intro t
    simp only [shiftDisk, unshift, ψ_turn, q_turn, hw, turn_turn, add_comm t]
    ring
  simp only [mean]
  simp_rw [e1]
  rw [intervalIntegral.integral_sub ((continuous_circle hβs.continuousOn _ hwd).intervalIntegrable _ _)
    intervalIntegrable_const, intervalIntegral.integral_const, smul_eq_mul]
  simp only [unshift, ← hw]
  field_simp
  ring

/-- The second conclusion of companion 18. -/
public theorem gauge_step (hd : IsBoozerDisk U B p d) (hF : d.HasRadialForce) :
    ∃ (e : BoozerDisk) (V : ℝ → ℝ), IsBoozerDisk U B p e ∧ d.IsGaugeChange e V ∧ e.InGauge := by
  obtain ⟨f, hf, hfeq⟩ := hF.mean_profile
  set c := -d.c03 with hc
  -- shrink so that `G > 1/2`
  have hGc : ContinuousWithinAt d.G (Ico 0 d.δ) 0 :=
    hd.smooth_G.continuousOn.continuousWithinAt ⟨le_rfl, hd.flux_pos⟩
  have hev : ∀ᶠ h in 𝓝[Ico 0 d.δ] (0 : ℝ), 1 / 2 < d.G h :=
    hGc.eventually (lt_mem_nhds (by rw [hd.longitudinal_unit]; norm_num))
  obtain ⟨ε, hε, hball⟩ := Metric.mem_nhdsWithin_iff.1 hev
  set δ' := min d.δ ε with hδ'
  have hδ'pos : 0 < δ' := lt_min hd.flux_pos hε
  have hδδ : δ' ≤ d.δ := min_le_left _ _
  have hGpos : ∀ h ∈ Ico 0 δ', 1 / 2 < d.G h := by
    intro h hh
    apply hball
    refine ⟨?_, hh.1, lt_of_lt_of_le hh.2 hδδ⟩
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_nonneg hh.1]
    exact lt_of_lt_of_le hh.2 (min_le_right _ _)
  have hsub : Ico 0 δ' ⊆ Ico 0 d.δ := Ico_subset_Ico_right hδδ
  -- the translation profile
  set g : ℝ → ℝ := fun h => (f h - 2 * c * d.I h) / d.G h with hgdef
  have hg : ContDiffOn ℝ ∞ g (Ico 0 δ') :=
    ((hf.mono hsub).sub (contDiffOn_const.mul (hd.smooth_I.mono hsub))).div
      (hd.smooth_G.mono hsub) (fun h hh => by linarith [hGpos h hh])
  obtain ⟨V, hV0, hV, hVd⟩ := exists_primitive hδ'pos hg
  refine ⟨shiftDisk d c V δ', V,
    shift_isBoozerDisk hd hδ'pos hδδ hV0 hV (fun h hh => (hVd h hh).differentiableAt),
    shift_isGaugeChange hδδ hV0 hV, ?_, ?_⟩
  · rw [shift_c03 hd hδ'pos, hc]; ring
  · intro y hy
    have hy' : ψ y.2 < δ' := mem_domain.1 hy
    have hh : ψ y.2 ∈ Ico 0 δ' := ⟨ψ_nonneg _, hy'⟩
    have hud : unshift c V y ∈ d.domain := by
      rw [mem_domain, ψ_unshift]; exact lt_of_lt_of_le hy' hδδ
    rw [shift_mean hd hδδ hy', hfeq _ hud, ψ_unshift, slope_of_hasDerivAt (ψ_nonneg _) (hVd _ hh),
      hgdef]
    have := hGpos _ hh
    field_simp
    ring

end DiskRadial
end QS
