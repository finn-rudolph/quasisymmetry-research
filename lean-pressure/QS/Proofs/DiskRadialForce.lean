module

public import QS.Defs.DiskTransport
import QS.Proofs.DiskRadialBasic
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral

/-! Lane M254. The radial force equations of companion 18, `BoozerDisk.HasRadialForce`. -/

namespace QS
namespace DiskRadial

open BoozerDisk Real Set
open scoped ContDiff

/-- **Open (X162/disk §1, first equation of (1)).** The radial coefficient of `ι_B dα = dp` on the
normalized disk: pull back `curl B × B = ∇p` through `X`, with `B = W/S` and the covariant pairings
`G, uβ - vJ, vβ + uJ`. At the center the one-sided profile derivatives appear. -/
public theorem force_balance {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}
    (hd : IsBoozerDisk U B p d) : ∀ y ∈ d.domain,
    along d.omega d.β y = slope d.G (ψ y.2) + d.omega (ψ y.2) * slope d.I (ψ y.2) +
      slope d.pPhys (ψ y.2) * d.S y := sorry

/-- **Open.** Average the force equation over both angles: the left side integrates to zero by
periodicity in `l` and in the disk angle, and `S` does not depend on `l`. -/
public theorem averaged_of_force {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}
    (hd : IsBoozerDisk U B p d) (hforce : ∀ y ∈ d.domain,
      along d.omega d.β y = slope d.G (ψ y.2) + d.omega (ψ y.2) * slope d.I (ψ y.2) +
        slope d.pPhys (ψ y.2) * d.S y) :
    ∀ y ∈ d.domain, slope d.G (ψ y.2) + d.omega (ψ y.2) * slope d.I (ψ y.2) =
      -slope d.pPhys (ψ y.2) * mean d.S y := sorry

/-- **Open.** The angular mean of `β` does not depend on `l`: its `l`-derivative is the angular
mean of the force equation minus the mean of `ω Rβ`, zero by `averaged_of_force`. -/
public theorem mean_l_indep {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}
    (hd : IsBoozerDisk U B p d) (hforce : ∀ y ∈ d.domain,
      along d.omega d.β y = slope d.G (ψ y.2) + d.omega (ψ y.2) * slope d.I (ψ y.2) +
        slope d.pPhys (ψ y.2) * d.S y)
    (hav : ∀ y ∈ d.domain, slope d.G (ψ y.2) + d.omega (ψ y.2) * slope d.I (ψ y.2) =
      -slope d.pPhys (ψ y.2) * mean d.S y) :
    ∀ y ∈ d.domain, mean d.β y = mean d.β (0, y.2) := sorry

/-- **Open (Whitney's even-function theorem).** A smooth rotation-invariant function on the
disk `ψ < δ` is a one-sided smooth function of `ψ` on `[0, δ)`. -/
public theorem radial_profile {δ : ℝ} {f : ℝ × ℝ → ℝ} (hf : ContDiffOn ℝ ∞ f {z | ψ z < δ})
    (hinv : ∀ z, ψ z < δ → ∀ t, f (turn t z) = f z) :
    ∃ F : ℝ → ℝ, ContDiffOn ℝ ∞ F (Ico 0 δ) ∧ ∀ z, ψ z < δ → f z = F (ψ z) := sorry

public theorem combined_of_averaged {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}
    (hd : IsBoozerDisk U B p d)
    (hav : ∀ y ∈ d.domain, slope d.G (ψ y.2) + d.omega (ψ y.2) * slope d.I (ψ y.2) =
      -slope d.pPhys (ψ y.2) * mean d.S y) :
    ∀ y ∈ d.domain, slope (d.G + d.omega * d.I) (ψ y.2) =
      -slope d.pPhys (ψ y.2) * mean d.S y + slope d.omega (ψ y.2) * d.I (ψ y.2) := by
  intro y hy
  have hh : ψ y.2 ∈ Ico 0 d.δ := ⟨ψ_nonneg _, mem_domain.1 hy⟩
  have hG := differentiableWithinAt_Ici hd.smooth_G hh
  have hω := differentiableWithinAt_Ici hd.smooth_speed hh
  have hI := differentiableWithinAt_Ici hd.smooth_I hh
  have e : BoozerDisk.slope (d.G + d.omega * d.I) (ψ y.2) = BoozerDisk.slope d.G (ψ y.2) +
      (BoozerDisk.slope d.omega (ψ y.2) * d.I (ψ y.2) + d.omega (ψ y.2) * BoozerDisk.slope d.I (ψ y.2)) := by
    simp only [BoozerDisk.slope]
    rw [derivWithin_add hG (hω.mul hI), derivWithin_mul hω hI]
  rw [e]
  linarith [hav y hy]

public theorem mean_profile_of {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}
    (hd : IsBoozerDisk U B p d) (hl : ∀ y ∈ d.domain, mean d.β y = mean d.β (0, y.2)) :
    ∃ f : ℝ → ℝ, ContDiffOn ℝ ∞ f d.fluxes ∧ ∀ y ∈ d.domain, mean d.β y = f (ψ y.2) := by
  have hβ : ContDiffOn ℝ ∞ d.β {y : ℝ × ℝ × ℝ | ψ y.2 < d.δ} := by
    rw [← domain_eq]; exact hd.smooth_radial
  have hsm : ContDiffOn ℝ ∞ (fun z : ℝ × ℝ => mean d.β (0, z)) {z | ψ z < d.δ} := by
    have h1 := contDiffOn_rotIntegral hβ (k := fun _ => 1) contDiff_const 0 (2 * π)
    have h2 : ContDiffOn ℝ ∞ (fun z : ℝ × ℝ => ((0 : ℝ), z)) {z | ψ z < d.δ} :=
      (contDiff_const.prodMk contDiff_id).contDiffOn
    have h3 := (h1.comp h2 (fun z hz => hz)).div_const (2 * π)
    refine h3.congr (fun z _ => ?_)
    simp [mean]
  obtain ⟨F, hF, hFeq⟩ := radial_profile hsm (fun z _ t => mean_turn d.β 0 t z)
  exact ⟨F, hF, fun y hy => by rw [hl y hy]; exact hFeq y.2 (mem_domain.1 hy)⟩

/-- The first conclusion of companion 18. -/
public theorem hasRadialForce {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}
    (hd : IsBoozerDisk U B p d) : d.HasRadialForce := by
  have hf := force_balance hd
  have hav := averaged_of_force hd hf
  exact { force := hf, averaged := hav, combined := combined_of_averaged hd hav,
          mean_profile := mean_profile_of hd (mean_l_indep hd hf hav) }

end DiskRadial
end QS
