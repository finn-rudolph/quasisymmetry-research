module

public import QS.Statements.PreferredHelicity
import Mathlib.Analysis.Complex.CoveringMap
import Mathlib.Topology.Homotopy.Lifting
import Mathlib.Analysis.Convex.Contractible
import Mathlib.AlgebraicTopology.FundamentalGroupoid.SimplyConnected
import Mathlib.Topology.Covering.Quotient
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Analysis.InnerProductSpace.Calculus
import QS.Lib.FrenetCross

/-! Proof of companion 42, `statements/PreferredHelicity.md`.

For one leaf `S` and one primitive representation `(X, M, N, b)`:

* `W_e ∘ X` and `Z_{e,d} ∘ X` are nonvanishing doubly periodic maps of the plane. They have
  continuous arguments whose periods are the windings of the coordinate cycles.
* The rotation orbit through `X 0` lifts through `X` to a path from `0` to `2π(p, q)`.
  Invariance of `|B|` with a nonconstant waveform gives `M p = N q`, invariance of `W_e` gives
  `p k₁ + q k₂ = 0`, and the turning of `Z_{e,d}` gives `p n₁ + q n₂ = 1`.
* With coprime core windings `(k₁, k₂)` (a meridian exists) this forces `(k₁, k₂) = ±(M, -N)`
  and a unimodular winding matrix, so an integral change of basis gives the preferred marking.

The two topological inputs on the leaf are the named lemmas `PreferredLeaf_offAxis` and
`PreferredLeaf_meridian`. -/

namespace QS

open Real

/-! ### Topological input on a leaf -/

/-- **Open.** A leaf avoids the rotation line, so the azimuthal projection does not vanish on it. -/
theorem PreferredLeaf_offAxis : ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r → IsRotationSymmetry U Γ B s I o e →
        ∀ t ∈ I, ∀ d : E3, ‖d‖ = 1 → inner ℝ d e = 0 →
          ∀ x ∈ leaf (U \ Γ) s t, azimuthProjection o e d x ≠ 0 := sorry

/-- **Open.** Some cycle on a leaf links the core once: the windings about the core of the two
coordinate cycles of any joint chart are coprime. -/
theorem PreferredLeaf_meridian : ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r → IsRotationSymmetry U Γ B s I o e →
        ∀ t ∈ I, ∀ X : ℝ × ℝ → E3, IsJointChart (leaf (U \ Γ) s t) B s X →
          ∀ k₁ k₂ : ℤ, HasWindingPair (coreProjection o e r) X k₁ k₂ → IsCoprime k₁ k₂ := sorry

/-! ### Windings and arguments -/

/-- A continuous function on `[0, L]` with values in `2πℤ` is constant. -/
theorem PreferredAngle_const {f : ℝ → ℝ} {L : ℝ} (hL : 0 ≤ L) (hf : ContinuousOn f (Set.Icc 0 L))
    (hint : ∀ v ∈ Set.Icc 0 L, ∃ k : ℤ, f v = k * (2 * π)) : f L = f 0 := sorry

/-- Two polar representations of one point have angles differing by a multiple of `2π`. -/
theorem PreferredAngle_eq {ρ ρ' a a' : ℝ} (hρ : 0 < ρ) (hρ' : 0 < ρ')
    (h : ((ρ * cos a, ρ * sin a) : ℝ × ℝ) = (ρ' * cos a', ρ' * sin a')) :
    ∃ k : ℤ, a - a' = k * (2 * π) := sorry

