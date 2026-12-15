module

public import QS.Proofs.CoreZeroReduction
public import QS.Proofs.CoreZeroControl
public import QS.Proofs.CoreZeroRecovery
public import QS.Proofs.CoreZeroCombine
public import QS.Proofs.CoreZeroRealize
import QS.Proofs.CoreZeroPropagate

/-! X196. Remaining analytic inputs to the zero-Hessian proof.
Each statement is local to a specific step of X168. -/

public section

namespace QS.CoreZero.Background

variable {b : Background} {W : Set E3} {t : ℝ}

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

/-- Local trace estimate and its use at a touching quadratic in X. -/
theorem local_layer (hw : b.Ready W) (hs : b.SmallFit W) (hn : b.NoShell t) :
    ∃ u C, u ≤ t ∧ b.Layer u C := sorry

/-- The pointwise estimates from X154/flat_record with the rank-zero
changes. Only one support orbit per scale is needed. -/
theorem support_records (hw : b.Ready W) (hs : b.SmallFit W) (hn : b.NoShell t) :
    b.Records t := by
  obtain ⟨_,_,hl,h⟩ := local_layer hw hs hn
  exact h.records hw hn hl

theorem support_arcs (ha : MagneticTimeAnalytic) (hw : b.Ready W)
    (hs : b.SmallFit W) (hn : b.NoShell t) : ∃ D c, b.Arcs W t D c :=
  (support_records hw hs hn).arcs ha hw

/-- X168/orbit (O6)–(O8) on the selected orbits, including degree
16 dominance for the particular functional Π₁₆. -/
theorem critical_gain (hw : b.Ready W) (hs : b.SmallFit W) : b.Descent W := sorry

/-- Contracted (R8) by commuting the moving frame on NΨ and LΨ. -/
theorem differentiated_traces (hw : b.Ready W) (hs : b.SmallFit W) :
    b.Traces W := by
  intro p hc v
  let c : Frame := ⟨b, W, hw, hs, p, hc⟩
  exact ⟨c.coeff, c.trace_bounds v⟩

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
  exact contradiction ht hn (support_arcs ha ht hf hn) ((hi t).restrict sub)
    (propagate ha ht hn) (critical_gain ht hf) (differentiated_traces ht hf) he

end QS.CoreZero.Background
