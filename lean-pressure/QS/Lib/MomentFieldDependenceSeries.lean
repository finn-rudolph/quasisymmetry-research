module

public import QS.Lib.MomentFieldOrder
public import QS.Lib.MomentFieldDeriv
public import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Puiseux coefficients with a coefficient derivation (field library, lane M227)

X156 §3 compares **leading coefficients**, algebraic functions of `r`, of Puiseux expansions at a
place over `z = ∞` (`z = m`), and uses that `d/dr` acts on them by termwise differentiation. This
file states that structure abstractly and derives its calculus.

* `IsSeriesCoef ord coef`: `coef q f ∈ κ` is the coefficient of `z^{-q}` (order `q`) of `f`:
  additive, the coefficient of a product at the sum of two lower bounds is the product of the
  coefficients, nonzero at the order of `f ≠ 0`, zero below it, `coef 0 c = c` on `ℝ`.
* `exists_puiseux_coef` (**open**, general): Newton–Puiseux at `z = ∞` over the algebraic closure
  `κ` of `ℂ(r)`, with `∂_r` acting termwise (`coef q (∂_r f) = δ (coef q f)`), `∂_z` raising
  orders by one, and the chain rule `D = D r · ∂_r + D z · ∂_z` on `F`.
* `IsSeriesCoef` calculus: `coef_zero`, `coef_neg`, `coef_sub`, `ord_eq_of_coef`, ….
* `IsDotCoef`: a derivation `d` of the field that does not lower orders and acts at every lower
  bound by `δ` (for `d = D / D r` with `D z / D r` of order `≥ 0` it follows from the chain rule,
  `MomentFieldDependenceState`).

Nothing here depends on a physical example.
-/

@[expose] public section

namespace QS.MomentField

section Coef

variable {L κ : Type*} [Field L] [Algebra ℝ L] [Field κ] [Algebra ℝ κ]

/-- `coef q f` is the coefficient of order `q` of `f` in a Puiseux expansion at the place `ord`
(the coefficient of `z^{-q}` when `ord z = -1`). -/
structure IsSeriesCoef (ord : L → ℚ) (coef : ℚ → L → κ) : Prop where
  add : ∀ q f g, coef q (f + g) = coef q f + coef q g
  mul : ∀ a b f g, OrdGe ord f a → OrdGe ord g b → coef (a + b) (f * g) = coef a f * coef b g
  lead : ∀ f, f ≠ 0 → coef (ord f) f ≠ 0
  low : ∀ q f, f ≠ 0 → q < ord f → coef q f = 0
  const : ∀ c : ℝ, coef 0 (algebraMap ℝ L c) = algebraMap ℝ κ c

namespace IsSeriesCoef

variable {ord : L → ℚ} {coef : ℚ → L → κ} (hc : IsSeriesCoef ord coef)
include hc

theorem coef_zero (q : ℚ) : coef q 0 = 0 := by
  have := hc.add q 0 0
  rw [add_zero] at this
  linear_combination -this

theorem coef_neg (q : ℚ) (f : L) : coef q (-f) = -coef q f := by
  have := hc.add q f (-f)
  rw [add_neg_cancel, hc.coef_zero] at this
  linear_combination -this

theorem coef_sub (q : ℚ) (f g : L) : coef q (f - g) = coef q f - coef q g := by
  rw [sub_eq_add_neg, hc.add, hc.coef_neg, ← sub_eq_add_neg]