theorem PreferredWinding_unique {h : ℝ → ℝ × ℝ} {k k' : ℤ} (hk : HasWinding h k)
    (hk' : HasWinding h k') : k = k' := sorry

/-- A nonvanishing doubly periodic planar map has a continuous argument with integral periods. -/
theorem PreferredArgument_exists {g : ℝ × ℝ → ℝ × ℝ} (hg : Continuous g) (h0 : ∀ u, g u ≠ 0)
    (hper : ∀ (u : ℝ × ℝ) (a b : ℤ), g (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = g u) :
    ∃ (A : ℝ × ℝ → ℝ) (k₁ k₂ : ℤ), Continuous A ∧
      (∀ u, ∃ ρ : ℝ, 0 < ρ ∧ g u = (ρ * cos (A u), ρ * sin (A u))) ∧
      ∀ (u : ℝ × ℝ) (a b : ℤ), A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) =
        A u + ((a * k₁ + b * k₂ : ℤ) : ℝ) * (2 * π) := sorry

/-- The winding along a closed lattice line is read off from the periods of the argument. -/
theorem PreferredArgument_winding {g : ℝ × ℝ → ℝ × ℝ} {A : ℝ × ℝ → ℝ} {k₁ k₂ : ℤ}
    (hg : Continuous g) (hA : Continuous A)
    (hper : ∀ (u : ℝ × ℝ) (a b : ℤ), g (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = g u)
    (hrep : ∀ u, ∃ ρ : ℝ, 0 < ρ ∧ g u = (ρ * cos (A u), ρ * sin (A u)))
    (hlat : ∀ (u : ℝ × ℝ) (a b : ℤ), A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) =
      A u + ((a * k₁ + b * k₂ : ℤ) : ℝ) * (2 * π))
    (a b : ℤ) : HasWinding (fun τ => g ((a : ℝ) * τ, (b : ℝ) * τ)) (a * k₁ + b * k₂) := sorry

/-- Along a path that turns a nonvanishing map `w` times, the argument gains `w` turns. -/
theorem PreferredArgument_pairing {g : ℝ × ℝ → ℝ × ℝ} {A : ℝ × ℝ → ℝ} {k₁ k₂ : ℤ}
    (hA : Continuous A)
    (hrep : ∀ u, ∃ ρ : ℝ, 0 < ρ ∧ g u = (ρ * cos (A u), ρ * sin (A u)))
    (hlat : ∀ (u : ℝ × ℝ) (a b : ℤ), A (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) =
      A u + ((a * k₁ + b * k₂ : ℤ) : ℝ) * (2 * π))
    {c : ℝ → ℝ × ℝ} (hc : ContinuousOn c (Set.Icc 0 (2 * π))) (hc0 : c 0 = 0) {p q w : ℤ}
    (hc1 : c (2 * π) = ((p : ℝ) * (2 * π), (q : ℝ) * (2 * π)))
    (hrot : ∀ v ∈ Set.Icc 0 (2 * π), g (c v) =
      (cos (w * v) * (g 0).1 - sin (w * v) * (g 0).2, sin (w * v) * (g 0).1 + cos (w * v) * (g 0).2)) :
    p * k₁ + q * k₂ = w := sorry

/-- A periodic waveform constant along a continuous phase that gains a full period is constant. -/
theorem PreferredPhase_const {b : ℝ → ℝ} (hb : Function.Periodic b (2 * π)) {f : ℝ → ℝ} {L : ℝ}
    (hL : 0 ≤ L) (hf : ContinuousOn f (Set.Icc 0 L)) (hconst : ∀ v ∈ Set.Icc 0 L, b (f v) = b (f 0))
    (hjump : 2 * π ≤ |f L - f 0|) : ∀ x y, b x = b y := sorry

/-! ### Lifting through a chart -/

/-- Paths on a leaf lift through a joint chart over one turn. -/
theorem PreferredChart_lift {S : Set E3} {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3}
    (hX : IsJointChart S B s X) (γ : ℝ → E3) (hγ : Continuous γ) (hγS : ∀ v, γ v ∈ S)
    (u₀ : ℝ × ℝ) (h0 : γ 0 = X u₀) :
    ∃ c : ℝ → ℝ × ℝ, ContinuousOn c (Set.Icc 0 (2 * π)) ∧ c 0 = u₀ ∧
      ∀ v ∈ Set.Icc 0 (2 * π), X (c v) = γ v := sorry

/-- A joint chart is invariant under the lattice `(2πℤ)²`. -/
theorem PreferredChart_periodic {S : Set E3} {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3}
    (hX : IsJointChart S B s X) (u : ℝ × ℝ) (a b : ℤ) :
    X (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = X u := by
  refine (hX.fibers _ _).2 ⟨⟨a, ?_⟩, ⟨b, ?_⟩⟩ <;> simp

/-- An integral unimodular change of angles keeps a primitive representation. -/
theorem PreferredChart_remark {S : Set E3} {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3}
    {M N : ℤ} {b : ℝ → ℝ} (h : IsPrimitiveRepresentation S B s X M N b) (a b' c d : ℤ)
    (hdet : a * d - b' * c = 1 ∨ a * d - b' * c = -1) :
    IsPrimitiveRepresentation S B s
      (fun u => X ((a : ℝ) * u.1 + (b' : ℝ) * u.2, (c : ℝ) * u.1 + (d : ℝ) * u.2))
      (M * a - N * c) (N * d - M * b') b := sorry

/-! ### Rotations and the two projections -/

theorem PreferredRot_norm {e : E3} (he : ‖e‖ = 1) (v : ℝ) (y : E3) :
    ‖rotateVector e v y‖ = ‖y‖ := sorry

theorem PreferredRot_core {o e : E3} (he : ‖e‖ = 1) (r v : ℝ) (x : E3) :
    coreProjection o e r (rotatePoint o e v x) = coreProjection o e r x := sorry

theorem PreferredRot_azimuth {o e d : E3} (he : ‖e‖ = 1) (hd : inner ℝ d e = 0) (v : ℝ) (x : E3) :
    azimuthProjection o e d (rotatePoint o e v x) =
      (cos v * (azimuthProjection o e d x).1 - sin v * (azimuthProjection o e d x).2,
        sin v * (azimuthProjection o e d x).1 + cos v * (azimuthProjection o e d x).2) := sorry

theorem PreferredRot_continuous (o e x : E3) : Continuous fun v : ℝ => rotatePoint o e v x := sorry

theorem PreferredRot_two_pi (o e x : E3) : rotatePoint o e (2 * π) x = x := sorry

theorem PreferredCore_continuous (o e : E3) (r : ℝ) : Continuous (coreProjection o e r) := sorry

theorem PreferredAzimuth_continuous (o e d : E3) : Continuous (azimuthProjection o e d) := sorry

theorem PreferredCore_ne_zero {Γ : Set E3} {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    {x : E3} (hx : x ∉ Γ) : coreProjection o e r x ≠ 0 := sorry

theorem PreferredCircle_neg {Γ : Set E3} {o e : E3} {r : ℝ} (h : IsAxisCircle Γ o e r) :
    IsAxisCircle Γ o (-e) r := by
  simpa only [IsAxisCircle, norm_neg, inner_neg_right, neg_eq_zero] using h

theorem PreferredRotation_neg {U Γ : Set E3} {B : E3 → E3} {s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    (h : IsRotationSymmetry U Γ B s I o e) : IsRotationSymmetry U Γ B s I o (-e) := sorry

/-- On the circle the field is a nonzero multiple of the tangent `e × d`. -/
theorem PreferredAxis_field {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    {r : ℝ} (hF : IsAngularFilling U Γ B p s I) (hΓ : IsAxisCircle Γ o e r) {d : E3}
    (hd : ‖d‖ = 1) (hde : inner ℝ d e = 0) : inner ℝ (B (o + r • d)) (cross e d) ≠ 0 := sorry

/-- A unit vector normal to `e`, taken from the circle. -/
theorem PreferredAxis_direction {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {o e : E3}
    {r : ℝ} (hF : IsAngularFilling U Γ B p s I) (hΓ : IsAxisCircle Γ o e r) :
    ∃ d : E3, ‖d‖ = 1 ∧ inner ℝ d e = 0 := sorry

/-! ### Integer algebra -/

theorem PreferredInt_perp {p q a b : ℤ} (hpq : IsCoprime p q) (h : p * a + q * b = 0) :
    ∃ j : ℤ, a = -(j * q) ∧ b = j * p := by
  obtain ⟨x, y, hxy⟩ := hpq
  refine ⟨x * b - y * a, ?_, ?_⟩
  · linear_combination x * h - a * hxy
  · linear_combination y * h - b * hxy

theorem PreferredInt_unit {j a b : ℤ} (h : IsCoprime (j * a) (j * b)) : j = 1 ∨ j = -1 := by
  obtain ⟨x, y, hxy⟩ := h
  exact Int.isUnit_iff.mp (IsUnit.of_mul_eq_one (x * a + y * b) (by linear_combination hxy))

/-- The core windings are `±(M, -N)` and the winding matrix is unimodular. -/
theorem PreferredInt_main {M N p q k₁ k₂ n₁ n₂ : ℤ} (hMN : IsCoprime M N) (hk : IsCoprime k₁ k₂)
    (hB : M * p - N * q = 0) (hW : p * k₁ + q * k₂ = 0) (hZ : p * n₁ + q * n₂ = 1) :
    ((k₁ = M ∧ k₂ = -N) ∨ (k₁ = -M ∧ k₂ = N)) ∧
      (k₁ * n₂ - k₂ * n₁ = 1 ∨ k₁ * n₂ - k₂ * n₁ = -1) := by
  have hpq : IsCoprime p q := ⟨n₁, n₂, by linear_combination hZ⟩
  obtain ⟨j, hj1, hj2⟩ := PreferredInt_perp hpq hW
  obtain ⟨i, hi1, hi2⟩ := PreferredInt_perp hpq (show p * M + q * (-N) = 0 by linear_combination hB)
  have hN : N = -(i * p) := by linear_combination -hi2
  have hj : j = 1 ∨ j = -1 := by
    apply PreferredInt_unit (a := -q) (b := p)
    rw [hj1, hj2] at hk
    convert hk using 2; ring
  have hi : i = 1 ∨ i = -1 := by
    apply PreferredInt_unit (a := -q) (b := -p)
    rw [hi1, hN] at hMN
    convert hMN using 2 <;> ring
  refine ⟨?_, ?_⟩
  · rcases hj with rfl | rfl <;> rcases hi with rfl | rfl
    · exact Or.inl ⟨by linear_combination hj1 - hi1, by linear_combination hj2 + hN⟩
    · exact Or.inr ⟨by linear_combination hj1 + hi1, by linear_combination hj2 - hN⟩
    · exact Or.inr ⟨by linear_combination hj1 + hi1, by linear_combination hj2 - hN⟩
    · exact Or.inl ⟨by linear_combination hj1 - hi1, by linear_combination hj2 + hN⟩
  · rcases hj with rfl | rfl
    · right; linear_combination n₂ * hj1 - n₁ * hj2 - hZ
    · left; linear_combination n₂ * hj1 - n₁ * hj2 + hZ

/-! ### One representation -/

/-- The circle data for one leaf and one primitive representation. -/
theorem PreferredRep_main {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (hF : IsAngularFilling U Γ B p s I) {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    (hR : IsRotationSymmetry U Γ B s I o e) {t : ℝ} (ht : t ∈ I) {X : ℝ × ℝ → E3} {M N : ℤ}
    {b : ℝ → ℝ} (hrep : IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b) {d : E3}
    (hd : ‖d‖ = 1) (hde : inner ℝ d e = 0) :
    ∃ k₁ k₂ n₁ n₂ : ℤ,
      (∀ a c : ℤ, HasWinding (fun τ => coreProjection o e r (X ((a : ℝ) * τ, (c : ℝ) * τ)))
        (a * k₁ + c * k₂)) ∧
      (∀ a c : ℤ, HasWinding (fun τ => azimuthProjection o e d (X ((a : ℝ) * τ, (c : ℝ) * τ)))
        (a * n₁ + c * n₂)) ∧
      ((k₁ = M ∧ k₂ = -N) ∨ (k₁ = -M ∧ k₂ = N)) ∧
      (k₁ * n₂ - k₂ * n₁ = 1 ∨ k₁ * n₂ - k₂ * n₁ = -1) := by
  set S := leaf (U \ Γ) s t with hS
  obtain ⟨hX, hph⟩ := hrep
  have he : ‖e‖ = 1 := hΓ.1
  have hXc : Continuous X := hX.contDiff.continuous
  have hXS : ∀ u, X u ∈ S := fun u => hX.range_eq ▸ Set.mem_range_self u
  have hXU : ∀ u, X u ∈ U \ Γ := fun u => (hXS u).1
  -- the two planar maps on the chart
  set gW : ℝ × ℝ → ℝ × ℝ := fun u => coreProjection o e r (X u) with hgW
  set gZ : ℝ × ℝ → ℝ × ℝ := fun u => azimuthProjection o e d (X u) with hgZ
  have hgWc : Continuous gW := (PreferredCore_continuous o e r).comp hXc
  have hgZc : Continuous gZ := (PreferredAzimuth_continuous o e d).comp hXc
  have hgW0 : ∀ u, gW u ≠ 0 := fun u => PreferredCore_ne_zero hΓ (hXU u).2
  have hgZ0 : ∀ u, gZ u ≠ 0 := fun u =>
    PreferredLeaf_offAxis U Γ B p s I hF o e r hΓ hR t ht d hd hde (X u) (hXS u)
  have hgWp : ∀ (u : ℝ × ℝ) (a b : ℤ), gW (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = gW u :=
    fun u a b => by simp only [hgW, PreferredChart_periodic hX]
  have hgZp : ∀ (u : ℝ × ℝ) (a b : ℤ), gZ (u + ((a : ℝ) * (2 * π), (b : ℝ) * (2 * π))) = gZ u :=
    fun u a b => by simp only [hgZ, PreferredChart_periodic hX]
  obtain ⟨AW, k₁, k₂, hAWc, hAWrep, hAWlat⟩ := PreferredArgument_exists hgWc hgW0 hgWp
  obtain ⟨AZ, n₁, n₂, hAZc, hAZrep, hAZlat⟩ := PreferredArgument_exists hgZc hgZ0 hgZp
  have hWwind := PreferredArgument_winding hgWc hAWc hgWp hAWrep hAWlat
  have hZwind := PreferredArgument_winding hgZc hAZc hgZp hAZrep hAZlat
  -- the rotation orbit through `X 0`
  set γ : ℝ → E3 := fun v => rotatePoint o e v (X 0) with hγ
  have hγS : ∀ v, γ v ∈ S := by
    intro v
    have h := (hR v).2.2 t ht
    rw [hS, ← h]
    exact ⟨X 0, hXS 0, rfl⟩
  obtain ⟨c, hcc, hc0, hcX⟩ := PreferredChart_lift hX γ (PreferredRot_continuous o e (X 0)) hγS 0
    (by simp [hγ, rotatePoint, rotateVector])
  have hmem : (2 * π) ∈ Set.Icc (0 : ℝ) (2 * π) := ⟨by positivity, le_rfl⟩
  obtain ⟨⟨P, hP⟩, ⟨Q, hQ⟩⟩ := (hX.fibers (c (2 * π)) 0).1 (by
    rw [hcX _ hmem]; exact PreferredRot_two_pi o e (X 0))
  have hc1 : c (2 * π) = ((P : ℝ) * (2 * π), (Q : ℝ) * (2 * π)) := by
    ext
    · simpa using hP
    · simpa using hQ
  -- pairings along the orbit
  have hW : P * k₁ + Q * k₂ = 0 := by
    have := PreferredArgument_pairing (w := 0) hAWc hAWrep hAWlat hcc hc0 hc1 (fun v hv => by
      simp only [Int.cast_zero, zero_mul, cos_zero, sin_zero, one_mul, sub_zero, zero_add,
        Prod.mk.eta]
      simp only [hgW, hcX v hv, hγ, PreferredRot_core he])
    exact this
  have hZ : P * n₁ + Q * n₂ = 1 := by
    have := PreferredArgument_pairing (w := 1) hAZc hAZrep hAZlat hcc hc0 hc1 (fun v hv => by
      simp only [Int.cast_one, one_mul]
      simp only [hgZ, hcX v hv, hγ, PreferredRot_azimuth he hde])
    exact this
  -- the waveform along the orbit
  have hB : M * P - N * Q = 0 := by
    by_contra hne
    obtain ⟨hcop, hper, ⟨u₁, u₂, hne'⟩, hval⟩ := hph
    set f : ℝ → ℝ := fun v => (M : ℝ) * (c v).1 - (N : ℝ) * (c v).2 with hf
    have hfc : ContinuousOn f (Set.Icc 0 (2 * π)) := by
      have h1 : ContinuousOn (fun v => (c v).1) (Set.Icc 0 (2 * π)) :=
        continuous_fst.comp_continuousOn hcc
      have h2 : ContinuousOn (fun v => (c v).2) (Set.Icc 0 (2 * π)) :=
        continuous_snd.comp_continuousOn hcc
      exact (h1.const_smul (M : ℝ)).sub (h2.const_smul (N : ℝ))
    have hconst : ∀ v ∈ Set.Icc 0 (2 * π), b (f v) = b (f 0) := by
      intro v hv
      have h1 := hval (c v)
      have h2 := hval (c 0)
      simp only [hf]
      rw [← h1, ← h2, hcX v hv, hc0]
      simp only [hγ]
      rw [(hR v).2.1 (X 0) (hXU 0).1, PreferredRot_norm he]
    have hjump : 2 * π ≤ |f (2 * π) - f 0| := by
      have hval1 : f (2 * π) - f 0 = ((M * P - N * Q : ℤ) : ℝ) * (2 * π) := by
        simp only [hf, hc1, hc0, Prod.fst_zero, Prod.snd_zero]
        push_cast; ring
      rw [hval1, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 * π)]
      have : (1 : ℝ) ≤ |((M * P - N * Q : ℤ) : ℝ)| := by
        rw [← Int.cast_abs]
        exact_mod_cast Int.one_le_abs hne
      nlinarith [pi_pos]
    exact hne' (PreferredPhase_const hper (by positivity) hfc hconst hjump u₁ u₂)
  have hMN : IsCoprime M N := by
    rw [Int.isCoprime_iff_gcd_eq_one, Int.gcd_eq_natAbs]; exact hph.1
  have hk : IsCoprime k₁ k₂ := by
    refine PreferredLeaf_meridian U Γ B p s I hF o e r hΓ hR t ht X hX k₁ k₂ ⟨?_, ?_⟩
    · simpa [hgW] using hWwind 1 0
    · simpa [hgW] using hWwind 0 1
  exact ⟨k₁, k₂, n₁, n₂, hWwind, hZwind, PreferredInt_main hMN hk hB hW hZ⟩

/-! ### One leaf -/

/-- Part 2 for one representation, for either normal. -/
theorem PreferredRep_windings {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (hF : IsAngularFilling U Γ B p s I) {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    (hR : IsRotationSymmetry U Γ B s I o e) {t : ℝ} (ht : t ∈ I) {X : ℝ × ℝ → E3} {M N : ℤ}
    {b : ℝ → ℝ} (hrep : IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b) :
    HasWindingPair (coreProjection o e r) X M (-N) ∨
      HasWindingPair (coreProjection o e r) X (-M) N := by
  obtain ⟨d, hd, hde⟩ := PreferredAxis_direction hF hΓ
  obtain ⟨k₁, k₂, n₁, n₂, hW, -, hk, -⟩ := PreferredRep_main hF hΓ hR ht hrep hd hde
  have h1 : HasWindingPair (coreProjection o e r) X k₁ k₂ :=
    ⟨by simpa using hW 1 0, by simpa using hW 0 1⟩
  rcases hk with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact Or.inl h1
  · exact Or.inr h1

/-- Part 1: a primitive representation in the preferred marking. -/
theorem PreferredLeaf_exists {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (hF : IsAngularFilling U Γ B p s I) {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    (hR : IsRotationSymmetry U Γ B s I o e) {t : ℝ} (ht : t ∈ I) :
    ∃ (X : ℝ × ℝ → E3) (M N : ℤ) (b : ℝ → ℝ),
      IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b ∧ IsPreferredMarking B o e r X := by
  obtain ⟨X, M, N, b, hrep⟩ := hF.angular t ht
  obtain ⟨d, hd, hde⟩ := PreferredAxis_direction hF hΓ
  have hfield := PreferredAxis_field hF hΓ hd hde
  -- the normal `f` orienting the circle by `B`
  obtain ⟨f, hf, hfpos, hΓf, hRf, hdf⟩ : ∃ f : E3, (f = e ∨ f = -e) ∧
      0 < inner ℝ (B (o + r • d)) (cross f d) ∧ IsAxisCircle Γ o f r ∧
      IsRotationSymmetry U Γ B s I o f ∧ inner ℝ d f = 0 := by
    rcases lt_or_gt_of_ne hfield with hneg | hpos
    · refine ⟨-e, Or.inr rfl, ?_, PreferredCircle_neg hΓ, PreferredRotation_neg hR, ?_⟩
      · rw [cross_neg_left', inner_neg_right]; linarith
      · rw [inner_neg_right, hde, neg_zero]
    · exact ⟨e, Or.inl rfl, hpos, hΓ, hR, hde⟩
  obtain ⟨k₁, k₂, n₁, n₂, hW, hZ, -, hdet⟩ := PreferredRep_main hF hΓf hRf ht hrep hd hdf
  set δ : ℤ := k₁ * n₂ - k₂ * n₁ with hδ
  have hδ2 : δ * δ = 1 := by rcases hdet with h | h <;> rw [h] <;> norm_num
  refine ⟨fun u => X (((-(δ * n₂) : ℤ) : ℝ) * u.1 + ((-(δ * k₂) : ℤ) : ℝ) * u.2,
      ((δ * n₁ : ℤ) : ℝ) * u.1 + ((δ * k₁ : ℤ) : ℝ) * u.2),
    M * (-(δ * n₂)) - N * (δ * n₁), N * (δ * k₁) - M * (-(δ * k₂)), b,
    PreferredChart_remark hrep _ _ _ _ ?_, f, d, hf, hd, hdf, hfpos, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · rcases hdet with h | h
    · right; linear_combination δ ^ 2 * hδ - (δ ^ 2 + δ + 1) * h
    · left; linear_combination δ ^ 2 * hδ - (δ ^ 2 - δ + 1) * h
  · convert hW (-(δ * n₂)) (δ * n₁) using 1
    · funext τ; simp
    · linear_combination hδ2 - δ * hδ
  · convert hW (-(δ * k₂)) (δ * k₁) using 1
    · funext τ; simp
    · ring
  · convert hZ (-(δ * n₂)) (δ * n₁) using 1
    · funext τ; simp
    · ring
  · convert hZ (-(δ * k₂)) (δ * k₁) using 1
    · funext τ; simp
    · linear_combination δ * hδ - hδ2

/-- Part 2 in the preferred marking. -/
theorem PreferredRep_marked {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (hF : IsAngularFilling U Γ B p s I) {o e : E3} {r : ℝ} (hΓ : IsAxisCircle Γ o e r)
    (hR : IsRotationSymmetry U Γ B s I o e) {t : ℝ} (ht : t ∈ I) {X : ℝ × ℝ → E3} {M N : ℤ}
    {b : ℝ → ℝ} (hrep : IsPrimitiveRepresentation (leaf (U \ Γ) s t) B s X M N b)
    (hpref : IsPreferredMarking B o e r X) : (M = 1 ∨ M = -1) ∧ N = 0 := by
  obtain ⟨f, d, hf, -, -, -, ⟨hW1, hW2⟩, -⟩ := hpref
  have key : ∀ f : E3, IsAxisCircle Γ o f r → IsRotationSymmetry U Γ B s I o f →
      HasWindingPair (coreProjection o f r) X (-1) 0 → (M = 1 ∨ M = -1) ∧ N = 0 := by
    intro f hΓf hRf ⟨h1, h2⟩
    rcases PreferredRep_windings hF hΓf hRf ht hrep with ⟨g1, g2⟩ | ⟨g1, g2⟩
    · have e1 := PreferredWinding_unique h1 g1
      have e2 := PreferredWinding_unique h2 g2
      exact ⟨Or.inr (by omega), by omega⟩
    · have e1 := PreferredWinding_unique h1 g1
      have e2 := PreferredWinding_unique h2 g2
      exact ⟨Or.inl (by omega), by omega⟩
  rcases hf with hfe | hfe
  · rw [hfe] at hW1 hW2
    exact key e hΓ hR ⟨hW1, hW2⟩
  · rw [hfe] at hW1 hW2
    exact key (-e) (PreferredCircle_neg hΓ) (PreferredRotation_neg hR) ⟨hW1, hW2⟩

end QS

open QS in
public theorem QS.PreferredHelicity.proof : QS.PreferredHelicity := by
  intro U Γ B p s I hF o e r hΓ hR t ht
  refine ⟨PreferredLeaf_exists hF hΓ hR ht, fun X M N b hrep => ⟨?_, fun hpref => ?_⟩⟩
  · exact PreferredRep_windings hF hΓ hR ht hrep
  · exact PreferredRep_marked hF hΓ hR ht hrep hpref
