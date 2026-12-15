module

public import QS.Defs.DiskTransport
import QS.Proofs.DiskRadialBasic
import QS.Proofs.DiskRadialJets
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-! Lane M254. The centered split `β = β_part + H` of companion 18 for a disk in the gauges. -/

namespace QS
namespace DiskRadial

open BoozerDisk Real Set
open scoped ContDiff

variable {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}

/-! ### Continuity along circles and linearity of the mean -/

public theorem continuous_circle {δ : ℝ} {f : ℝ × ℝ × ℝ → ℝ}
    (hf : ContinuousOn f {y | ψ y.2 < δ}) (l : ℝ) {z : ℝ × ℝ} (hz : ψ z < δ) :
    Continuous (fun t => f (l, turn t z)) := by
  have hc : Continuous (fun t : ℝ => ((l, turn t z) : ℝ × ℝ × ℝ)) :=
    continuous_const.prodMk (contDiff_turn.continuous.comp (continuous_id.prodMk continuous_const))
  exact hf.comp_continuous hc (fun t => by simp only [mem_ofPred_eq, ψ_turn]; exact hz)

public theorem mean_sub {δ : ℝ} {f g : ℝ × ℝ × ℝ → ℝ}
    (hf : ContinuousOn f {y | ψ y.2 < δ}) (hg : ContinuousOn g {y | ψ y.2 < δ})
    {y : ℝ × ℝ × ℝ} (hy : ψ y.2 < δ) : mean (f - g) y = mean f y - mean g y := by
  simp only [mean, Pi.sub_apply]
  rw [intervalIntegral.integral_sub ((continuous_circle hf y.1 hy).intervalIntegrable _ _)
    ((continuous_circle hg y.1 hy).intervalIntegrable _ _), sub_div]

/-- A differentiable function constant in `l` has zero `l`-derivative. -/
public theorem fderiv_l_eq_zero {f : ℝ × ℝ × ℝ → ℝ} {y : ℝ × ℝ × ℝ}
    (hf : DifferentiableAt ℝ f y) (hc : ∀ l : ℝ, f (l, y.2) = f (y.1, y.2)) :
    fderiv ℝ f y (1, 0, 0) = 0 := by
  have hγ : HasDerivAt (fun l : ℝ => ((l, y.2) : ℝ × ℝ × ℝ)) ((1 : ℝ), (0 : ℝ × ℝ)) y.1 :=
    (hasDerivAt_id _).prodMk (hasDerivAt_const _ _)
  have h1 := hf.hasFDerivAt.comp_hasDerivAt y.1 hγ
  have h2 : HasDerivAt (fun l : ℝ => f (l, y.2)) 0 y.1 := by
    simp_rw [hc]; exact hasDerivAt_const _ _
  exact h1.unique h2

/-! ### The data of the disk -/

theorem omega_ne_zero (hd : IsBoozerDisk U B p d) {h : ℝ} (hh : h ∈ Ico 0 d.δ) : d.omega h ≠ 0 :=
  right_ne_zero_of_mul (hd.transverse h hh)

public theorem S_smooth (hd : IsBoozerDisk U B p d) :
    ContDiffOn ℝ ∞ d.S {y | ψ y.2 < d.δ} := by
  have : ContDiffOn ℝ ∞ (fun y : ℝ × ℝ × ℝ =>
      (d.G (ψ y.2) + d.omega (ψ y.2) * d.I (ψ y.2)) / d.b y.2 ^ 2) {y | ψ y.2 < d.δ} := by
    apply ContDiffOn.div
    · exact (contDiffOn_profile hd.smooth_G).add
        ((contDiffOn_profile hd.smooth_speed).mul (contDiffOn_profile hd.smooth_I))
    · exact (hd.smooth_strength.comp contDiff_snd.contDiffOn (fun y hy => hy)).pow 2
    · intro y hy; exact pow_ne_zero 2 (hd.strength_pos y.2 hy).ne'
  exact this.congr (fun y hy => hd.jacobian y (mem_domain.2 hy))

