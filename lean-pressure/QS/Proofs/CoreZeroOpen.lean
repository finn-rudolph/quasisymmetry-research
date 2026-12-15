module

public import QS.Proofs.CoreZeroReduction
public import QS.Proofs.CoreZeroControl
import QS.Proofs.CoreZeroPropagate

/-! X196. Remaining analytic inputs to the zero-Hessian proof.
Each statement is local to a specific step of X168. -/

public section

namespace QS.CoreZero.Background

variable {b : Background} {W : Set E3} {t : ℝ}

/-- X168/orbit (O3). Local L² recovery at levels 6 and 16. -/
theorem fit_recovery (hw : b.Ready W) :
    ∃ V C, b.Ready V ∧ b.Recovery V C := sorry

/-- X168/orbit (O4)–(O5). No critical point selection here. -/
theorem first_descent {C : ℝ} (hw : b.Ready W) (recov : b.Recovery W C) :
    ∃ V D, V ⊆ W ∧ b.Ready V ∧ b.FirstGain V D := sorry

theorem fit_descent (hw : b.Ready W) :
    ∃ V, b.Ready V ∧ b.SmallFit V ∧ ∀ t, b.InactiveRigid V t := by
  obtain ⟨T, C, ht, hr⟩ := fit_recovery hw
  obtain ⟨V, D, sub, hv, hg⟩ := first_descent ht hr
  have recov : b.Recovery V C :=
    ⟨hr.pos, fun z hz => hr.low z (sub hz), fun z hz => hr.value z (sub hz),
      fun z hz => hr.linear z (sub hz), fun z hz => hr.quadratic z (sub hz)⟩
  exact ⟨V, hv, recov.square hg hv, recov.fixed hv⟩

/-- X154/flat_record with the rank-zero changes. Includes the small
open arcs of nonzero speed and all the comparisons (R1). -/
theorem support_arcs (hw : b.Ready W) (hs : b.SmallFit W) (hn : b.NoShell t) :
    ∃ D c, b.Arcs W t D c := sorry

/-- X168/orbit (O6)–(O8) on the selected orbits, including degree
16 dominance for the particular functional Π₁₆. -/
theorem critical_gain (hw : b.Ready W) (hs : b.SmallFit W) : b.Descent W := sorry

/-- X154/flat (73)–(75), differentiated shear and Laplacian with
frozen fitted jets. Only the indicated transverse slots of (R8). -/
theorem differentiated_traces (hw : b.Ready W) (hs : b.SmallFit W) :
    b.Traces W := sorry

/-- X168/amplitude (A1)–(A2), with quantitative lower rows,
rigid covariance, and the two derivatives of the angular slot.
The working tube may be shrunk before support selection. -/
theorem pressure_elimination (hw : b.Ready W) (hs : b.SmallFit W)
    : ∃ V, V ⊆ W ∧ IsOpen V ∧ b.Γ ⊆ V ∧ ∃ w, b.Estimates V w := sorry

theorem exclude (ha : MagneticTimeAnalytic) (b : Background) (W : Set E3) (t : ℝ)
    (hw : b.Ready W) (hn : b.NoShell t) : False := by
  obtain ⟨V, hv, hs, hi⟩ := fit_descent hw
  obtain ⟨T, sub, op, around, he⟩ := pressure_elimination hv hs
  have ht := hv.restrict op around sub
  have hf := hs.restrict op around
  exact contradiction ht hn (support_arcs ht hf hn) ((hi t).restrict sub)
    (propagate ha ht hn) (critical_gain ht hf) (differentiated_traces ht hf) he

end QS.CoreZero.Background
