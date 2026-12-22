module

import QS.Statements.DefiniteBoozerDisk
import QS.Statements.RadialTransport
import QS.Statements.PressureRows
import QS.Statements.ClosedFrenetCircle

/-! Only the interfaces are tested. The paper results are explicit arguments. -/

namespace QS

-- From the rank-two output of 06, recover the disk and the rows of 19 on one family of pairs.
example (s17 : DefiniteBoozerDisk) (s18 : RadialTransport) (s19 : PressureRows)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ)
    (hf : IsAngularFilling U Γ B p s I)
    (hc : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    (hr : HasPrimitiveSignature Γ K Ψ 2 ε) :
    ∃ (u : DiskScale) (d e : BoozerDisk) (V : ℝ → ℝ) (c : TransportPairs),
      CoversCore U Γ s I Φ K Ψ F₀ A₀ ε u d ∧
      d.IsGaugeChange e V ∧ e.InGauge ∧
      IsBoozerDisk (u.dilate '' U) (u.field B) (u.pressure p) e ∧
      e.HasRadialForce ∧ e.HasRadialSplit c ∧
      (e.rowData c).RegularOn Set.univ ∧ (e.rowData c).CompatibleOn Set.univ ∧
      Pressure.P6 (e.rowData c) Set.univ ∧ Pressure.P5 (e.rowData c) Set.univ ∧
      Pressure.P4 (e.rowData c) Set.univ ∧ (∀ l : ℝ, Pressure.C (e.rowData c) 4 3 l = 0) ∧
      Pressure.HasIncrementsOn (e.rowData c) Set.univ := by
  obtain ⟨u, d, hd, hu⟩ := s17 U Γ B p s I hf Φ K Ψ A a F₀ A₀ Ψ₀ ε hc hr
  obtain ⟨e, V, he, hV, hg⟩ := (s18 _ _ _ _ hd).2.1
  obtain ⟨c, hs, hreg, hcomp, _, _, _, _, _, h6⟩ := s19.1 _ _ _ _ he hg
  exact ⟨u, d, e, V, c, hu, hV, hg, he, (s18 _ _ _ _ he).1, hs, hreg, hcomp, h6, h6.1,
    h6.1.1, fun l => (h6.1.2 l (Set.mem_univ l)).2.1, s19.2 _ _ hreg⟩

-- The gauge fixes the normalized axis pointwise.
example (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) (d e : BoozerDisk) (V : ℝ → ℝ)
    (he : IsBoozerDisk U B p e) (change : d.IsGaugeChange e V) : e.axis = d.axis := by
  funext l
  have h : (l, 0) ∈ e.domain := by
    refine ⟨Set.mem_univ _, ?_⟩
    simpa [BoozerDisk.disk, BoozerDisk.ψ, BoozerDisk.q] using he.flux_pos
  simpa [BoozerDisk.axis, BoozerDisk.turn, BoozerDisk.ψ, BoozerDisk.q, change.origin]
    using! (change.change (l, 0) h).1

-- Given constant curvature and torsion as in 29′, apply 08 to the disk's
-- own curve and frame before undoing the length scale in 30.
example (close : ClosedFrenetCircle) (U : Set E3) (B : E3 → E3) (p : E3 → ℝ)
    (d : BoozerDisk) (c : TransportPairs) (hd : IsBoozerDisk U B p d) (k τ : ℝ)
    (hk : ∀ l, (d.rowData c).k l = k) (ht : ∀ l, (d.rowData c).τ l = τ) :
    τ = 0 ∧ d.period = 2 * Real.pi / k ∧ ∃ o e, IsAxisCircle (Set.range d.axis) o e k⁻¹ := by
  have pos : 0 < k := (hk 0) ▸ hd.curvature_pos 0
  obtain ⟨hz, ⟨o, e, circle, _⟩, once⟩ := close.1 d.axis d.period k τ
    ⟨hd.closed_axis.period_pos, hd.closed_axis.periodic, hd.smooth_axis.of_le (by simp),
      hd.unit_speed, pos, hk, ht⟩
  exact ⟨hz, (once hd.closed_axis.injOn).1, o, e, circle⟩

end QS
