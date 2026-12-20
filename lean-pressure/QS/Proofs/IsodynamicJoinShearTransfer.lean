module

public import QS.Defs.FamilyTranslation
public import QS.Proofs.IsodynamicJoinShearAlgebra
import QS.Proofs.JointBoozerFamily
import QS.Lib.Vector3
import QS.Lib.FrenetCross
import Mathlib.Data.Int.GCD
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.TangentCone.Real
import Mathlib.Topology.Order.OrderClosed
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-! The transfer of J2 (`QS.JoinShear.shear_formula`), lane M323: M286 `J2_leanready.md` §7
(7.1–7.5) and §4 (C.0–C.4).

Route. With `k = (N, M)` the rotation direction of the family (`Z = DX k`) and an integral
`k' = (i, j)` with `det(k', k) = i M - j N = 1`, the **rotation number** of the leaf `S_t` in the
basis `(k', k)` is `q_B(t) = -c(t)(k') / c(t)(k)`, where `c(t)` is the second Boozer row of `X t`.
(M286 7.1–7.2 write `y = (c₂, -c₁)/D`, `τ₀ = det(y, k) = c(k)/D`, `β = det(k', y) = -c(k')/D` and
`q_B = β/τ₀`; the first row `b` and `D` cancel.)

* `hasDerivAt_rotationNumber` (7.1–7.2, Binet–Cauchy): `c₁c₂' - c₂c₁' = c(k)² q_B'`.
* `advance`: `Θ(t) = ∫₀^{2π} ω(γ_t) |π_⊥ γ_t'| dϑ` along the loop `γ_t(ϑ) = X t (u₀ + ϑ k')`, with
  `ω = ⟨B, Z⟩/(ρ |B × Z|)` (on the known side `A/(ρ G)`, M286 0.3) and `π_⊥` the projection to the
  meridian plane, so `|π_⊥ γ'| = |∂_ϑ Γ|` for the projected curve `Γ = (ρ, z) ∘ γ` of M286 7.3.
* `advance_eq_rotation` (named, M286 7.3): on the known side `Θ = 2π ς q_B + C`.
* `advance_hasDerivAt` (named, M286 7.4–7.5 with Lemma FV, and C.1–C.4): `Θ'(t₀) = w (C_Φ)`,
  with `(C_Φ) = (2/|P|) · shearIntegral`.
* `hasDerivAt_eq_of_eqOn_left`: Lemma Cl in one variable (M286 7.5).
* `shear_formula_of`: the assembly, `κ = ς w³/(π |P|)`.
-/

public section

namespace QS.JoinShear

open scoped Topology
open Filter

/-! ### The rotation number of a leaf -/

/-- The second Boozer row `c(t)(v)` of the chart `X t` at `u = 0`, as in `QS.IsodynamicJoinShear`. -/
noncomputable def boozerRow (B : E3 → E3) (s : E3 → ℝ) (X : ℝ → ℝ × ℝ → E3) (v : ℝ × ℝ)
    (t : ℝ) : ℝ :=
  inner ℝ (gradient s (X t 0)) (cross (B (X t 0)) (fderiv ℝ (X t) 0 v)) /
    ‖gradient s (X t 0)‖ ^ 2

