module

public import QS.Proofs.CoreFormalInput

/-! The all-orders argument of X154/circle (80)–(83), on the abstract input (lane M257).

* `CoreFormal.first_order_step`: X154/circle "First order", the case `m = 1`, with `h = 0` on
  the core. Conclusion `K − R = O_2`.
* `CoreFormal.higher_order_step`: X154/circle "Higher orders and the resonant defect", one step
  `m ≥ 2` of the induction on the pair `K − R = O_m`, `h = O_{m−1}`.
* `CoreFormal.all_orders`: the induction itself, proved from the two steps. -/

namespace QS

namespace CoreFormal

open scoped ContDiff

variable {U Γ : Set E3} {o n : E3} {r : ℝ} {B K : E3 → E3} {Ψ h : E3 → ℝ} {Φ : ℝ → E3 → E3}

/-- X154/circle, "First order, without assuming rotational linear data". From the rows (81),
the azimuthal row of (80) and divergence, the first-order part of `K − R` is `f(φ) x e_y`.
The linearized return of the action gives `⟨f⟩ = 0`, and (82) in degree zero gives
`f' = −2 a f`, so `f = 0`. The defect does not enter since `h = 0` on the core. -/
public theorem first_order_step (hin : Input U Γ o n r B K Ψ h Φ) :
    VanishesToOrder Γ (K - rotationField o n) 2 := sorry

/-- X154/circle, "Higher orders and the resonant defect", one step at `m ≥ 2`. From the same rows
the degree-`m` part of `K − R` is `f(φ) x^m e_y` with `⟨f⟩ = 0`, and the degree-`(m−1)` part
`p` of `h` satisfies `(∂_φ + L) p = 0`, `⟨p⟩ = 0` and (83). The analysis of each nonzero
angular mode then kills the modes of `p` and `f`. -/
public theorem higher_order_step (hin : Input U Γ o n r B K Ψ h Φ) {m : ℕ} (hm : 2 ≤ m)
    (hK : VanishesToOrder Γ (K - rotationField o n) m) (hh : VanishesToOrder Γ h (m - 1)) :
    VanishesToOrder Γ (K - rotationField o n) (m + 1) ∧ VanishesToOrder Γ h m := sorry

/-- The value of `h` on the core is the case `m = 1` of the defect's order. -/
theorem defect_order_one (hin : Input U Γ o n r B K Ψ h Φ) : VanishesToOrder Γ h 1 := by
  intro x hx j hj
  obtain rfl : j = 0 := by omega
  ext v
  simp [hin.core_defect x hx]

/-- The induction of X154/circle: `K − R = O_m` and `h = O_{m−1}` for every `m ≥ 2`. -/
theorem orders (hin : Input U Γ o n r B K Ψ h Φ) (m : ℕ) :
    VanishesToOrder Γ (K - rotationField o n) (m + 2) ∧ VanishesToOrder Γ h (m + 1) := by
  induction m with
  | zero => exact ⟨first_order_step hin, defect_order_one hin⟩
  | succ m ih =>
    have := higher_order_step hin (m := m + 2) (by omega) ih.1 (by simpa using ih.2)
    simpa [Nat.add_assoc] using this

/-- Formal rotation and flatness of the defect on the abstract input. -/
public theorem all_orders (hin : Input U Γ o n r B K Ψ h Φ) :
    ∀ x ∈ Γ, ∀ m : ℕ, iteratedFDeriv ℝ m (K - rotationField o n) x = 0 ∧
      iteratedFDeriv ℝ m h x = 0 := by
  intro x hx m
  exact ⟨(orders hin m).1 x hx m (by omega), (orders hin m).2 x hx m (by omega)⟩

end CoreFormal

end QS
