module

public import QS.Proofs.AlgFastBranchSecondary
public import QS.Proofs.AlgFastBranchArrive

/-! Select the desired invariant curve on the signed surface and
produce the fast frame, starting from the principal directions. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

open Pressure

noncomputable section

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}
  {u : Signed (polar h)} {χ : u.horizon →ₐ[ℂ] ℂ} {f : u.Regular}

/-- The regular polar formulas of X153 H in the p chart. -/
theorem accelerations (u : Signed (polar h)) :
    (polar h).D (polar h).a ∈ u.horizon ∧ (polar h).D u.s ∈ u.horizon := sorry

/-- Signed monomial reduction for N/(Gp⁵) from X153 S. -/
theorem signed_lift (u : Signed (polar h)) :
    ∃ m F, u.Lifted (residual d s) m F := sorry

/-- Evaluate the two polar equations at the five types of section
points. All other components vanish by the elementary rates. -/
theorem at_site (f : u.Regular) (g : u.Site χ) :
    χ (f.δ u.a₀) = 0 ∧ χ (f.δ u.s₀) = 0 := sorry

/-- X153 end2, restricted to the forbidden tangent directions.
The last implication in the middle case comes from R and δW. -/
theorem at_vector {e : Equilibrium f χ} {hs : OnSurface (polar h)}
    {r : ℂ} (v : TestVector e hs r) : Entries v := sorry

theorem path (f : u.Regular) (hs : OnSurface (polar h)) (hv : PoleBound (residual d s))
    (g : u.Site χ) :
    ∃ (K : Type) (_ : Field K) (_ : Algebra ℂ K), Nonempty (Path f χ (residual d s) K) := by
  have e : Equilibrium f χ := ⟨g,(at_site f g).1,(at_site f g).2⟩
  exact e.path hs (fun _ => at_vector) hv (signed_lift _)

theorem select (hs : OnSurface (polar h))
    (hv : PoleBound (residual d s)) (g : u.Star χ) : HasFrame d s := by
  have f : u.Regular := ⟨u.horizon.algebraMap_mem (d.profiles.n : ℂ),
    (accelerations u).1,(accelerations u).2⟩
  obtain ⟨K,hK,hA,⟨p⟩⟩ := path f hs hv (.inl g)
  rcases p.first g with l|⟨ψ,hψ⟩
  · exact l.arrive f.val hs
  obtain ⟨L,hL,hB,⟨q⟩⟩ := path f hs hv (.inr hψ)
  exact (q.second hψ).arrive f.val hs

end

end QS.ParticularAlg.Fast.Branch.Signed
