module

public import QS.Lib.LaurentParameter
public import QS.Lib.LaurentDerivative
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Boundary coefficients in a rescaled Laurent parameter. The exponent is a lower
bound, so the boundary coefficient can vanish. -/

public section
namespace QS.LaurentBoundary

open HahnSeries LaurentSeries
variable {K : Type*} [Field K] {κ : K} {f g : LaurentSeries K} {i j : ℤ} {a b : K}

/-- In the parameter κτ the coefficients below i vanish and the coefficient at i is a. -/
structure At (κ : K) (f : LaurentSeries K) (i : ℤ) (a : K) : Prop where
  bound : (i : WithTop ℤ) ≤ f.orderTop
  coeff : f.coeff i = κ ^ i * a

theorem At.of_bound (hκ : κ ≠ 0) (h : (i : WithTop ℤ) ≤ f.orderTop) :
    At κ f i (f.coeff i / κ ^ i) := ⟨h, by field_simp⟩

theorem At.zero (κ : K) (i : ℤ) : At κ 0 i 0 := ⟨by simp, by simp⟩

theorem At.constant (κ : K) (a : K) : At κ (C a) 0 a := by
  refine ⟨?_, by simp [C_apply]⟩
  apply le_orderTop_iff_forall.mpr
  intro i hi
  simp [C_apply, show i ≠ 0 by exact (WithTop.coe_lt_coe.mp hi).ne]

theorem At.add (h : At κ f i a) (k : At κ g i b) : At κ (f + g) i (a + b) :=
  ⟨(le_min h.bound k.bound).trans min_orderTop_le_orderTop_add, by rw [coeff_add, h.coeff, k.coeff, mul_add]⟩

theorem At.neg (h : At κ f i a) : At κ (-f) i (-a) :=
  ⟨by simpa using h.bound, by simp [h.coeff]⟩

theorem At.lower (h : At κ f i a) (hlt : j < i) : At κ f j 0 :=
  ⟨(WithTop.coe_le_coe.mpr hlt.le).trans h.bound, by
    rw [coeff_eq_zero_of_lt_orderTop ((WithTop.coe_lt_coe.mpr hlt).trans_le h.bound), mul_zero]⟩

theorem At.strict (h : At κ f i 0) : (i : WithTop ℤ) < f.orderTop := by
  apply h.bound.lt_of_ne
  intro he
  exact coeff_orderTop_ne he.symm (by simpa using h.coeff)

theorem At.eq_order (h : At κ f i a) (hκ : κ ≠ 0) (ha : a ≠ 0) : f.orderTop = i :=
  le_antisymm (orderTop_le_of_coeff_ne_zero (h.coeff ▸ mul_ne_zero (zpow_ne_zero _ hκ) ha)) h.bound

theorem At.unique (h : At κ f i a) (k : At κ f i b) (hκ : κ ≠ 0) : a = b :=
  mul_left_cancel₀ (zpow_ne_zero _ hκ) (h.coeff.symm.trans k.coeff)

theorem At.mul (h : At κ f i a) (k : At κ g j b) (hκ : κ ≠ 0) : At κ (f*g) (i+j) (a*b) := by
  have hb : ((i+j : ℤ) : WithTop ℤ) ≤ (f*g).orderTop := by
    rw [orderTop_mul, WithTop.coe_add]
    exact add_le_add h.bound k.bound
  refine ⟨hb, ?_⟩
  rw [zpow_add₀ hκ, mul_mul_mul_comm, ← h.coeff, ← k.coeff]
  rcases h.bound.eq_or_lt with hf | hf
  · rcases k.bound.eq_or_lt with hg | hg
    · have hf' : f.order = i := WithTop.coe_injective ((order_eq_orderTop_of_ne_zero (by intro hz; simp [hz] at hf)).trans hf.symm)
      have hg' : g.order = j := WithTop.coe_injective ((order_eq_orderTop_of_ne_zero (by intro hz; simp [hz] at hg)).trans hg.symm)
      simpa [hf', hg', leadingCoeff_eq] using coeff_mul_order_add_order f g
    · rw [coeff_eq_zero_of_lt_orderTop hg, mul_zero]
      apply coeff_eq_zero_of_lt_orderTop
      rw [orderTop_mul, WithTop.coe_add, ← hf]
      exact WithTop.add_lt_add_left (by simp) hg
  · rw [coeff_eq_zero_of_lt_orderTop hf, zero_mul]
    apply coeff_eq_zero_of_lt_orderTop
    rw [orderTop_mul, WithTop.coe_add]
    exact (WithTop.add_lt_add_right (by simp) hf).trans_le (add_le_add_right k.bound _)