/-- The rotation number `q_B = β/τ₀ = -c(k')/c(k)` of M286 7.2, in the basis `(k', k)`. -/
noncomputable def rotationNumber (B : E3 → E3) (s : E3 → ℝ) (X : ℝ → ℝ × ℝ → E3)
    (k k' : ℝ × ℝ) (t : ℝ) : ℝ :=
  -boozerRow B s X k' t / boozerRow B s X k t

/-- The row is linear in the direction. -/
theorem boozerRow_apply (B : E3 → E3) (s : E3 → ℝ) (X : ℝ → ℝ × ℝ → E3) (v : ℝ × ℝ) (t : ℝ) :
    boozerRow B s X v t =
      v.1 * boozerRow B s X (1, 0) t + v.2 * boozerRow B s X (0, 1) t := by
  obtain ⟨v₁, v₂⟩ := v
  have hd : fderiv ℝ (X t) 0 (v₁, v₂) =
      v₁ • fderiv ℝ (X t) 0 (1, 0) + v₂ • fderiv ℝ (X t) 0 (0, 1) := by
    rw [← map_smul, ← map_smul, ← map_add]
    congr 1
    ext <;> simp
  unfold boozerRow
  rw [hd, cross_add_right', cross_smul_right, cross_smul_right,
    inner_add_right, inner_smul_right, inner_smul_right]
  ring

/-- **M286 7.1–7.2 (Binet–Cauchy).** For `q = -(i c₁ + j c₂)/(N c₁ + M c₂)` with
`i M - j N = 1`: `q' = (c₁ c₂' - c₂ c₁')/(N c₁ + M c₂)²`. -/
theorem hasDerivAt_rotation_quotient {c₁ c₂ : ℝ → ℝ} {d₁ d₂ t₀ : ℝ} (N M i j : ℝ)
    (hij : i * M - j * N = 1) (h₁ : HasDerivAt c₁ d₁ t₀) (h₂ : HasDerivAt c₂ d₂ t₀)
    (hw : N * c₁ t₀ + M * c₂ t₀ ≠ 0) :
    HasDerivAt (fun t => -(i * c₁ t + j * c₂ t) / (N * c₁ t + M * c₂ t))
      ((c₁ t₀ * d₂ - c₂ t₀ * d₁) / (N * c₁ t₀ + M * c₂ t₀) ^ 2) t₀ := by
  have hn : HasDerivAt (fun t => -(i * c₁ t + j * c₂ t)) (-(i * d₁ + j * d₂)) t₀ :=
    ((h₁.const_mul i).add (h₂.const_mul j)).neg
  have hd : HasDerivAt (fun t => N * c₁ t + M * c₂ t) (N * d₁ + M * d₂) t₀ :=
    (h₁.const_mul N).add (h₂.const_mul M)
  convert hn.div hd hw using 2
  linear_combination (-(c₁ t₀ * d₂ - c₂ t₀ * d₁)) * hij

/-- **Lemma Cl in one variable** (M286 7.5): two functions that agree on a left interval of `t₀`
and are differentiable at `t₀` have the same derivative there. -/
theorem hasDerivAt_eq_of_eqOn_left {f g : ℝ → ℝ} {t₀ δ f' g' : ℝ} (hδ : 0 < δ)
    (hf : HasDerivAt f f' t₀) (hg : HasDerivAt g g' t₀)
    (h : ∀ t ∈ Set.Ioo (t₀ - δ) t₀, f t = g t) : f' = g' := by
  have hev : f =ᶠ[𝓝[<] t₀] g := by
    filter_upwards [Ioo_mem_nhdsLT (by linarith : t₀ - δ < t₀)] with t ht using h t ht
  have h0 : f t₀ = g t₀ := by
    have h1 : Tendsto f (𝓝[<] t₀) (𝓝 (f t₀)) := hf.continuousAt.continuousWithinAt.tendsto
    have h2 : Tendsto g (𝓝[<] t₀) (𝓝 (g t₀)) := hg.continuousAt.continuousWithinAt.tendsto
    exact tendsto_nhds_unique h1 (h2.congr' hev.symm)
  have hf' : HasDerivWithinAt g f' (Set.Iio t₀) t₀ :=
    hf.hasDerivWithinAt.congr_of_eventuallyEq hev.symm h0.symm
  exact (uniqueDiffWithinAt_Iio t₀).eq_deriv _ hf' hg.hasDerivWithinAt

/-! ### The azimuthal advance per poloidal circuit -/

/-- `|π_⊥ v|`, the length of the projection of `v` at `y` to the meridian plane through `y`:
`√(|v|² - ⟨R, v⟩²/|R|²)` with `R = e × (y - o)`. For `Γ = (ρ, z) ∘ γ` it is `|Γ'|`. -/
noncomputable def meridianSpeed (o e y v : E3) : ℝ :=
  Real.sqrt (‖v‖ ^ 2 - inner ℝ (rotationField o e y) v ^ 2 / ‖rotationField o e y‖ ^ 2)

/-- `ω = ⟨B, Z⟩/(ρ |B × Z|)`; on the known side `ω = A/(ρ G)` (M286 0.3). -/
noncomputable def advanceDensity (B Z : E3 → E3) (o e y : E3) : ℝ :=
  angularPairing B Z y / (‖rotationField o e y‖ * ‖cross (B y) (Z y)‖)

/-- The advance `Θ(t) = ∫₀^{2π} ω(γ) |π_⊥ γ'| dϑ` along `γ(ϑ) = X t (u₀ + ϑ k')` (M286 7.3,
`Θ_Γ`). On a known leaf it is the azimuthal advance of a field line per poloidal circuit. -/
noncomputable def advance (B Z : E3 → E3) (X : ℝ → ℝ × ℝ → E3) (o e : E3) (u₀ k' : ℝ × ℝ)
    (t : ℝ) : ℝ :=
  ∫ ϑ in (0 : ℝ)..(2 * Real.pi), advanceDensity B Z o e (X t (u₀ + ϑ • k')) *
    meridianSpeed o e (X t (u₀ + ϑ • k')) (fderiv ℝ (X t) (u₀ + ϑ • k') k')

/-- **The advance on the known side** (M286 7.3). For `t < t₀` near `t₀`, `Z = R` on `S_t`.
The field direction in the angles is `y = τ₀ k' + β k` (M286 7.2). The line
`ϑ ↦ X t (u₀ + ϑ (k' + q_B k))` is an integral curve of `B/(τ₀ |B|²)`, and it is the rotation by
`ϑ q_B` of `γ_t(ϑ) = X t (u₀ + ϑ k')`, since `Φ_v = T_v` on `S_t` (`HasAngularOrbit`).
Its azimuth (`QS.exists_azimuth_lift`) grows at the rate `ς ω(γ_t)|π_⊥ γ_t'|` with
`ς = sign τ₀`. Here `|π_⊥ B| = |B × R|/ρ`, and `A/(|B|²ρ²)` is `R`-invariant: `div Z = -σ` (B4.1d)
vanishes where `Z = R`. The loop `γ_t` closes (`k'` integral) with an integer winding number.
So `ς Θ(t) ∈ 2π q_B(t) + 2π ℤ`. Continuity in `t` makes `ς` and the integer constant.
`w ≠ 0` keeps `c(t)(k)` away from `0` near `t₀`. -/
theorem advance_eq_rotation (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (w : ℝ) (hw : w ≠ 0) (hG : ∀ y ∈ leaf V s t₀, cross (B y) (Z y) = w • gradient s y)
    (u₀ : ℝ × ℝ) (i j : ℤ) (hij : i * M - j * N = 1) :
    ∃ δ > 0, ∃ ς C : ℝ, (ς = 1 ∨ ς = -1) ∧ ∀ t ∈ Set.Ioo (t₀ - δ) t₀,
      advance B Z X o e u₀ ((i : ℝ), (j : ℝ)) t =
        2 * Real.pi * ς * rotationNumber B s X ((N : ℝ), (M : ℝ)) ((i : ℝ), (j : ℝ)) t + C := sorry

/-- **First variation of the advance at the join** (M286 7.4–7.5, Lemma FV, and C.1–C.4).
`Θ` is smooth on a two-sided interval about `t₀`, because `X` is. Write `Ψ = τ ∘ s` with `τ' = w`
and `X = ∇Ψ/|∇Ψ|²`. Lemma FV with `λ = τ` gives `Θ'(t₀) = w ∮_{S₀ ∩ H} (Xω - ℓkω) dl`. The
term `R ω` drops out, since `ω` is `R`-invariant on the known side (Cl). On `S₀` (C.2–C.3,
from the J1 data and Cl) the integrand is `x · shearNumerator / (A G⁴) · ω` with
`G² = x F₀ - A²`, `X F = Φ₁` (flux jet of order one) and `X A = A₁`. The projection of `γ_{t₀}`
runs once around the meridian (`det(k', k) = 1`), and `|dx/dl| = 2ρ√c/G` on its two arcs. So the
loop integral is `∫_a^b shearNumerator/((xF₀ - A²)² √c) dx = (2/|P|) · shearIntegral` (C.4, with
`x = meridianX a b t`). -/
theorem advance_hasDerivAt (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 1)
    (w P A F₀ K x₀ a b : ℝ) (hw : w ≠ 0) (hP : P ≠ 0) (hA : A ≠ 0) (hF₀ : 0 < F₀)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2)
    (hx₀ : x₀ < 0) (ha : 0 < a) (hab : a < b)
    (hroots : ∀ r, cubic F₀ A K P r = 0 ↔ r = x₀ ∨ r = a ∨ r = b)
    (himg : (fun y => ‖rotationField o e y‖ ^ 2) '' leaf V s t₀ = Set.Icc a b)
    (u₀ : ℝ × ℝ) (i j : ℤ) (hij : i * M - j * N = 1) :
    HasDerivAt (advance B Z X o e u₀ ((i : ℝ), (j : ℝ)))
      (w * (2 / |P|) * shearIntegral F₀ (deriv (fun t => strengthSq B (X t 0)) t₀ / w) K P A
        (deriv (fun t => angularPairing B Z (X t 0)) t₀ / w) x₀ a b) t₀ := sorry

/-! ### Assembly -/

/-- The row in the rotation direction `k = (N, M)` at `t₀` is J1's `w`: `DX k = Z` and
`B × Z = w ∇s` on the join. -/
theorem boozerRow_rotation (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (w : ℝ) (hG : ∀ y ∈ leaf V s t₀, cross (B y) (Z y) = w • gradient s y) :
    boozerRow B s X ((N : ℝ), (M : ℝ)) t₀ = w := by
  have ht₀ := hset.mem
  have hch := hset.translation.family.chart t₀ ht₀
  have hy : X t₀ 0 ∈ leaf V s t₀ := JointBoozer.chart_mem hch 0
  have hZ : Z (X t₀ 0) = fderiv ℝ (X t₀) 0 ((N : ℝ), (M : ℝ)) := by
    have h := ((hset.translation.orbit t₀ ht₀) 0).1
    simpa using h
  have hreg : gradient s (X t₀ 0) ≠ 0 := hset.band.label.regular _ hy.1
  unfold boozerRow
  rw [← hZ, hG _ hy, inner_smul_right, real_inner_self_eq_norm_sq]
  have : ‖gradient s (X t₀ 0)‖ ^ 2 ≠ 0 := pow_ne_zero 2 (norm_ne_zero_iff.2 hreg)
  field_simp

/-- Bézout for the primitive pair: an integral `k' = (i, j)` with `det(k', k) = i M - j N = 1`. -/
theorem exists_complement {M N : ℤ} (h : Nat.Coprime M.natAbs N.natAbs) :
    ∃ i j : ℤ, i * M - j * N = 1 := by
  refine ⟨Int.gcdA M N, -Int.gcdB M N, ?_⟩
  have h1 : (Int.gcd M N : ℤ) = 1 := by
    have : Int.gcd M N = 1 := h
    rw [this]; rfl
  have h2 := Int.gcd_eq_gcd_ab M N
  rw [h1] at h2
  linear_combination -h2

/-- **The shear formula** from the two geometric lemmas: `κ = ς w³/(π |P|)`. -/
theorem shear_formula_of (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ)
    (hset : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hknown : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e)
    (hjet : HasFluxStrengthJet B X t₀ 1)
    (w P A F₀ K x₀ a b : ℝ) (hw : w ≠ 0) (hP : P ≠ 0) (hA : A ≠ 0) (hF₀ : 0 < F₀)
    (hS : ∀ y ∈ leaf V s t₀, 0 < ‖rotationField o e y‖ ∧
      cross (B y) (Z y) = w • gradient s y ∧
      gradient (fun a => p a + strengthSq B a / 2) y = P • cross (B y) (Z y) ∧
      angularPairing B Z y = A ∧ strengthSq B y = F₀ ∧
      inner ℝ (cross (B y) (Z y)) (gradient (fun y => ‖rotationField o e y‖) y) =
        ‖rotationField o e y‖ * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ∧
      inner ℝ (cross (B y) (Z y)) e ^ 2 =
        ‖rotationField o e y‖ ^ 2 * F₀ - A ^ 2 -
          ‖rotationField o e y‖ ^ 2 * (K - P * ‖rotationField o e y‖ ^ 2 / 2) ^ 2)
    (hx₀ : x₀ < 0) (ha : 0 < a) (hab : a < b)
    (hroots : ∀ r, cubic F₀ A K P r = 0 ↔ r = x₀ ∨ r = a ∨ r = b)
    (himg : (fun y => ‖rotationField o e y‖ ^ 2) '' leaf V s t₀ = Set.Icc a b) :
    let c := fun (v : ℝ × ℝ) (t : ℝ) =>
      let y := X t 0
      inner ℝ (gradient s y) (cross (B y) (fderiv ℝ (X t) 0 v)) / ‖gradient s y‖ ^ 2
    let c₁ := c (1, 0)
    let c₂ := c (0, 1)
    ∃ κ : ℝ, κ ≠ 0 ∧ c₁ t₀ * deriv c₂ t₀ - c₂ t₀ * deriv c₁ t₀ =
      κ * shearIntegral F₀ (deriv (fun t => strengthSq B (X t 0)) t₀ / w) K P A
        (deriv (fun t => angularPairing B Z (X t 0)) t₀ / w) x₀ a b := by
  intro c c₁ c₂
  set shI := shearIntegral F₀ (deriv (fun t => strengthSq B (X t 0)) t₀ / w) K P A
    (deriv (fun t => angularPairing B Z (X t 0)) t₀ / w) x₀ a b
  have hG : ∀ y ∈ leaf V s t₀, cross (B y) (Z y) = w • gradient s y := fun y hy => (hS y hy).2.1
  have hI : IsOpen I := hset.band.label.interval_open
  have ht₀ : t₀ ∈ I := hset.mem
  have hF := JointBoozer.frameHyp_of_band hset.band
  have hfam := hset.translation.family
  -- the two rows are differentiable at `t₀`
  have hd₁ : HasDerivAt c₁ (deriv c₁ t₀) t₀ :=
    ((JointBoozer.contDiffAt_rowC hF hI hfam ht₀ (1, 0)).differentiableAt (by simp)).hasDerivAt
  have hd₂ : HasDerivAt c₂ (deriv c₂ t₀) t₀ :=
    ((JointBoozer.contDiffAt_rowC hF hI hfam ht₀ (0, 1)).differentiableAt (by simp)).hasDerivAt
  -- the complement `k'` and the rotation number
  obtain ⟨i, j, hij⟩ := exists_complement hset.translation.coprime
  have hijR : (i : ℝ) * M - (j : ℝ) * N = 1 := by exact_mod_cast hij
  have hrow : ∀ v t, boozerRow B s X v t = v.1 * c₁ t + v.2 * c₂ t := fun v t =>
    boozerRow_apply B s X v t
  have hw₀ : (N : ℝ) * c₁ t₀ + (M : ℝ) * c₂ t₀ = w := by
    have h := boozerRow_rotation V B p s I X M N Φ Z o e t₀ hset w hG
    rw [hrow] at h
    exact h
  have hq : HasDerivAt (rotationNumber B s X ((N : ℝ), (M : ℝ)) ((i : ℝ), (j : ℝ)))
      ((c₁ t₀ * deriv c₂ t₀ - c₂ t₀ * deriv c₁ t₀) / w ^ 2) t₀ := by
    have h := hasDerivAt_rotation_quotient (N : ℝ) (M : ℝ) (i : ℝ) (j : ℝ) hijR hd₁ hd₂
      (by rw [hw₀]; exact hw)
    rw [hw₀] at h
    convert h using 1
    funext t
    unfold rotationNumber
    rw [hrow, hrow]
  -- the two geometric lemmas
  have hΘ := advance_hasDerivAt V B p s I X M N Φ Z o e t₀ hset hknown hjet w P A F₀ K x₀ a b
    hw hP hA hF₀ hS hx₀ ha hab hroots himg 0 i j hij
  obtain ⟨δ, hδ, ς, C, hς, hadv⟩ :=
    advance_eq_rotation V B p s I X M N Φ Z o e t₀ hset hknown w hw hG 0 i j hij
  have hq' : HasDerivAt
      (fun t => 2 * Real.pi * ς * rotationNumber B s X ((N : ℝ), (M : ℝ)) ((i : ℝ), (j : ℝ)) t + C)
      (2 * Real.pi * ς * ((c₁ t₀ * deriv c₂ t₀ - c₂ t₀ * deriv c₁ t₀) / w ^ 2)) t₀ :=
    (hq.const_mul (2 * Real.pi * ς)).add_const C
  have heq := hasDerivAt_eq_of_eqOn_left hδ hΘ hq' hadv
  -- solve for the shear
  refine ⟨ς * w ^ 3 / (Real.pi * |P|), ?_, ?_⟩
  · have hς0 : ς ≠ 0 := by rcases hς with h | h <;> rw [h] <;> norm_num
    have hP0 : |P| ≠ 0 := abs_ne_zero.2 hP
    exact div_ne_zero (mul_ne_zero hς0 (pow_ne_zero 3 hw)) (mul_ne_zero Real.pi_ne_zero hP0)
  · have hς2 : ς * ς = 1 := by rcases hς with h | h <;> rw [h] <;> norm_num
    have hP0 : |P| ≠ 0 := abs_ne_zero.2 hP
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    generalize c₁ t₀ * deriv c₂ t₀ - c₂ t₀ * deriv c₁ t₀ = S at heq ⊢
    have h1 : 2 * Real.pi * ς * S = w ^ 2 * (w * (2 / |P|) * shI) := by
      rw [heq]; field_simp
    have h2 : S = ς * (2 * Real.pi * ς * S) / (2 * Real.pi) := by
      field_simp; linear_combination (-S) * hς2
    rw [h2, h1]
    field_simp
end QS.JoinShear
