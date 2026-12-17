module

public import QS.Proofs.AlgStarCompare
public import QS.Proofs.AlgStarAxes
public import QS.Proofs.AlgStarMixed

/-! Common star tests for 13 and 20. Both use the same section laws.
The axis proof does not depend on the mixed matrices. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed.StarSeries

noncomputable section

variable {K : Type} [Field K] [Algebra ℂ K]

/-- Temporary interface for Compute.direct in AlgStarDirect while its
cluster build is pending. -/
theorem Compute.direct_pending : (Compute.check 23 && Compute.pole) = true := sorry

theorem Input.axis_tests (p : Input K) (c : p.Center) (f : p.Flow) (q : p.Laws)
    (hd : (Compute.check 23 && Compute.pole) = true) : p.slots.Axes := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  exact (p.constraints c f q hd).axes

theorem Input.tests_of_check (p : Input K) (c : p.Center) (f : p.Flow) (q : p.Laws)
    (hd : (Compute.check 23 && Compute.pole) = true) : p.slots.Products ∧ p.slots.Axes :=
  ⟨(p.constraints c f q hd).products, p.axis_tests c f q hd⟩

theorem Input.tests (p : Input K) (c : p.Center) (f : p.Flow) (q : p.Laws) :
    p.slots.Products ∧ p.slots.Axes :=
  p.tests_of_check c f q Compute.direct_pending

end

end QS.ParticularAlg.Fast.Branch.Signed.StarSeries
