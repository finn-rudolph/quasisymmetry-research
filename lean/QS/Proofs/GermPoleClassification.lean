module

public import QS.Proofs.GermPoleBridge
public import QS.Proofs.GermPoleRowSound
public import QS.Proofs.GermPoleRegular
public import QS.Proofs.GermPoleTypeII
public import QS.Proofs.GermPolePolar

namespace QS.GermPole
open TStar HahnSeries
open GermCell (ofChart parameter)
noncomputable section

/-- Dispatch at the orders of x and ℓ. The normalization only takes a root of the
leading coefficient of t, and leaves the integer Laurent parameter unchanged. -/
public theorem germ_of_comparisons (checks : Comparisons) : GermPoleCells := by
  intro k hk K _ _ _ ψ V hg
  let := charZero_of_injective_ringHom (algebraMap ℂ K).injective
  let := charZero_of_injective_ringHom (C : K →+* LaurentSeries K).injective
  let s := ofChart k ψ
  have hs := GermCell.ofChart_solves k ψ hg.2.1 hg.2.2.2
  let n := s.t.order
  have ho : s.t.orderTop = n := (order_eq_orderTop_of_ne_zero hs.tn).symm
  have hn : 0 < n := WithTop.coe_lt_coe.mp (ho ▸ hg.2.2.2)
  obtain ⟨κ,hκ,ht⟩ := GermCell.exists_scale ho hn
  let g : Frame K := {
    s := s, hs := hs, rows := rows_vanish k ψ hg checks
    param := fun i => algebraMap ℂ K (parameter k i), hparam := fun _ => rfl
    dl := (map_ne_zero _).mpr (left_ne_zero_of_mul hk)
    hf := (map_ne_zero _).mpr (right_ne_zero_of_mul hk)
    theta := rfl, n := n, hn := hn, κ := κ, hκ := hκ, ot := ho, atT := ht }
  have cells : g.BoundedCell ∨ g.WallCell ∨ g.IICell ∨ g.PolarCell := by
    rcases le_or_gt 0 g.s.x.orderTop with hx | hx
    · rcases le_or_gt 0 g.s.l.orderTop with hl | hl
      · exact (g.regular hx hl).elim Or.inl (fun hw => Or.inr (Or.inl hw))
      · exact Or.inr (Or.inr (Or.inl (g.typeII hx hl)))
    · exact Or.inr (Or.inr (Or.inr (g.polar hx)))
  simpa only [map_pow, map_mul, map_add, map_sub, map_ofNat, map_one,
    GermCell.constant_value, Frame.BoundedCell, Frame.WallCell, Frame.IICell, Frame.PolarCell,
    g, s, ofChart, parameter] using cells

end
end QS.GermPole
