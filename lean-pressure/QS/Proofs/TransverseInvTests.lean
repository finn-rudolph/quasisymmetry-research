module

public import QS.Proofs.TransverseInvPath
public import QS.Proofs.TransverseInvBranches
public import QS.Proofs.TransverseInvSmall
public import QS.Proofs.TransverseInvTerminal
public import QS.Proofs.TransverseInvDecay
import Mathlib.Tactic.Ring

/-! Companion 13. Remaining local computations on the algebraic curve.
The profiles use the frozen indexing, so 3 c₃₀ = H₂₂ and d = 2-e. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField

noncomputable section

variable [CharZero LField] {z : Jet LField} {J u : LField} {o : LField → ℚ} {θ σ : ℚ}

/-- X157/poles, finite nonzero curvature. -/
theorem Path.unit_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K = 0) :
    OrdGe o z.X 0 ∧ OrdGe o z.p 0 ∧ OrdGe o z.T 0 := by
  rcases p.unit_cases h.Q hk with good|⟨x,a,i,w⟩|⟨t,x,r⟩
  · exact good
  · exact (p.small_absurd h.Q h.C hk a x w).elim
  · exact (Resonant.absurd ⟨p,hk,t,x,r⟩ h.Q h.C h.M h.N).elim

/-- X157/poles, zero-place tests, allowing the d = 2 small residue. -/
theorem Path.zero_bounds (h : Path z) (p : PlaceData z o J u θ σ) (hk : 0 < o z.K) :
    OrdGe o z.G 0 ∧
    ((θ ≤ o z.K ∧ ∃ I, I^2 = -1 ∧ OrdGe o (z.K*z.X-I) (o z.K)) ∨
      (z.c.e = 0 ∧ ∃ q : ℚ, 0 < q ∧ OrdGe o z.G q)) := sorry

theorem Path.zero_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : 0 < o z.K) :
    OrdGe o z.G 0 ∧ (AtZero z o ∨
      (z.c.e = 0 ∧ ∃ q : ℚ, 0 < q ∧ OrdGe o z.G q)) := by
  obtain ⟨a,b⟩ := h.zero_bounds p hk
  exact ⟨a,b.imp_left (fun ⟨t,_,i,x⟩ => p.at_zero hk t i x)⟩

/-- X157/bounded. The raw rows are available as h.system.row42 and .row40. -/
theorem Path.bounded_decay (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K < 0)
    (b : Bounded z o) :
    OrdGe o z.X (-o z.K/2) ∧ OrdGe o (z.p-z.X) (-o z.K/2) := sorry

theorem Path.bounded_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K < 0)
    (b : Bounded z o) : z.c.higher 2 2 = z.c.e / 4 ∧ OrdGe o z.T 0 ∧
    OrdGe o z.X (-o z.K/2) ∧ OrdGe o (z.p-z.X) (-o z.K/2) := by
  obtain ⟨x,l⟩ := h.bounded_decay p hk b
  exact ⟨p.decay h.C hk x l,p.bounded_spin hk x l,x,l⟩

/-- X157/poles and fast, bounded tilt with unbounded relative speed. -/
theorem Path.fast_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K < 0)
    (x : OrdGe o z.X 0) (l : ¬ OrdGe o (z.p-z.X) 0) :
    (z.c.e = 2 ∨ z.c.e = 23/8) ∧ OrdGe o z.T 0 ∧ θ = -o z.K/2 ∧ Higher o z.X 0 := sorry

/-- X157/poles and linear, unbounded tilt. Includes the exclusion of the
mixed profile. -/
theorem Path.linear_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K < 0)
    (x : ¬ OrdGe o z.X 0) : ∃ y : ℝ, LinearEnd z o y := sorry

theorem Path.unbounded_test (h : Path z) (p : PlaceData z o J u θ σ) (hk : o z.K < 0)
    (b : ¬ Bounded z o) : Fast z o ∨ ∃ y : ℝ, LinearEnd z o y := by
  by_cases x : OrdGe o z.X 0
  · obtain ⟨e,t,a,y⟩ := h.fast_test p hk x (fun l => b ⟨x,l⟩)
    exact Or.inl ⟨e,t,p.fast_tilt hk a y t,OrdGe.of_eq (by rw [p.speed_order hk.ne,a]; ring)⟩
  exact Or.inr (h.linear_test p hk x)

/-- X157/linear through the indicated terms at the two allowed ends.
The lifted coefficients must be common to every place. -/
theorem Path.lift_test (h : Path z) (m : Moving z) {y : ℝ} (a : AllLinear z y) :
    ∃ w, Common w z y := sorry

end

end QS.RankTransverse.V
