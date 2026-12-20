module

public import QS.Defs.FlatCollar

/-! Lane M310, B4.5.0 of M280 proofs/B4.5 §2 (reduction): a slab without departure gives the
continuation. -/

public section

namespace QS.FlatCollar

open Set

/-- **B4.5.0.** If the departure vanishes on some slab `D_τ`, `τ > 0`, the rotation match
continues across the join. -/
theorem continues_of_F_eq_zero {d : FlatCollar} (hv : d.Valid)
    (h : ∃ τ ∈ Ioc 0 d.ε, d.F τ = 0) :
    FrontierSetting.Continues d.V d.s d.I d.Z d.o d.e d.t₀ := sorry

end QS.FlatCollar

end
