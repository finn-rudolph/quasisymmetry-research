module

public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Basic
import Mathlib.RingTheory.PowerBasis
import Mathlib.RingTheory.Algebraic.Integral
import Mathlib.FieldTheory.Minpoly.Field
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The logarithmic differential obstructions in M148 Props. 1 and 3.
Differentiating the monic minimal polynomial descends a logarithmic
derivative to the rational parameter field. -/

public section
namespace QS.ThreefoldFibreProof
open Polynomial IntermediateField
open scoped Polynomial IntermediateField

variable {K F : Type*} [Field K] [Field F] [Algebra K F]

/-- For an algebraic element of degree n with logarithmic derivative l
in a differential subfield, the nonzero constant coefficient of its
minimal polynomial has logarithmic derivative n*l. -/
theorem descend_log_derivative (D : Derivation K F F) (A : IntermediateField K F)
    (hs : ∀ a : A, D a ∈ A) (y : F) (hy : y ≠ 0) (ha : IsAlgebraic A y)
    (l : A) (hD : D y = (l : F)*y) :
    ∃ (n : ℕ) (c : A), 0 < n ∧ c ≠ 0 ∧ D (c : F) = n*(l : F)*(c : F) := by
  classical
  let p := minpoly A y
  let n := p.natDegree
  let c := p.coeff
  have hn : 0 < n := minpoly.natDegree_pos ha.isIntegral
  have hc0 : c 0 ≠ 0 := minpoly.coeff_zero_ne_zero ha.isIntegral hy
  have htop : c n = 1 := (minpoly.monic ha.isIntegral).coeff_natDegree
  have hsum : (∑ i : Fin n, (c i : F)*y^(i : ℕ)) + y^n = 0 := by
    have h := minpoly.aeval A y
    rw [aeval_eq_sum_range,Finset.sum_range_succ,← Fin.sum_univ_eq_sum_range] at h
    change (∑ i : Fin n, (c i : F)*y^(i : ℕ)) + (c n : F)*y^n = 0 at h
    simpa only [htop,OneMemClass.coe_one,one_mul] using h
  have hpow (i : ℕ) : D (y^i) = (i : F)*(l : F)*y^i := by
    induction i with
    | zero => simp
    | succ i ih => rw [pow_succ,Derivation.leibniz,hD,ih,Nat.cast_succ]; simp only [smul_eq_mul]; ring
  let g (i : Fin n) : A := ⟨D (c i : F), hs (c i)⟩ + ((i.val : A) - n)*l*c i
  have H : (∑ i : Fin n, g i • y^(i : ℕ)) = 0 := by
    have H1 := congrArg D hsum
    simp only [map_add,map_sum,Derivation.leibniz,smul_eq_mul,hpow,map_zero] at H1
    have H2 := congrArg (fun v : F => (n : F)*(l : F)*v) hsum
    simp only [mul_zero,mul_add,Finset.mul_sum] at H2
    have he : (∑ i : Fin n, g i • y^(i : ℕ)) =
        (∑ i : Fin n, ((c i : F)*((i.val : F)*(l : F)*y^(i : ℕ)) + y^(i : ℕ)*D (c i : F))) -
        ∑ i : Fin n, (n : F)*(l : F)*((c i : F)*y^(i : ℕ)) := by
      rw [← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro i _
      simp [g,Algebra.smul_def]
      ring
    rw [he]
    linear_combination H1 - H2
  have h0 := Fintype.linearIndependent_iff.mp (linearIndependent_pow (K := A) y) g H (⟨0,hn⟩ : Fin n)
  have h0' := congrArg A.val h0
  refine ⟨n,c 0,hn,hc0,?_⟩
  apply sub_eq_zero.mp
  simpa [g,sub_eq_add_neg] using h0'

/-- Eliminate an algebraic logarithmic derivative. If x is a separating
parameter with D(x) = P(x)/Q(x) and D(y) = l*y, then the rational function
r/s represented by the constant coefficient obeys this polynomial identity.
This argument works over any characteristic-zero coefficient field. -/
theorem rational_log_identity (D : Derivation K F F) (x y : F) (l : K) (P Q : K[X])
    (hx : Transcendental K x) (hy : y ≠ 0) (ha : IsAlgebraic K⟮x⟯ y)
    (hq : aeval x Q ≠ 0) (hdx : aeval x Q * D x = aeval x P)
    (hdy : D y = algebraMap K F l * y) :
    ∃ (n : ℕ) (r s : K[X]), 0 < n ∧ r ≠ 0 ∧ s ≠ 0 ∧
      (r.derivative*s-r*s.derivative)*P = C ((n : K)*l)*r*s*Q := by
  let A := K⟮x⟯
  have hm (p : K[X]) : aeval x p ∈ A := (mem_adjoin_simple_iff K _).mpr ⟨p,1,by simp⟩
  have hd : D x ∈ A := by
    rw [show D x = aeval x P / aeval x Q by apply (eq_div_iff hq).mpr; simpa [mul_comm] using hdx]
    exact A.div_mem (hm P) (hm Q)
  have hc (p : K[X]) : D (aeval x p) ∈ A := by
    rw [Derivation.map_aeval,smul_eq_mul]
    exact A.mul_mem (hm _) hd
  have hs (a : A) : D a ∈ A := by
    obtain ⟨r,s,he⟩ := (mem_adjoin_simple_iff K _).mp a.property
    rw [he,Derivation.leibniz_div,smul_eq_mul,smul_eq_mul,smul_eq_mul]
    exact A.mul_mem (A.toSubalgebra.pow_mem (A.inv_mem (hm s)) 2) (A.sub_mem (A.mul_mem (hm s) (hc r)) (A.mul_mem (hm r) (hc s)))
  obtain ⟨n,c,hn,hc0,H⟩ := descend_log_derivative D A hs y hy ha (algebraMap K A l) hdy
  obtain ⟨r,s,he⟩ := (mem_adjoin_simple_iff K _).mp c.property
  have hc' : (c : F) ≠ 0 := Subtype.coe_ne_coe.mpr hc0
  rw [he] at hc'
  have hr : aeval x r ≠ 0 := fun hz => hc' (by rw [hz,zero_div])
  have hs' : aeval x s ≠ 0 := fun hz => hc' (by rw [hz,div_zero])
  refine ⟨n,r,s,hn,fun h => hr (by simp [h]),fun h => hs' (by simp [h]),?_⟩
  apply (transcendental_iff_injective.mp hx)
  rw [he,Derivation.leibniz_div,Derivation.map_aeval,Derivation.map_aeval] at H
  simp only [smul_eq_mul] at H
  change _ = (n : F)*algebraMap K F l*(aeval x r / aeval x s) at H
  simp only [map_mul,map_sub,aeval_C,map_natCast]
  field_simp [hs'] at H
  linear_combination (aeval x Q)*H - (aeval x r.derivative*aeval x s-aeval x r*aeval x s.derivative)*hdx

/-- No nonzero rational function in x is an exponential in x. Multiplying
its logarithmic derivative by the denominator gives a strict degree drop. -/
theorem no_exponential_pair [CharZero K] (D : Derivation K F F) (x y : F)
    (hdx : D x = 1) (hdy : D y = y) (hy : y ≠ 0) (hx : Transcendental K x) :
    Transcendental K⟮x⟯ y := by
  intro ha
  obtain ⟨n,r,s,hn,hr,hs,h⟩ := rational_log_identity D x y 1 1 1 hx hy ha
    (by simp) (by simp [hdx]) (by simpa using hdy)
  have hn' : (n : K) ≠ 0 := Nat.cast_ne_zero.mpr hn.ne'
  simp only [mul_one] at h
  have hlt : (r.derivative*s-r*s.derivative).degree < r.degree+s.degree := by
    apply (degree_sub_le _ _).trans_lt
    apply max_lt
    · rw [degree_mul]
      exact WithBot.add_lt_add_right (degree_ne_bot.mpr hs) (degree_derivative_lt hr)
    · rw [degree_mul]
      exact WithBot.add_lt_add_left (degree_ne_bot.mpr hr) (degree_derivative_lt hs)
  rw [h,degree_mul,degree_C_mul hn'] at hlt
  exact hlt.false

private theorem parameter_times_derivative (a : K) (n : ℕ) (r : K[X]) :
    let z := X-C a
    z * derivative (z^n*r) = z^n*(C (n : K)*r + z*r.derivative) := by
  cases n with
  | zero => simp
  | succ n =>
    dsimp only
    rw [derivative_mul,derivative_pow_succ,derivative_X_sub_C,mul_one]
    simp only [Nat.cast_succ,pow_succ]
    ring

/-- At any root of P, a polynomial logarithmic derivative identity gives an
integer residue, the difference of the numerator and denominator orders. -/
theorem rational_log_residue (a l : K) {P Q r s : K[X]} (hr : r ≠ 0) (hs : s ≠ 0)
    (hP : P.IsRoot a) (h : (r.derivative*s-r*s.derivative)*P = C l*r*s*Q) :
    ∃ m : ℤ, (m : K)*P.derivative.eval a = l*Q.eval a := by
  let z := X-C a
  obtain ⟨r₀,hr₀,hur⟩ := r.exists_eq_pow_rootMultiplicity_mul_and_not_dvd hr a
  obtain ⟨s₀,hs₀,hus⟩ := s.exists_eq_pow_rootMultiplicity_mul_and_not_dvd hs a
  obtain ⟨W,hW⟩ := dvd_iff_isRoot.mpr hP
  let i := r.rootMultiplicity a
  let j := s.rootMultiplicity a
  let R := C (i : K)*r₀ + z*r₀.derivative
  let S := C (j : K)*s₀ + z*s₀.derivative
  have er : z*r.derivative = z^i*R := by
    conv_lhs => rw [hr₀]
    exact parameter_times_derivative a i r₀
  have es : z*s.derivative = z^j*S := by
    conv_lhs => rw [hs₀]
    exact parameter_times_derivative a j s₀
  have hcancel : (R*s₀-r₀*S)*W = C l*r₀*s₀*Q := by
    apply mul_left_cancel₀ (mul_ne_zero (pow_ne_zero i (X_sub_C_ne_zero a)) (pow_ne_zero j (X_sub_C_ne_zero a)))
    change z^i*z^j*_ = z^i*z^j*_
    calc _ = ((z^i*R)*(z^j*s₀) - (z^i*r₀)*(z^j*S))*W := by ring
         _ = (r.derivative*s-r*s.derivative)*P := by rw [← er,← es,← hr₀,← hs₀,hW]; ring
         _ = _ := h.trans (by rw [hr₀,hs₀]; ring)
  have hv := congrArg (eval a) hcancel
  simp [R,S,z] at hv
  have hu₁ : r₀.eval a ≠ 0 := fun H => hur (dvd_iff_isRoot.mpr H)
  have hu₂ : s₀.eval a ≠ 0 := fun H => hus (dvd_iff_isRoot.mpr H)
  refine ⟨(i : ℤ)-j,?_⟩
  rw [hW,derivative_mul,derivative_X_sub_C]
  simp only [eval_add,eval_mul,eval_one,one_mul,eval_sub,eval_X,eval_C,sub_self,zero_mul,add_zero,Int.cast_sub,Int.cast_natCast]
  apply mul_left_cancel₀ (mul_ne_zero hu₁ hu₂)
  linear_combination hv

end QS.ThreefoldFibreProof