/-- A lower bound strictly above `q` kills the coefficient at `q`. -/
theorem coef_eq_zero_of_ordGe {q q' : ℚ} {f : L} (hf : OrdGe ord f q') (hlt : q < q') :
    coef q f = 0 := by
  rcases hf with hf | hf
  · rw [hf, hc.coef_zero]
  · by_cases hf0 : f = 0
    · rw [hf0, hc.coef_zero]
    · exact hc.low q f hf0 (lt_of_lt_of_le hlt hf)

/-- A nonzero coefficient at a lower bound is the leading one: `f ≠ 0` and `ord f = q`. -/
theorem ord_eq_of_coef {q : ℚ} {f : L} (hf : OrdGe ord f q) (hq : coef q f ≠ 0) :
    f ≠ 0 ∧ ord f = q := by
  have hf0 : f ≠ 0 := fun h => hq (by rw [h, hc.coef_zero])
  refine ⟨hf0, ?_⟩
  rcases hf with hf | hf
  · exact absurd hf hf0
  · by_contra hne
    exact hq (hc.low q f hf0 (lt_of_le_of_ne hf (Ne.symm hne)))

/-- A vanishing coefficient at a lower bound raises the bound (strictly, as an order). -/
theorem lt_ord_of_coef {q : ℚ} {f : L} (hf : OrdGe ord f q) (hf0 : f ≠ 0) (hq : coef q f = 0) :
    q < ord f := by
  rcases hf with hf | hf
  · exact absurd hf hf0
  · rcases lt_or_eq_of_le hf with h | h
    · exact h
    · exact absurd (h ▸ hq) (hc.lead f hf0)

/-- The product rule at lower bounds, with the target order rewritten. -/
theorem coef_mul_of {a b c : ℚ} {f g : L} (hf : OrdGe ord f a) (hg : OrdGe ord g b)
    (h : a + b = c) : coef c (f * g) = coef a f * coef b g := by
  rw [← h]
  exact hc.mul a b f g hf hg

theorem coef_mul_const {a : ℚ} {c f : L} (hc0 : OrdGe ord c 0) (hf : OrdGe ord f a) :
    coef a (c * f) = coef 0 c * coef a f := by
  have := hc.mul 0 a c f hc0 hf
  rwa [zero_add] at this

theorem coef_algebraMap_mul (hR : ∀ c : ℝ, c ≠ 0 → ord (algebraMap ℝ L c) = 0) {a : ℚ} (c : ℝ)
    {f : L} (hf : OrdGe ord f a) : coef a (algebraMap ℝ L c * f) = algebraMap ℝ κ c * coef a f := by
  have hc0 : OrdGe ord (algebraMap ℝ L c) 0 := by
    by_cases h : c = 0
    · exact Or.inl (by rw [h, map_zero])
    · exact Or.inr (hR c h).ge
  rw [hc.coef_mul_const hc0 hf, hc.const]

theorem coef_ofNat (n : ℕ) [n.AtLeastTwo] : coef 0 (OfNat.ofNat n : L) = OfNat.ofNat n := by
  have := hc.const (OfNat.ofNat n)
  rwa [map_ofNat, map_ofNat] at this

theorem coef_one : coef 0 (1 : L) = 1 := by
  have := hc.const 1
  rwa [map_one, map_one] at this

variable (ho : IsOrder ord)
include ho

/-- The leading coefficient of a polynomial of degree `≤ 3` in `m` (`ord m = -1`,
`coef (-1) m = 1`) with coefficients of order `≥ 0`: the coefficient of `m^j` in order `-j`
when the higher coefficients vanish. -/
theorem coef_cubic {m c3 c2 c1 c0 : L} (hm : OrdGe ord m (-1)) (hm1 : coef (-1) m = 1)
    (h3 : OrdGe ord c3 0) (h2 : OrdGe ord c2 0) (h1 : OrdGe ord c1 0) (h0 : OrdGe ord c0 0) :
    (OrdGe ord (c3 * m ^ 3 + c2 * m ^ 2 + c1 * m + c0) (-3) ∧
      coef (-3) (c3 * m ^ 3 + c2 * m ^ 2 + c1 * m + c0) = coef 0 c3) ∧
    (c3 = 0 → OrdGe ord (c3 * m ^ 3 + c2 * m ^ 2 + c1 * m + c0) (-2) ∧
      coef (-2) (c3 * m ^ 3 + c2 * m ^ 2 + c1 * m + c0) = coef 0 c2) ∧
    (c3 = 0 → c2 = 0 → OrdGe ord (c3 * m ^ 3 + c2 * m ^ 2 + c1 * m + c0) (-1) ∧
      coef (-1) (c3 * m ^ 3 + c2 * m ^ 2 + c1 * m + c0) = coef 0 c1) := by
  have hm2 : OrdGe ord (m ^ 2) (-2) := (ho.ge_pow hm 2).mono (by norm_num)
  have hm3 : OrdGe ord (m ^ 3) (-3) := (ho.ge_pow hm 3).mono (by norm_num)
  have cm2 : coef (-2) (m ^ 2) = 1 := by
    rw [pow_two, hc.coef_mul_of hm hm (by norm_num), hm1, one_mul]
  have cm3 : coef (-3) (m ^ 3) = 1 := by
    rw [pow_succ, hc.coef_mul_of hm2 hm (by norm_num), cm2, hm1, one_mul]
  have t3 : OrdGe ord (c3 * m ^ 3) (-3) := (ho.ge_mul h3 hm3).mono (by norm_num)
  have t2 : OrdGe ord (c2 * m ^ 2) (-2) := (ho.ge_mul h2 hm2).mono (by norm_num)
  have t1 : OrdGe ord (c1 * m) (-1) := (ho.ge_mul h1 hm).mono (by norm_num)
  have z3 : OrdGe ord (0 * m ^ 3) 0 := by rw [zero_mul]; exact OrdGe.zero 0
  refine ⟨⟨ho.ge_add (ho.ge_add (ho.ge_add t3 (t2.mono (by norm_num))) (t1.mono (by norm_num)))
      (h0.mono (by norm_num)), ?_⟩, fun e3 => ⟨?_, ?_⟩, fun e3 e2 => ⟨?_, ?_⟩⟩
  · rw [hc.add, hc.add, hc.add, hc.coef_mul_of h3 hm3 (by norm_num), cm3,
      hc.coef_eq_zero_of_ordGe t2 (by norm_num), hc.coef_eq_zero_of_ordGe t1 (by norm_num),
      hc.coef_eq_zero_of_ordGe h0 (by norm_num)]
    ring
  · rw [e3, zero_mul, zero_add]
    exact ho.ge_add (ho.ge_add t2 (t1.mono (by norm_num))) (h0.mono (by norm_num))
  · rw [e3, zero_mul, zero_add, hc.add, hc.add, hc.coef_mul_of h2 hm2 (by norm_num), cm2,
      hc.coef_eq_zero_of_ordGe t1 (by norm_num), hc.coef_eq_zero_of_ordGe h0 (by norm_num)]
    ring
  · rw [e3, e2, zero_mul, zero_mul, zero_add, zero_add]
    exact ho.ge_add t1 (h0.mono (by norm_num))
  · rw [e3, e2, zero_mul, zero_mul, zero_add, zero_add, hc.add,
      hc.coef_mul_of h1 hm (by norm_num), hm1, hc.coef_eq_zero_of_ordGe h0 (by norm_num)]
    ring

end IsSeriesCoef

end Coef

section Open

variable {K : Type*} [Field K] [Algebra ℝ K]

/-- **Newton–Puiseux at `z = ∞` with the coefficient derivation (open).** Let `F` be finitely
generated over `ℝ`, containing `i` (`i² = -1`), `r` (transcendental over `ℝ`) and `z`, with every
element algebraic over `ℝ(i, r, z)`. Let `ord` be an order of `K`, trivial on `ℝ(i, r)`, with
`ord z = -1`. Then there are a field `κ ⊇ ℝ` with a derivation `δ` and coefficient maps
`coef : ℚ → F → κ` (`IsSeriesCoef`), normalized by `coef (-1) z = 1`, with `δ (coef 0 r) = 1` and
every coefficient algebraic over `ℝ(coef 0 i, coef 0 r)`, and maps `∂_r, ∂_z : F → F` with

* the chain rule `D f = D r · ∂_r f + D z · ∂_z f` on `F` for every derivation `D` of `K`
  killing `ℝ` and `i`;
* termwise differentiation of coefficients: `coef q (∂_r f) = δ (coef q f)`;
* `∂_z` raises orders by at least one.

Source: X156/rigidity §2 "We recall the degree convention" and §3 ("at a place over `m = ∞` with
coefficient field `\overline{ℂ(r)}` … the dot derivative … acts at the top degree by ordinary
coefficient differentiation in `r`"), X156 REVIEW §3 (Kedlaya). Proof outline: `F` is a function
field of one variable over `k = ℂ(r)`; the restriction of `ord` is a place over `z = ∞`, given by an
embedding `F → k̄((z^{-1/e}))` (Newton–Puiseux in characteristic zero) with `ord` the
`z^{-1}`-adic order (`ord z = -1` fixes the normalization). `κ = k̄` with the unique extension `δ`
of `d/dr`; `coef q f` is the coefficient of `z^{-q}`. The coordinate derivations `∂_r, ∂_z` of
`k(z)` extend uniquely to the separable extension `F`; termwise `d/dr` and `d/dz` on
`k̄((z^{-1/e}))` restrict to them by uniqueness, which gives the two order statements; the chain
rule holds on `ℝ(i, r, z)` and extends by uniqueness. Mathlib has no Newton–Puiseux theorem. -/
theorem exists_puiseux_coef [CharZero K] {I r z : K} (hI : I ^ 2 = -1)
    {F : IntermediateField ℝ K} (hfg : ∃ S : Set K, S.Finite ∧ F = IntermediateField.adjoin ℝ S)
    (hIF : I ∈ F) (hrF : r ∈ F) (hzF : z ∈ F) (hr : Transcendental ℝ r)
    (halg : ∀ f ∈ F, IsAlgebraic (IntermediateField.adjoin ℝ ({I, r, z} : Set K)) f)
    {ord : K → ℚ} (ho : IsOrder ord)
    (hk : ∀ c ∈ IntermediateField.adjoin ℝ ({I, r} : Set K), c ≠ 0 → ord c = 0)
    (hz : ord z = -1) :
    ∃ (κ : Type) (_ : Field κ) (_ : Algebra ℝ κ) (δ : κ → κ) (coef : ℚ → F → κ)
      (dr dz : F → F),
      IsRealDeriv δ ∧ IsSeriesCoef (fun f : F => ord f) coef ∧
      coef (-1) ⟨z, hzF⟩ = 1 ∧ δ (coef 0 ⟨r, hrF⟩) = 1 ∧
      (∀ q f, IsAlgebraic (IntermediateField.adjoin ℝ ({coef 0 ⟨I, hIF⟩, coef 0 ⟨r, hrF⟩} : Set κ))
        (coef q f)) ∧
      (∀ D : K → K, IsRealDeriv D → D I = 0 → ∀ f : F,
        D f = D r * (dr f : K) + D z * (dz f : K)) ∧
      (∀ q f, coef q (dr f) = δ (coef q f)) ∧
      (∀ f : F, f ≠ 0 → OrdGe ord (dz f : K) (ord f + 1)) :=
  sorry

end Open

section Dot

variable {L κ : Type*} [Field L] [Algebra ℝ L] [Field κ] [Algebra ℝ κ]

/-- A derivation `d` of `L` that does not lower orders and acts on the coefficient at every lower
bound by the coefficient derivation `δ` (X156 §3: "the dot derivative preserves upper degree bounds
and acts at the top degree by ordinary coefficient differentiation in `r`"). -/
structure IsDotCoef (ord : L → ℚ) (coef : ℚ → L → κ) (δ : κ → κ) (d : L → L) : Prop where
  deriv : IsRealDeriv d
  ge : ∀ f q, OrdGe ord f q → OrdGe ord (d f) q
  top : ∀ f q, OrdGe ord f q → coef q (d f) = δ (coef q f)

/-- A map that acts termwise on coefficients does not lower orders. -/
theorem ordGe_of_coef_termwise {ord : L → ℚ} {coef : ℚ → L → κ} (hc : IsSeriesCoef ord coef)
    {δ : κ → κ} (hδ0 : δ 0 = 0) {f g : L} (h : ∀ q, coef q g = δ (coef q f)) {q : ℚ}
    (hf : OrdGe ord f q) : OrdGe ord g q := by
  by_cases hg0 : g = 0
  · exact Or.inl hg0
  by_contra hlt
  have hlt' : ord g < q := by
    rcases not_or.mp hlt with ⟨_, h2⟩
    exact lt_of_not_ge h2
  have := hc.lead g hg0
  rw [h, hc.coef_eq_zero_of_ordGe hf hlt', hδ0] at this
  exact this rfl

end Dot

end QS.MomentField
