module

public import QS.Proofs.TransverseInvPath

/-! Companion 13. Remaining local computations on the algebraic curve.
The profiles use the frozen indexing, so 3 c₃₀ = H₂₂ and d = 2-e. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField

noncomputable section

variable [CharZero LField] {z : Jet LField} {J u : LField} {o : LField → ℚ} {θ σ : ℚ}

/-- X157/poles, finite nonzero curvature. -/
theorem Path.unit_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K = 0) :
    OrdGe o z.X 0 ∧ OrdGe o z.p 0 ∧ OrdGe o z.T 0 := sorry

/-- X157/poles, zero-place tests, allowing the d = 2 small residue. -/
theorem Path.zero_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : 0 < o z.K) :
    OrdGe o z.G 0 ∧ (AtZero z o ∨
      (z.c.e = 0 ∧ ∃ q : ℚ, 0 < q ∧ OrdGe o z.G q)) := sorry

/-- X157/bounded. The raw rows are available as h.system.row42 and .row40. -/
theorem Path.bounded_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K < 0)
    (b : Bounded z o) : z.c.higher 2 2 = z.c.e / 4 ∧ OrdGe o z.T 0 ∧
    OrdGe o z.X (-o z.K/2) ∧ OrdGe o (z.p-z.X) (-o z.K/2) := sorry

/-- X157/poles, fast and linear. Excludes the mixed linear profile. -/
theorem Path.unbounded_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K < 0)
    (b : ¬ Bounded z o) : Fast z o ∨ ∃ y : ℝ, LinearEnd z o y := sorry

/-- X157/linear through the indicated terms at the two allowed ends.
The lifted coefficients must be common to every place. -/
theorem Path.lift_test (h : Path z) (m : Moving z) {y : ℝ} (a : AllLinear z y) :
    ∃ w, Common w z y := sorry

end

end QS.RankTransverse.V
