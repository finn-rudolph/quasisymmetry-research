module

public import QS.Defs.IsodynamicReference
public import QS.Defs.FamilyTranslation

/-! Lane M317. M287 §1.3 A3: the transfer of a finite flux order from the family time to the
normal of the averaged reference. Open; see `swarm/M317/result.md`. -/

public section

namespace QS.IsoJoin

/-- **M287 §1.3 A3 (order transfer).** On a valid join with a smooth joint family on the
whole band, if the label derivatives of `|B|²` at fixed lifted angles fail to be constant at
some finite order, then for an adapted reference whose spatial jets match on the joining leaf
the squared reference strength `Λ` has an exact first nonconstant order `j ≥ 1` along the
reference normal `X`.

Paper proof (M287 §1.3 A3, accepted in outline by its referee): let `n₀` be the least failed
order (`n₀ ≥ 1` by `leaves.constant`); `Λ = ‖B_*‖²` on `U` and `B, B_*` agree to all orders on
`S` (`Jets`), so `X^i Λ = X^i |B|²` on `S`; `X` agrees to all orders on `S` with
`a(s)⁻¹ Y` for a field `Y` with `Y s = 1` (`Jets`, `radial`), and in the family variables
`Y^i F̃ - ∂_t^i F̃` vanishes to order `n₀ - i + 1` at `t₀` for `i ≤ n₀`; the triangular change
`X^i = a^{-i} Y^i + Σ_{m<i} c_{i,m}(s) Y^m` gives `j = n₀`. -/
theorem exactOrder_of_family {d : IsoJoin} (ok : d.Valid) {X : ℝ → ℝ × ℝ → E3}
    (fam : IsJointFamily d.V d.B d.s d.I X) (ord : ∃ n, ¬ HasFluxStrengthJet d.B X d.t₀ n)
    {α : ℝ → ℝ} {U : Set E3} (ha : d.Adapted α U) (jets : d.Jets α) :
    ∃ j, d.ExactOrder α j := sorry

end QS.IsoJoin
