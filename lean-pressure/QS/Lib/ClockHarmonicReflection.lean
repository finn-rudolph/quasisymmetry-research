module

public import QS.Lib.ClockCurveExclusionCases
public import QS.Lib.ClockCurveExclusionRational
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! X152 A §4 at one formal Taylor center. The involution exchanging
V and V* fixes K and negates S. In the matched case another involution
negates z and fixes both K and S. Neither uses a second real center. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic

open TaylorField ActiveClock Polynomial Rational IntermediateField
open scoped ComplexConjugate

noncomputable section

variable {u : Curve} {b : ℂ}

def S (u : Curve) := -u.x / c u.n

theorem AS (u : Curve) : u.A = -(u.K * S u) := by
  unfold A S
  ring

theorem xS (u : Curve) : u.x = -(c u.n * S u) := by
  rw [S,mul_div_cancel₀ _ u.cn,neg_neg]

theorem S_sq (h : u.Conic b) :
    S u ^ 2 = -1 + 2 * c u.meanAt * u.k⁻¹ ^ 2 - u.k⁻¹ ^ 4 := by
  have he := u.F_id
  rw [h.mean,AS,K] at he
  have hk := u.nk
  field_simp
  linear_combination -he

theorem tr_deriv {x : Ser} (h : LaurentSeries.derivative ℂ x ≠ 0) : Transcendental ℂ x := by
  intro ha
  have hb := mem_algebraicClosure_iff.mpr ha
  rw [eq_bot_of_isAlgClosed_of_isAlgebraic (algebraicClosure ℂ Ser),mem_bot] at hb
  obtain ⟨a,ha⟩ := hb
  exact h (by rw [← (algebraMap_C a).symm.trans ha, TaylorField.derivative_C])

def substAt {z : Ser} (h : Transcendental ℂ z) : Rational.Rat →ₐ[ℂ] Ser :=
  RatFunc.liftAlgHom (aeval z)
    (nonZeroDivisors_le_comap_nonZeroDivisors_of_injective _
      (transcendental_iff_injective.mp h))

theorem subst_X {z : Ser} (h : Transcendental ℂ z) : substAt h X₀ = z := by
  rw [X₀,← RatFunc.algebraMap_X]
  unfold substAt
  simpa using RatFunc.liftAlgHom_apply_div (aeval z)
    (nonZeroDivisors_le_comap_nonZeroDivisors_of_injective _
      (transcendental_iff_injective.mp h)) X 1

/-- Two values of the same rational function. -/
def Link (f g : Rational.Rat →ₐ[ℂ] Ser) (a b : Ser) : Prop := ∃ r, f r = a ∧ g r = b

namespace Link
variable {f g : Rational.Rat →ₐ[ℂ] Ser} {a b d e : Ser}

