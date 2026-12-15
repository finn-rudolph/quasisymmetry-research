module

public import QS.Proofs.CoreBinormalFrame
public import QS.Proofs.CoreVariationBound
public import QS.Proofs.CoreBinormalDirectional
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! The uniform jet estimate X154/rank_one (14) (lanes M256 and X193, companion 38).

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
injective on the span of `(x ± iy)^{m+1}` for `m ≥ 3`. A bounded left inverse persists near the
compact core. For the second bound write `U = (u/c_n) N + z L` (`B·U = 0`); the divergence row
of (2) gives `Lz` from `∇u` and zero-order data, and `m` derivatives commuted past `L` cost
`j^m z`.

**Shared with 37.** The frozen-coefficient step and the persistence of a bounded left inverse
are the same technique as 37's (8)–(9); the symbol differs (37 inverts the trace system
(10)–(11) on cubics and needs a nonzero binormal entry, which fails here). 37's (8) itself and
its Carleman estimate (12) are not used by 38.

**How it is used.** `limiting_form` (`CoreBinormalLimit`): `m = 4` makes
`u_5 = 0` in the normalized limit (15); `m = 5` with the second bound gives `|Le| ≤ C` in the
periodicity step before (17). -/

public section

namespace QS.CoreBinormal

open scoped ContDiff Topology
open Filter Set QS.CoreVariation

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

theorem binormal_core {B K : E3 → E3} {p Ψ : E3 → ℝ} {o e x : E3} {r c : ℝ} {Γ : Set E3}
    (fr : IsKernelFrame B K p Ψ o e r c x) (hΓ : IsAxisCircle Γ o e r) (hx : x ∈ Γ)
    (hc : 0 < c) :
    rawL B p x ≠ 0 ∧ binormalField B p x = e := by
  have hr := hΓ.2.1
  have hpos : 0 < c * (c^2 * r^2) := by positivity
  have he : ‖rawL B p x‖ = c * (c^2 * r^2) := by
    rw [rawL_core fr hΓ hx, norm_smul, hΓ.1, mul_one, Real.norm_eq_abs, abs_of_pos hpos]
  refine ⟨norm_ne_zero_iff.mp (he ▸ hpos.ne'), ?_⟩
  change ‖rawL B p x‖⁻¹ • rawL B p x = e
  rw [he, rawL_core fr hΓ hx, smul_smul, inv_mul_cancel₀ hpos.ne', one_smul]

theorem binormal_estimate {W Γ : Set E3} {B K : E3 → E3} {p Ψ : E3 → ℝ} {o e : E3} {r c : ℝ}
    (hS : Setting W B K p) (hΓ : IsAxisCircle Γ o e r) (hΓW : Γ ⊆ W) (hc : 0 < c)
    (fr : ∀ x ∈ Γ, IsKernelFrame B K p Ψ o e r c x) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ y in 𝓝ˢ Γ, ∀ l : List (Fin 3), l.length = 5 → ∀ k : Fin 3,
      |dirB (binormalField B p) (pds l (comp (varU B K o e) k)) y| ≤
        C * jetNorm 5 (varU B K o e) (varV B o e) y := by
  let F := fun j : (Fin 5 → Fin 3) × Fin 3 =>
    dirB (binormalField B p) (pds (List.ofFn j.1) (comp (varU B K o e) j.2))
  obtain ⟨C, hC, hv⟩ := finite_uniform (Γ := Γ) F
    (f := jetNorm 5 (varU B K o e) (varV B o e)) (fun y => jetNorm_nonneg y) (by
      intro j
      apply uniform_domination (compact_circle hΓ) (fun y => jetNorm_nonneg y)
      intro x hx P hn hg
      apply hg.abs
      have hr := rawL_vanish (d := 2) hS hΓ hΓW hc fr hx hn j.2
        (l := (List.ofFn j.1).map unitVec) (by simp)
      rw [ds_pds] at hr
      have hi : ContinuousAt (fun y => ‖rawL B p y‖⁻¹) x :=
        ((rawL_smooth hS).continuousOn.continuousAt (hS.isOpen.mem_nhds (hΓW hx))).norm.inv₀
          (norm_ne_zero_iff.mpr (binormal_core (fr x hx) hΓ hx hc).1)
      have hh := hr.mul hi
      rw [mul_zero] at hh
      refine hh.congr (.of_forall fun y => ?_)
      simp only [F, ← fderiv_eq_dirB, binormalField, map_smul, smul_eq_mul, rawL])
  refine ⟨C, hC, hv.mono fun y hy l hl k => ?_⟩
  obtain ⟨a, ha⟩ : ∃ a : Fin 5 → Fin 3, List.ofFn a = l := by
    have he : ∃ a : Fin l.length → Fin 3, List.ofFn a = l := ⟨l.get, List.ofFn_get l⟩
    rwa [hl] at he
  rw [← ha]
  exact hy (a, k)

/-- **X154/rank_one (14)** for m = 4, 5 on a neighborhood of the core. -/
theorem jet_estimate {W₀ Γ : Set E3} {B K : E3 → E3} {p Ψ : E3 → ℝ} {o e : E3} {r c : ℝ}
    (hS : Setting W₀ B K p) (hΓ : IsAxisCircle Γ o e r) (hΓW₀ : Γ ⊆ W₀) (hc : 0 < c)
    (hframe : ∀ x ∈ Γ, IsKernelFrame B K p Ψ o e r c x) :
    ∃ W₁ : Set E3, IsOpen W₁ ∧ Γ ⊆ W₁ ∧ W₁ ⊆ W₀ ∧ HasJetEstimate W₁ B K p o e := by
  obtain ⟨C₄, -, e₄⟩ := scalar_estimate hS hΓ hΓW₀ hc hframe 1
  obtain ⟨C₅, -, e₅⟩ := scalar_estimate hS hΓ hΓW₀ hc hframe 2
  obtain ⟨D, -, ed⟩ := binormal_estimate hS hΓ hΓW₀ hc hframe
  have hW : ∀ᶠ y in 𝓝ˢ Γ, y ∈ W₀ := hS.isOpen.mem_nhdsSet.mpr hΓW₀
  obtain ⟨V, hVo, hΓV, hv⟩ := mem_nhdsSet_iff_exists.mp (hW.and (e₄.and (e₅.and ed)))
  let C := max (max C₄ C₅) D
  refine ⟨V, hVo, hΓV, fun y hy => (hv hy).1, C, fun y hy => ?_⟩
  obtain ⟨h4, h5, hd⟩ := (hv hy).2
  constructor
  · intro m hm hm' l hl
    rcases show m = 4 ∨ m = 5 by omega with rfl | rfl
    · exact (h4 l hl).trans (mul_le_mul_of_nonneg_right
        ((le_max_left _ _).trans (le_max_left _ _)) (jetNorm_nonneg _))
    · exact (h5 l hl).trans (mul_le_mul_of_nonneg_right
        ((le_max_right _ _).trans (le_max_left _ _)) (jetNorm_nonneg _))
  · intro l hl k
    exact (hd l hl k).trans (mul_le_mul_of_nonneg_right (le_max_right _ _) (jetNorm_nonneg _))

end QS.CoreBinormal
