module

public import QS.Defs.CoreAction
public import QS.Defs.CoreRotation
public import QS.Defs.NormalJets
public import QS.Proofs.CoreVariation
public import QS.Proofs.CoreVariationBound
public import QS.Proofs.CoreVariationCommute
import QS.Proofs.CoreVariationRows
import QS.Proofs.CoreVariationLaplace
import QS.Proofs.CoreVariationMod
import QS.Proofs.CoreTraceFlat

/-! Local vanishing of the variations at a core point with nonzero binormal entry (lane M255).

X154/continuation §§3–4. Fix a core point `x₀` with `e · H_{x₀} e ≠ 0`, where `H = D∇Ψ`.

* `trace_estimate` (**open**, X154 (8)–(11)): near `x₀`,
  `|∇³Δ(U, V)| ≤ C |j⁴(U, V)|`.
* `unique_continuation` (**open**, X154 (12)): a smooth array flat at a point with
  `|ΔY| ≤ C(|Y| + |∇Y|)` vanishes near the point. General; nothing about MHD.
* `flat_varUV` (flatness of `U, V` on the core, from flat agreement and `[K,B] = 0`).
* `jet_system`, `jetArray_flat`: bookkeeping turning (8) for `Y = j³(U, V)` into the
  hypothesis of `unique_continuation`.
* `local_vanishing`: `U = V = 0` near `x₀`, proved from the above. -/

public section

namespace QS.CoreTrace

open Set Filter Topology
open scoped ContDiff
open QS.CoreVariation

/-- Index of the 3-jet array: derivative order `n ≤ 3`, the derivative directions, and one of the
six components of `(U, V)`. -/
abbrev JetIndex : Type := Σ n : Fin 4, (Fin (n : ℕ) → Fin 3) × (Fin 3 ⊕ Fin 3)

/-- The 3-jet array `Y = j³(X, Y)`: all coordinate derivatives of order at most three of the
components of `X` and `Y`. -/
@[expose] noncomputable def jetArray (X Y : E3 → E3) (i : JetIndex) : E3 → ℝ :=
  pds (List.ofFn i.2.1) (pairComp X Y i.2.2)

/-- **X154 (8)–(11), the trace estimate (open).** Near a core point with nonzero binormal
Hessian entry, the third derivatives of `ΔU` and `ΔV` are bounded by the 4-jet of `(U, V)`.