public theorem S_l (hd : IsBoozerDisk U B p d) {z : ℝ × ℝ} (hz : ψ z < d.δ) (l l' : ℝ) :
    d.S (l, z) = d.S (l', z) := by
  rw [hd.jacobian (l, z) (mem_domain.2 hz), hd.jacobian (l', z) (mem_domain.2 hz)]

public theorem meanS_smooth (hd : IsBoozerDisk U B p d) :
    ContDiffOn ℝ ∞ (mean d.S) {y | ψ y.2 < d.δ} := by
  have h1 := contDiffOn_rotIntegral (S_smooth hd) (k := fun _ => 1) contDiff_const 0 (2 * π)
  refine (h1.div_const (2 * π)).congr (fun y _ => ?_)
  simp [mean]

public theorem meanS_l (hd : IsBoozerDisk U B p d) {z : ℝ × ℝ} (hz : ψ z < d.δ) (l l' : ℝ) :
    mean d.S (l, z) = mean d.S (l', z) := by
  simp only [mean]
  congr 1
  apply intervalIntegral.integral_congr
  intro t _
  exact S_l hd (by rw [ψ_turn]; exact hz) l l'

/-- `S - ⟨S⟩`, the centered source. -/
theorem F_smooth (hd : IsBoozerDisk U B p d) :
    ContDiffOn ℝ ∞ (d.S - mean d.S) {y | ψ y.2 < d.δ} :=
  (S_smooth hd).sub (meanS_smooth hd)

/-- The factor `p_ψ/ω`. -/
theorem factor_smooth (hd : IsBoozerDisk U B p d) :
    ContDiffOn ℝ ∞ (fun h => BoozerDisk.slope d.pPhys h / d.omega h) (Ico 0 d.δ) :=
  (contDiffOn_slope hd.smooth_pressure).div hd.smooth_speed (fun _ hh => omega_ne_zero hd hh)

/-! ### The particular term -/

public theorem particular_smooth (hd : IsBoozerDisk U B p d) :
    ContDiffOn ℝ ∞ d.particular {y | ψ y.2 < d.δ} := by
  have h1 := contDiffOn_rotIntegral (F_smooth hd) (k := fun t => t) contDiff_id 0 (2 * π)
  exact (contDiffOn_profile (factor_smooth hd)).mul (h1.div_const (2 * π))

public theorem particular_independent (hd : IsBoozerDisk U B p d) :
    ∀ z ∈ d.disk, ∀ l : ℝ, d.particular (l, z) = d.particular (0, z) := by
  intro z hz l
  simp only [particular]
  congr 2
  apply intervalIntegral.integral_congr
  intro t _
  have ht : ψ (turn t z) < d.δ := by rw [ψ_turn]; exact hz
  simp only [Pi.sub_apply]
  rw [S_l hd ht l 0, meanS_l hd ht l 0]

/-- **Open.** The particular term has zero angular mean (Fubini and periodicity). -/
public theorem particular_centered (hd : IsBoozerDisk U B p d) :
    ∀ y ∈ d.domain, mean d.particular y = 0 := sorry

/-- **Open.** `ω R β_part = p_ψ (S - ⟨S⟩)` (fundamental theorem of calculus in the angle). -/
public theorem particular_angular (hd : IsBoozerDisk U B p d) :
    ∀ y ∈ d.domain, d.omega (ψ y.2) * R d.particular y =
      slope d.pPhys (ψ y.2) * (d.S y - mean d.S y) := sorry

/-- **Open.** A smooth periodic transported function with zero angular mean has zero
longitudinal mean: its `l`-integral is rotation invariant (`ω ≠ 0`), so equals its own angular
mean, which is the `l`-integral of the angular mean. -/
public theorem longitudinal_of_transport {δ g : ℝ} {sp : ℝ → ℝ} {f : ℝ × ℝ × ℝ → ℝ}
    (hsp : ∀ h ∈ Ico 0 δ, sp h ≠ 0) (hf : ContDiffOn ℝ ∞ f {y | ψ y.2 < δ})
    (hper : ∀ z : ℝ × ℝ, ψ z < δ → Function.Periodic (fun l => f (l, z)) (2 * π * g))
    (htr : ∀ y : ℝ × ℝ × ℝ, ψ y.2 < δ → along sp f y = 0)
    (hc : ∀ y : ℝ × ℝ × ℝ, ψ y.2 < δ → mean f y = 0) :
    ∀ z : ℝ × ℝ, ψ z < δ → (∫ l in (0 : ℝ)..2 * π * g, f (l, z)) = 0 := sorry

/-! ### The homogeneous term -/

public theorem H_smooth (hd : IsBoozerDisk U B p d) : ContDiffOn ℝ ∞ d.H {y | ψ y.2 < d.δ} := by
  have hβ : ContDiffOn ℝ ∞ d.β {y : ℝ × ℝ × ℝ | ψ y.2 < d.δ} := by
    rw [← domain_eq]; exact hd.smooth_radial
  exact hβ.sub (particular_smooth hd)

theorem differentiableAt_of_tube {δ : ℝ} {f : ℝ × ℝ × ℝ → ℝ}
    (hf : ContDiffOn ℝ ∞ f {y | ψ y.2 < δ}) {y : ℝ × ℝ × ℝ} (hy : ψ y.2 < δ) :
    DifferentiableAt ℝ f y :=
  (hf.differentiableOn (by simp)).differentiableAt ((isOpen_tube δ).mem_nhds hy)

theorem along_sub {sp : ℝ → ℝ} {f g : ℝ × ℝ × ℝ → ℝ} {y : ℝ × ℝ × ℝ}
    (hf : DifferentiableAt ℝ f y) (hg : DifferentiableAt ℝ g y) :
    along sp (f - g) y = along sp f y - along sp g y := by
  simp only [along, R, fderiv_sub hf hg, ContinuousLinearMap.sub_apply]
  ring

public theorem H_transported (hd : IsBoozerDisk U B p d) (hF : d.HasRadialForce)
    (hg : d.InGauge) : IsTransported d.δ d.g d.omega d.H := by
  have hβ : ContDiffOn ℝ ∞ d.β {y : ℝ × ℝ × ℝ | ψ y.2 < d.δ} := by
    rw [← domain_eq]; exact hd.smooth_radial
  have hP := particular_smooth hd
  have hper : ∀ z : ℝ × ℝ, ψ z < d.δ → Function.Periodic (fun l => d.H (l, z)) (2 * π * d.g) := by
    intro z hz l
    have hb := hd.periodic z hz l
    simp only [period] at hb
    simp only [H, Pi.sub_apply]
    rw [hb, particular_independent hd z hz (l + 2 * π * d.g),
      particular_independent hd z hz l]
  have htr : ∀ y : ℝ × ℝ × ℝ, ψ y.2 < d.δ → along d.omega d.H y = 0 := by
    intro y hy
    have hyD : y ∈ d.domain := mem_domain.2 hy
    have hPd := differentiableAt_of_tube hP hy
    rw [show d.H = d.β - d.particular from rfl, along_sub (differentiableAt_of_tube hβ hy) hPd]
    have hl : fderiv ℝ d.particular y (1, 0, 0) = 0 := by
      refine fderiv_l_eq_zero hPd (fun l => ?_)
      rw [particular_independent hd y.2 hy l, particular_independent hd y.2 hy y.1]
    have h1 := hF.force y hyD
    have h2 := hF.averaged y hyD
    have h3 := particular_angular hd y hyD
    simp only at h1 h2
    simp only [along] at h1 ⊢
    rw [hl, h1, h3, h2]
    ring
  have hc : ∀ y : ℝ × ℝ × ℝ, ψ y.2 < d.δ → mean d.H y = 0 := by
    intro y hy
    rw [show d.H = d.β - d.particular from rfl, mean_sub hβ.continuousOn hP.continuousOn hy,
      hg.2 y (mem_domain.2 hy), particular_centered hd y (mem_domain.2 hy), sub_zero]
  exact { smooth := H_smooth hd, periodic := hper, transport := htr, centered := hc,
          longitudinal := longitudinal_of_transport (fun _ hh => omega_ne_zero hd hh)
            (H_smooth hd) hper htr hc }

/-- The third conclusion of companion 18. -/
public theorem split (hd : IsBoozerDisk U B p d) (hF : d.HasRadialForce) (hg : d.InGauge) :
    ∃ c : TransportPairs, d.HasRadialSplit c := by
  have hT := H_transported hd hF hg
  obtain ⟨c, hfam, hexp, halt⟩ :=
    transported_pairs hd.flux_pos hd.g_pos hd.smooth_speed hd.transverse hT
  refine ⟨c,
    { smooth := ?_
      independent := particular_independent hd
      centered := particular_centered hd
      angular := particular_angular hd
      zero_slope := ?_
      homogeneous := hT
      family := hfam
      expansion := hexp
      alternative := halt }⟩
  · rw [domain_eq]; exact particular_smooth hd
  · intro y _ h0
    simp [H, particular, h0]

end DiskRadial
end QS
