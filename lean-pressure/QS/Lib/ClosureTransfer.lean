module

public import Mathlib.Analysis.Calculus.ContDiff.Defs
import Mathlib.Analysis.Calculus.ContDiff.FTaylorSeries

/-! Lemma Cl of M286 `J2_leanready.md` §0.4 (closure transfer).

If two `Cᵐ` functions on an open set `W` agree on the open set `W ∩ U`, then their iterated
derivatives up to order `m` agree on `W ∩ closure (W ∩ U)`. At the join this replaces every
one-sided limit from the known side by a statement about two-sided smooth functions. -/

public section

namespace QS

open Set

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F]
  [NormedSpace ℝ F]

/-- The iterated derivative of a `Cᵐ` function on an open set is continuous there. -/
theorem continuousOn_iteratedFDeriv_of_isOpen {W : Set E} {g : E → F} {m : ℕ}
    (hW : IsOpen W) (hg : ContDiffOn ℝ m g W) : ContinuousOn (iteratedFDeriv ℝ m g) W :=
  (hg.continuousOn_iteratedFDerivWithin le_rfl hW.uniqueDiffOn).congr
    fun _ hx => (iteratedFDerivWithin_of_isOpen m hW hx).symm

/-- **Lemma Cl.** Agreement on an open part passes, with all derivatives, to its closure. -/
theorem iteratedFDeriv_eqOn_closure {W U : Set E} {g h : E → F} {m : ℕ}
    (hW : IsOpen W) (hU : IsOpen U) (hg : ContDiffOn ℝ m g W) (hh : ContDiffOn ℝ m h W)
    (heq : EqOn g h (W ∩ U)) :
    EqOn (iteratedFDeriv ℝ m g) (iteratedFDeriv ℝ m h) (W ∩ closure (W ∩ U)) := by
  have hs : EqOn (iteratedFDeriv ℝ m g) (iteratedFDeriv ℝ m h) (W ∩ U) := fun x hx =>
    ((Filter.eventuallyEq_of_mem ((hW.inter hU).mem_nhds hx) heq).iteratedFDeriv ℝ m).eq_of_nhds
  exact hs.of_subset_closure
    ((continuousOn_iteratedFDeriv_of_isOpen hW hg).mono inter_subset_left)
    ((continuousOn_iteratedFDeriv_of_isOpen hW hh).mono inter_subset_left)
    (subset_inter inter_subset_left subset_closure) inter_subset_right

/-- Lemma Cl for the first derivative. -/
theorem fderiv_eqOn_closure {W U : Set E} {g h : E → F}
    (hW : IsOpen W) (hU : IsOpen U) (hg : ContDiffOn ℝ 1 g W) (hh : ContDiffOn ℝ 1 h W)
    (heq : EqOn g h (W ∩ U)) :
    EqOn (fderiv ℝ g) (fderiv ℝ h) (W ∩ closure (W ∩ U)) := by
  have hs : EqOn (fderiv ℝ g) (fderiv ℝ h) (W ∩ U) := fun x hx =>
    (Filter.eventuallyEq_of_mem ((hW.inter hU).mem_nhds hx) heq).fderiv_eq
  exact hs.of_subset_closure
    ((hg.continuousOn_fderiv_of_isOpen hW le_rfl).mono inter_subset_left)
    ((hh.continuousOn_fderiv_of_isOpen hW le_rfl).mono inter_subset_left)
    (subset_inter inter_subset_left subset_closure) inter_subset_right

end QS
