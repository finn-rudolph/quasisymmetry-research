module

public import QS.Proofs.AlgStarTests
public import QS.Proofs.AlgStarPath

/-! Apply the common star tests to the actual germs of 20. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed.Path

open StarSeries

noncomputable section

variable {K : Type} [Field K] [Algebra ℂ K] {d : PressureData} {J : Set ℝ}
    {s : ℝ} {h : Chart d J s} {u : Signed (polar h)}
    {χ : u.horizon →ₐ[ℂ] ℂ} {f : u.Regular} (p : Path f χ (residual d s) K)

/-- X276, Path.n_reduced in AlgStarN. -/
theorem n_reduced_pending (hf : p.sectionInput.Flow) :
    ∃ c : K, c ≠ 0 ∧ p.nSeries = PowerSeries.C c * p.sectionInput.residual := sorry

theorem star_constraints (g : u.Star χ)
    (hn : ∃ c : K, c ≠ 0 ∧ p.nSeries = PowerSeries.C c * p.sectionInput.residual)
    (hd : (Compute.check 23 && Compute.pole) = true) :
    Constraints p.slots p.sectionInput.d p.sectionInput.h :=
  p.sectionInput.constraints (p.section_center g) p.section_flow (p.section_laws g hn) hd

theorem star_axes (g : u.Star χ)
    (hn : ∃ c : K, c ≠ 0 ∧ p.nSeries = PowerSeries.C c * p.sectionInput.residual)
    (hd : (Compute.check 23 && Compute.pole) = true) : p.slots.Axes :=
  p.sectionInput.axis_tests (p.section_center g) p.section_flow (p.section_laws g hn) hd

end

end QS.ParticularAlg.Fast.Branch.Signed.Path
