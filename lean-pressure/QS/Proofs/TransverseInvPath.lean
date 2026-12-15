module

public import QS.Proofs.TransverseInvCorrect
public import QS.Proofs.TransverseInvPlaceData
public import QS.Proofs.TransverseInvConic
public import QS.Proofs.TransverseInvLift

/-! Companion 13. The moving state, retaining the real formal germ and
the last two V equations. Nontrivial restrictions of ambient orders give
the usual one-variable power rule after the algebraic orbit step. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField PowerSeries

noncomputable section

variable [CharZero LField] {z : Jet LField} {J : LField} {o : LField → ℚ}

structure Path (z : Jet LField) : Prop extends Correct z where
  origin : ∃ w : Jet ℝ⟦X⟧, Germ w ∧ z = complexJet w
  changeK : z.D z.K ≠ 0
  closed : IsDerivOn z.orbit z.D

theorem Germ.path {w : Jet ℝ⟦X⟧} (hw : Germ w) (hk : w.D w.K ≠ 0) :
    Path (complexJet w) := by
  have h := hw.correct
  refine ⟨h,⟨w,hw,rfl⟩,?_,h.orbit h.spin h.Q h.C⟩
  rw [← (maps_complex hw.diff).K, ← (maps_complex hw.diff).D]
  exact QS.TaylorField.realToLaurent_ne_zero hk

theorem Path.real (h : Path z) : z.G ∈ realSeries ∧ z.D = LaurentSeries.derivative ℂ := by
  obtain ⟨w,hw,rfl⟩ := h.origin
  refine ⟨⟨w.G,?_⟩,rfl⟩
  rw [Jet.G,map_add,map_pow,map_pow]
  rfl

theorem Path.moving (h : Path z) (hf : Finite z) : Moving z := by
  obtain ⟨w,_,rfl⟩ := h.origin
  exact ⟨h.toFlow,h.changeK,rfl,⟨w.K,rfl⟩,⟨w.X,rfl⟩,⟨w.p,rfl⟩,⟨w.T,rfl⟩,⟨w.r,rfl⟩,hf⟩

/-- X157/algebraic, transcendental norm exclusion at generic curvature. -/
theorem Path.norm_algebraic (h : Path z) (hj : J^2 = -1) :
    IsAlgebraic (z.base J) z.G := sorry

/-- X157/algebraic, tilt algebraicity in the algebraic-norm case. -/
theorem Path.tilt_algebraic (h : Path z) (hj : J^2 = -1)
    (hg : IsAlgebraic (z.base J) z.G) : IsAlgebraic (z.base J) z.X := sorry

theorem Path.algebraic (h : Path z) (hj : J^2 = -1) : Algebraic z J := by
  have g := h.norm_algebraic hj
  exact h.toFlow.algebraic h.changeK hj h.spin g (h.tilt_algebraic hj g)

theorem Path.place (h : Path z) (hj : J^2 = -1) (ho : Over o)
    (hnt : ∃ f ∈ z.curve J, f ≠ 0 ∧ o f ≠ 0) :
    ∃ u θ σ, PlaceData z o J u θ σ := by
  obtain ⟨u,θ,σ,d⟩ := curve_power (h.algebraic hj) h.toFlow hj h.closed h.changeK ho hnt
  exact ⟨u,θ,σ,d,ho,hj,h.toFlow,h.changeK,h.spin⟩

theorem Path.at_end (h : Path z) (hj : J^2 = -1) (ho : Over o) (hk : o z.K ≠ 0) :
    ∃ u θ σ, PlaceData z o J u θ σ := by
  have s : insert J z.states ⊆ z.curve J := IntermediateField.subset_adjoin ℝ _
  exact h.place hj ho ⟨z.K,s (by simp [Jet.states]),left_ne_zero_of_mul_eq_one h.unit,hk⟩

end

end QS.RankTransverse.V