theorem unique (h : Link f g a b) (h' : Link f g a d) : b = d := by
  obtain ⟨r,hr,rfl⟩ := h
  obtain ⟨s,hs,rfl⟩ := h'
  rw [f.injective (hr.trans hs.symm)]

theorem const (f g : Rational.Rat →ₐ[ℂ] Ser) (x : ℂ) : Link f g (c x) (c x) :=
  ⟨Rational.C₀ x,(f.commutes x).trans (algebraMap_C _),(g.commutes x).trans (algebraMap_C _)⟩

theorem zero (f g : Rational.Rat →ₐ[ℂ] Ser) : Link f g 0 0 := ⟨0,map_zero _,map_zero _⟩

theorem add (h : Link f g a b) (h' : Link f g d e) : Link f g (a+d) (b+e) := by
  obtain ⟨r,rfl,rfl⟩ := h
  obtain ⟨s,rfl,rfl⟩ := h'
  exact ⟨r+s,map_add _ _ _,map_add _ _ _⟩

theorem sub (h : Link f g a b) (h' : Link f g d e) : Link f g (a-d) (b-e) := by
  obtain ⟨r,rfl,rfl⟩ := h
  obtain ⟨s,rfl,rfl⟩ := h'
  exact ⟨r-s,map_sub _ _ _,map_sub _ _ _⟩

theorem mul (h : Link f g a b) (h' : Link f g d e) : Link f g (a*d) (b*e) := by
  obtain ⟨r,rfl,rfl⟩ := h
  obtain ⟨s,rfl,rfl⟩ := h'
  exact ⟨r*s,map_mul _ _ _,map_mul _ _ _⟩

theorem div (h : Link f g a b) (h' : Link f g d e) : Link f g (a/d) (b/e) := by
  obtain ⟨r,rfl,rfl⟩ := h
  obtain ⟨s,rfl,rfl⟩ := h'
  exact ⟨r/s,map_div₀ _ _ _,map_div₀ _ _ _⟩

theorem pow (h : Link f g a b) (m : ℕ) : Link f g (a^m) (b^m) := by
  obtain ⟨r,rfl,rfl⟩ := h
  exact ⟨r^m,map_pow _ _ _,map_pow _ _ _⟩

theorem poly (h : Link f g a b) (p : ℂ[X]) : Link f g (aeval a p) (aeval b p) := by
  induction p using Polynomial.induction_on with
  | C x => rw [aeval_C,aeval_C,algebraMap_C]; exact const _ _ _
  | add p q hp hq => rw [map_add,map_add]; exact hp.add hq
  | monomial n x ih =>
    rw [pow_succ,← mul_assoc,map_mul (aeval a),map_mul (aeval b),aeval_X,aeval_X]
    exact ih.mul h

theorem neg_zero (h : Link f g a (-a)) (h' : Link f g a a) : a = 0 := by
  have he := h.unique h'
  exact (mul_eq_zero.mp (show 2 * a = 0 by linear_combination -he)).resolve_left two_ne

end Link

theorem coord (u : Curve) :
    u.K = (u.V + laurentConj u.V)/2 + u.F ∧
    S u = (laurentConj u.V - u.V) / (2 * c Complex.I * u.K) := by
  rw [u.cV,V,AS]
  constructor
  · have hn := two_ne; field_simp; ring
  · have ni := (map_ne_zero c).mpr Complex.I_ne_zero
    have hk := u.nK
    have nt := two_ne
    field_simp
    ring

theorem mirror (h : u.Conic b) :
    ∃ f g, Link f g u.K u.K ∧ Link f g (S u) (-S u) := by
  have h₀ : Transcendental ℂ u.V := by
    intro ha
    have hb := mem_algebraicClosure_iff.mpr ha
    rw [eq_bot_of_isAlgClosed_of_isAlgebraic (algebraicClosure ℂ Ser),mem_bot] at hb
    obtain ⟨a,ha⟩ := hb
    have he := (coord u).1
    rw [h.mean,← (algebraMap_C a).symm.trans ha,conj_c,← map_ofNat c 2,
      ← map_add,← map_div₀,← map_add] at he
    exact u.DK_ne (by rw [he,TaylorField.derivative_C])
  have h₁ : Transcendental ℂ (laurentConj u.V) := by
    intro ha
    have hb := mem_algebraicClosure_iff.mpr ha
    rw [eq_bot_of_isAlgClosed_of_isAlgebraic (algebraicClosure ℂ Ser),mem_bot] at hb
    obtain ⟨a,ha⟩ := hb
    have he := congrArg laurentConj ((algebraMap_C a).symm.trans ha)
    rw [conj_c,u.cV,map_sub,map_sub,map_mul,u.cK,u.cF,conj_c,Complex.conj_I,
      map_neg,u.cA] at he
    have he : c (conj a) = u.V := by rw [he,V]; ring
    exact h₀ (he ▸ (show IsAlgebraic ℂ (c (conj a)) by
      rw [← algebraMap_C]; apply isAlgebraic_algebraMap))
  let f := substAt h₀
  let g := substAt h₁
  have hV : Link f g u.V (laurentConj u.V) := ⟨X₀,subst_X _,subst_X _⟩
  have hF : Link f g u.F u.F := h.mean.symm ▸ Link.const _ _ _
  have hw : Link f g (laurentConj u.V) u.V := by
    have ht := ((hF.pow 2).sub (Link.const f g 1)).div hV
    rw [map_one,← u.product,mul_div_cancel_left₀ _ h.nonzero,
      mul_div_cancel_right₀ _ ((map_ne_zero laurentConj).mpr h.nonzero)] at ht
    exact ht
  have hK := (((hV.add hw).div (Link.const f g 2)).add hF)
  rw [map_ofNat,add_comm (laurentConj u.V) u.V,← (coord u).1] at hK
  refine ⟨f,g,hK,?_⟩
  have ht := (hw.sub hV).div (((Link.const f g 2).mul (Link.const f g Complex.I)).mul hK)
  rw [map_ofNat,← (coord u).2] at ht
  rw [show (u.V-laurentConj u.V) / (2 * c Complex.I * u.K) = -S u by rw [(coord u).2]; ring] at ht
  exact ht

theorem separate (h : u.Conic b) {P Q : ℂ[X]}
    (he : aeval u.K P + S u * aeval u.K Q = 0) : P = 0 ∧ Q = 0 := by
  obtain ⟨f,g,hK,hS⟩ := mirror h
  have ht := (hK.poly P).add (hS.mul (hK.poly Q))
  rw [he] at ht
  have he' := ht.unique (Link.zero f g)
  have hq : aeval u.K Q = 0 := by
    apply mul_left_cancel₀ (show S u ≠ 0 from div_ne_zero (neg_ne_zero.mpr h.strong) u.cn)
    rw [mul_zero]
    have hn := two_ne
    apply mul_left_cancel₀ hn
    rw [mul_zero]
    linear_combination he - he'
  rw [hq,mul_zero,add_zero] at he
  have hi := transcendental_iff_injective.mp (tr_deriv u.DK_ne)
  exact ⟨hi (he.trans (map_zero _).symm), hi (hq.trans (map_zero _).symm)⟩

end
end QS.ClockCurve.Curve.Harmonic
