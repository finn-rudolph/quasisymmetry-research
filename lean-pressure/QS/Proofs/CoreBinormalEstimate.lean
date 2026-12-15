module

public import QS.Proofs.CoreBinormalFrame
public import QS.Proofs.CoreVariationBound

/-! The uniform jet estimate X154/rank_one (14) (lane M256, companion 38). **Open.**

Notation of M247: `pds l f = ∂^l f` (Cartesian), `comp X k` the components, and
`jetNorm m X Y = Σ_{|l| ≤ m} Σₖ |∂^l Zₖ|` over the six components of `(X, Y) = (U, V)`.
`binormalField B p = (B × ∇H)/|B × ∇H|` is the frame field `L = T × N` of the source near the
core, where `N` is the unit vector along `c - (c·T)T`, `c = ∇H`; it equals `e` on the core.

`jet_estimate` is X154/rank_one (14) for `m = 4` and `m = 5`:

* `|∇^{m+1} u| ≤ C |j^m(U, V)|` for `m = 4, 5`;
* `|L(∇^5 U)| ≤ C |j^5(U, V)|`.

**What it needs.** Only the local identities X154 (2), (4), (7) of M247 (under `Setting`),
the core algebra (13) (`IsKernelFrame`, proved in `CoreBinormalFrame`), compactness of the
circle and continuity of the coefficients. No flatness, no filling, no sublevels.

**Route of the source.** Freeze coefficients at a point near the core, as in X154/continuation
§3 (8)–(9). The three operators `B·∇`, `Δ`, `(c·∇)S` on homogeneous polynomials of degree
`m + 1` have common kernel zero at core points: a kernel element depends only on the two
transverse variables, is harmonic, and by (13) the third condition is `c₀ δ ∂ₓ²∂_y = 0`,
injective on the span of `(x ± iy)^{m+1}` for `m ≥ 2`. A bounded left inverse persists near the
compact core. For the second bound write `U = (u/c_n) N + z L` (`B·U = 0`); the divergence row
of (2) gives `Lz` from `∇u` and zero-order data, and `m` derivatives commuted past `L` cost
`j^m z`.

**Shared with 37.** The frozen-coefficient step and the persistence of a bounded left inverse
are the same technique as 37's (8)–(9); the symbol differs (37 inverts the trace system
(10)–(11) on cubics and needs a nonzero binormal entry, which fails here). 37's (8) itself and
its Carleman estimate (12) are not used by 38.

**How it is used.** `varU_eq_zero_of_estimates` (`CoreBinormalLimit`): `m = 4` makes
`u_5 = 0` in the normalized limit (15); `m = 5` with the second bound gives `|Le| ≤ C` in the
periodicity step before (17). -/

public section

namespace QS.CoreBinormal

open scoped ContDiff Topology
open QS.CoreVariation

/-- The unit binormal frame field `L = (B × ∇H)/|B × ∇H|` of X154/rank_one. -/
@[expose] noncomputable def binormalField (B : E3 → E3) (p : E3 → ℝ) (y : E3) : E3 :=
  ‖cross (B y) (gradient (totalPressure B p) y)‖⁻¹ •
    cross (B y) (gradient (totalPressure B p) y)

/-- The conclusion of X154/rank_one (14) on `V` for `m = 4, 5`, with one uniform constant. -/
@[expose] def HasJetEstimate (V : Set E3) (B K : E3 → E3) (p : E3 → ℝ) (o e : E3) : Prop :=
  ∃ C : ℝ, ∀ y ∈ V,
    (∀ m : ℕ, 4 ≤ m → m ≤ 5 → ∀ l : List (Fin 3), l.length = m + 1 →
      |pds l (varu B K p o e) y| ≤ C * jetNorm m (varU B K o e) (varV B o e) y) ∧
    ∀ l : List (Fin 3), l.length = 5 → ∀ k : Fin 3,
      |∑ i : Fin 3, binormalField B p y i * pds (i :: l) (comp (varU B K o e) k) y| ≤
        C * jetNorm 5 (varU B K o e) (varV B o e) y

/-- **X154/rank_one (14)** for `m = 4, 5` on a neighborhood of the core. Open. -/
theorem jet_estimate {W₀ Γ : Set E3} {B K : E3 → E3} {p Ψ : E3 → ℝ} {o e : E3} {r c : ℝ}
    (hS : Setting W₀ B K p) (hΓ : IsAxisCircle Γ o e r) (hΓW₀ : Γ ⊆ W₀) (hc : 0 < c)
    (hframe : ∀ x ∈ Γ, IsKernelFrame B K p Ψ o e r c x) :
    ∃ W₁ : Set E3, IsOpen W₁ ∧ Γ ⊆ W₁ ∧ W₁ ⊆ W₀ ∧ HasJetEstimate W₁ B K p o e := sorry

end QS.CoreBinormal