theorem At.inv (h : At κ f i a) (hκ : κ ≠ 0) (ha : a ≠ 0) : At κ f⁻¹ (-i) a⁻¹ := by
  have he := h.eq_order hκ ha
  have hf : f ≠ 0 := by intro hz; simp [hz] at he
  have hi := (order_eq_orderTop_of_ne_zero (inv_ne_zero hf)).symm
  have hz := orderTop_mul f f⁻¹
  rw [mul_inv_cancel₀ hf, orderTop_one, he, hi, ← WithTop.coe_add] at hz
  have hi' : f⁻¹.order = -i := by have := WithTop.coe_eq_zero.mp hz.symm; omega
  have hg := At.of_bound hκ (hi' ▸ hi.ge : ((-i : ℤ) : WithTop ℤ) ≤ f⁻¹.orderTop)
  have hp := h.mul hg hκ
  rw [mul_inv_cancel₀ hf, add_neg_cancel] at hp
  have hc := hp.coeff
  simp only [coeff_one, zpow_zero, one_mul] at hc
  convert hg using 1
  exact (eq_inv_of_mul_eq_one_right hc.symm).symm

theorem At.derivative (h : At κ f i a) (hκ : κ ≠ 0) :
    At κ (derivative K f) (i-1) (κ * i * a) := by
  constructor
  · apply le_orderTop_iff_forall.mpr
    intro j hj
    have hj' : j + 1 < i := by have := WithTop.coe_lt_coe.mp hj; omega
    rw [derivative_coeff, coeff_eq_zero_of_lt_orderTop ((WithTop.coe_lt_coe.mpr hj').trans_le h.bound), mul_zero]
  · rw [derivative_coeff, sub_add_cancel, h.coeff, zpow_sub₀ hκ, zpow_one]
    field_simp

/-- Use the integer algebra attached to a field also when a concrete series type
has an additional algebra structure induced through its coefficients. -/
abbrev IntegerDerivation (F : Type*) [Field F] := Derivation ℤ F F

@[expose] def ofAdditive {F : Type*} [Field F] (d : F →+ F) (hone : d 1 = 0)
    (hprod : ∀ f g, d (f*g) = f*d g+g*d f) : IntegerDerivation F where
  toLinearMap := d.toIntLinearMap
  map_one_eq_zero' := hone
  leibniz' := hprod

/-- The termwise derivation, with the canonical integer scalar action. -/
@[expose] noncomputable def intDerivative (K : Type*) [Field K] :
    IntegerDerivation (LaurentSeries K) :=
  ofAdditive (laurentDerivation K).toLinearMap.toAddMonoidHom (laurentDerivation K).map_one_eq_zero
    (laurentDerivation K).leibniz

/-- Multiply the termwise Laurent derivative by a Laurent-series speed. -/
@[expose] noncomputable def scaledDerivative (v : LaurentSeries K) :
    IntegerDerivation (LaurentSeries K) := v • intDerivative K

/-- Euler differentiation with θt = 2t. -/
@[expose] noncomputable def euler (t : LaurentSeries K) : IntegerDerivation (LaurentSeries K) :=
  scaledDerivative (2*t / derivative K t)

theorem euler_apply (t f : LaurentSeries K) :
    euler t f = 2*t / derivative K t * derivative K f := rfl

theorem At.euler_step [CharZero K] {t : LaurentSeries K} {n : ℤ}
    (ht : At κ t n 1) (hn : n ≠ 0) (hκ : κ ≠ 0) (h : At κ f i a) :
    At κ (euler t f) i ((2 * i / n) * a) := by
  have htwo : At κ (2 : LaurentSeries K) 0 2 := by rw [← map_ofNat (C : K →+* LaurentSeries K) 2]; exact At.constant κ 2
  have hd := ht.derivative hκ
  have hn' : (n : K) ≠ 0 := by exact_mod_cast hn
  have hi := hd.inv hκ (by simp [hκ, hn'])
  have hp := (((htwo.mul ht hκ).mul hi hκ).mul (h.derivative hκ) hκ)
  rw [euler_apply, div_eq_mul_inv]
  convert hp using 1 <;> first | omega | field_simp

theorem At.euler_iterate [CharZero K] {t : LaurentSeries K} {n : ℤ}
    (ht : At κ t n 1) (hn : n ≠ 0) (hκ : κ ≠ 0) (h : At κ f i a) (j : ℕ) :
    At κ ((euler t)^[j] f) i ((2 * i / n)^j * a) := by
  induction j with
  | zero => simpa using h
  | succ j ih =>
    rw [Function.iterate_succ_apply', pow_succ', mul_assoc]
    exact At.euler_step ht hn hκ ih

end QS.LaurentBoundary