Source proof (X154/continuation §3): freeze coefficients at a point `y` near `x₀`; the degree-5
Taylor parts satisfy (2), (4), (7) modulo `C|j⁴|`, so `S u₅ ≃ 0` and `Δ d₅ ≃ 0` (9) by the
injectivity of cubic ↦ (B·∇, c·∇, Δ); the traces `W = ΔU₅`, `Z = ΔV₅` then satisfy (10)–(11),
an injective system at `x₀` because `β = N·(DB)L ≠ 0`, which is `e·H_{x₀}e = -(A/b)β ≠ 0`.
Bounded left inverses persist near `x₀`. -/
theorem trace_estimate {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (hF : IsAngularFilling U Γ B p s I) (hC : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    {o e : E3} {r : ℝ} (hcirc : IsAxisCircle Γ o e r) (hmatch : MatchesRotationToAllOrders Γ K o e)
    {W : Set E3} (hS : Setting W B K p) {x₀ : E3} (hx₀ : x₀ ∈ Γ) (hx₀W : x₀ ∈ W)
    (htest : inner ℝ e (primitiveHessian Ψ x₀ e) ≠ 0) :
    ∃ O : Set E3, IsOpen O ∧ x₀ ∈ O ∧ O ⊆ W ∧ ∃ C : ℝ, ∀ y ∈ O,
      ∑ l : Fin 3 → Fin 3, ∑ k : Fin 3 ⊕ Fin 3,
          |pds (List.ofFn l) (lap (pairComp (varU B K o e) (varV B o e) k)) y| ≤
        C * jetNorm 4 (varU B K o e) (varV B o e) y := sorry

/-- **X154 (12), unique continuation from a flat point (open).** A finite array of smooth
functions, flat at `x₀`, with `Σ|ΔYᵢ| ≤ C Σ(|Yᵢ| + |∇Yᵢ|)` near `x₀`, vanishes near `x₀`.

Source proof (X154/continuation §4): the Carleman estimate
`t‖r^{-t}v‖ + ‖r^{-t} r∇v‖ ≤ C₁‖r^{-t} r²Δv‖` for half-integer `t` in the measure `dr dω / r`,
from the factorization `(iξ + t - l)(iξ + t + l + 1)` of the conjugated `r²Δ`, applied to `Y`
times a cutoff; flatness removes the inner cutoff and `t → ∞` gives `Y = 0` near `x₀`. -/
theorem unique_continuation {ι : Type} [Fintype ι] (Y : ι → E3 → ℝ) {O : Set E3}
    (hO : IsOpen O) {x₀ : E3} (hx₀ : x₀ ∈ O) (hY : ∀ i, ContDiffOn ℝ ∞ (Y i) O)
    (hflat : ∀ i (m : ℕ), iteratedFDeriv ℝ m (Y i) x₀ = 0) (C : ℝ)
    (hineq : ∀ y ∈ O,
      ∑ i, |lap (Y i) y| ≤ C * ∑ i, (|Y i y| + ∑ j : Fin 3, |pd j (Y i) y|)) :
    ∃ O' : Set E3, IsOpen O' ∧ x₀ ∈ O' ∧ O' ⊆ O ∧ ∀ y ∈ O', ∀ i, Y i y = 0 := sorry

/-- Both variations are flat at every core point: `U = a(K - R) - (B·(K - R)/A) R` and
`V = [B, K - R]` near the core, with `K - R` flat there (`CoreTraceFlat`). -/
theorem flat_varUV {Γ : Set E3} {B K : E3 → E3} {p : E3 → ℝ} {o e : E3}
    (hmatch : MatchesRotationToAllOrders Γ K o e) {W : Set E3} (hS : Setting W B K p)
    {x : E3} (hx : x ∈ Γ) (hxW : x ∈ W) (k : Fin 3 ⊕ Fin 3) (m : ℕ) :
    iteratedFDeriv ℝ m (pairComp (varU B K o e) (varV B o e) k) x = 0 := by
  have hat : ∀ {f : E3 → E3}, ContDiffOn ℝ ∞ f W → ContDiffAt ℝ ∞ f x := fun hf =>
    hf.contDiffAt (hS.isOpen.mem_nhds hxW)
  cases k with
  | inl i => exact (flat_varU hmatch hS hx hxW).component (hat (hS.varU_smooth o e)) i m
  | inr i => exact (flat_varV hmatch hS hx hxW).component (hat (hS.varV_smooth o e)) i m

/-- Coordinate derivatives of a flat function are flat. -/
theorem jetArray_flat {O : Set E3} (hO : IsOpen O) {X Y : E3 → E3}
    (hX : ContDiffOn ℝ ∞ X O) (hY : ContDiffOn ℝ ∞ Y O) {x : E3} (hx : x ∈ O)
    (hflat : ∀ k (m : ℕ), iteratedFDeriv ℝ m (pairComp X Y k) x = 0) (i : JetIndex) (m : ℕ) :
    iteratedFDeriv ℝ m (jetArray X Y i) x = 0 :=
  IsFlatAt.pds hO hx (contDiffOn_pairComp hX hY i.2.2) (hflat i.2.2) (List.ofFn i.2.1) m

/-- The 3-jet array satisfies the elliptic inequality of `unique_continuation` wherever (8) holds:
for order below three `ΔY` is a first derivative of the array, and in order three it is
`∂³Δ(X, Y)`, bounded by the 4-jet, itself made of the array and its first derivatives. -/
theorem jet_system {O : Set E3} (hO : IsOpen O) {X Y : E3 → E3}
    (hX : ContDiffOn ℝ ∞ X O) (hY : ContDiffOn ℝ ∞ Y O) {C : ℝ}
    (h8 : ∀ y ∈ O, ∑ l : Fin 3 → Fin 3, ∑ k : Fin 3 ⊕ Fin 3,
      |pds (List.ofFn l) (lap (pairComp X Y k)) y| ≤ C * jetNorm 4 X Y y) :
    ∃ C' : ℝ, ∀ y ∈ O, ∑ i, |lap (jetArray X Y i) y| ≤
      C' * ∑ i, (|jetArray X Y i y| + ∑ j : Fin 3, |pd j (jetArray X Y i) y|) := sorry

/-- **Local vanishing.** Near a core point with nonzero binormal entry, `U = 0`. -/
theorem local_vanishing {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (hF : IsAngularFilling U Γ B p s I) (hC : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    {o e : E3} {r : ℝ} (hcirc : IsAxisCircle Γ o e r) (hmatch : MatchesRotationToAllOrders Γ K o e)
    {W : Set E3} (hS : Setting W B K p) {x₀ : E3} (hx₀ : x₀ ∈ Γ) (hx₀W : x₀ ∈ W)
    (htest : inner ℝ e (primitiveHessian Ψ x₀ e) ≠ 0) :
    ∃ O : Set E3, IsOpen O ∧ x₀ ∈ O ∧ O ⊆ W ∧ ∀ y ∈ O, varU B K o e y = 0 := by
  obtain ⟨O, hO, hx₀O, hOW, C, h8⟩ := trace_estimate hF hC hcirc hmatch hS hx₀ hx₀W htest
  have hSO := hS.mono hO hOW
  have hUs := hSO.varU_smooth o e
  have hVs := hSO.varV_smooth o e
  obtain ⟨C', hsys⟩ := jet_system hO hUs hVs h8
  obtain ⟨O', hO', hx₀O', hO'O, hzero⟩ := unique_continuation (jetArray (varU B K o e) (varV B o e))
    hO hx₀O (fun i => contDiffOn_pds hO (contDiffOn_pairComp hUs hVs i.2.2) _)
    (jetArray_flat hO hUs hVs hx₀O (flat_varUV hmatch hS hx₀ hx₀W)) C' hsys
  refine ⟨O', hO', hx₀O', hO'O.trans hOW, fun y hy => ?_⟩
  ext k
  have h := hzero y hy ⟨0, Fin.elim0, Sum.inl k⟩
  simpa [jetArray, pds, pairComp, comp] using h

end QS.CoreTrace
