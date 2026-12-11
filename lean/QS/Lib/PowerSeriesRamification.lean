module

public import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.Tactic

/-! Coefficient calculus at the first exponent outside the multiples of n. -/

public section
namespace PowerSeries

variable {K : Type*} [Field K] {n d : ℕ}

/-- Every exponent strictly below d in the support is divisible by n. -/
@[expose] def SparseBelow (n d : ℕ) (P : PowerSeries K) : Prop :=
  ∀ j < d, ¬n ∣ j → coeff j P = 0

theorem SparseBelow.add {P Q : PowerSeries K} (hP : SparseBelow n d P) (hQ : SparseBelow n d Q) :
    SparseBelow n d (P+Q) := by intro j hj hn; simp [hP j hj hn,hQ j hj hn]

theorem SparseBelow.mul {P Q : PowerSeries K} (hP : SparseBelow n d P) (hQ : SparseBelow n d Q) :
    SparseBelow n d (P*Q) := by
  intro j hj hn
  rw [coeff_mul]
  apply Finset.sum_eq_zero
  rintro ⟨a,b⟩ hab
  obtain rfl := Finset.mem_antidiagonal.mp hab
  by_cases ha : n ∣ a
  · exact mul_eq_zero_of_right _ (hQ b (by omega) (fun hb => hn (dvd_add ha hb)))
  · exact mul_eq_zero_of_left (hP a (by omega) ha) _

theorem SparseBelow.C (a : K) : SparseBelow n d (PowerSeries.C a) := by
  intro j hj hn
  simp [coeff_C,show j ≠ 0 from fun h => hn (h ▸ dvd_zero n)]

theorem SparseBelow.X_pow : SparseBelow n d ((X : PowerSeries K)^n) := by
  intro j hj hn
  simp [coeff_X_pow,show j ≠ n from fun h => hn (h ▸ dvd_refl _)]

theorem SparseBelow.pow {P : PowerSeries K} (hP : SparseBelow n d P) (j : ℕ) :
    SparseBelow n d (P^j) := by
  induction j with
  | zero => simpa using (SparseBelow.C (n := n) (d := d) (1 : K))
  | succ j ih => rw [pow_succ]; exact ih.mul hP

/-- At the first possible fractional exponent the product rule is linear. -/
theorem SparseBelow.coeff_mul {P Q : PowerSeries K} (hP : SparseBelow n d P) (hQ : SparseBelow n d Q)
    (hd : ¬n ∣ d) :
    coeff d (P*Q) = coeff 0 P * coeff d Q + coeff d P * coeff 0 Q := by
  have hd0 : d ≠ 0 := fun h => hd (h ▸ dvd_zero n)
  rw [PowerSeries.coeff_mul,Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,Finset.sum_range_succ,
    Nat.sub_self]
  congr 1
  rw [Finset.sum_eq_single 0]
  · simp
  · intro j hj hj0
    have hjd := Finset.mem_range.mp hj
    by_cases hnj : n ∣ j
    · apply mul_eq_zero_of_right
      apply hQ _ (by omega)
      intro hh
      exact hd (by simpa [Nat.add_sub_of_le hjd.le] using dvd_add hnj hh)
    · exact mul_eq_zero_of_left (hP j hjd hnj) _
  · simp [Nat.pos_of_ne_zero hd0]

theorem coeff_euler (P : PowerSeries K) (j : ℕ) :
    coeff j (X*derivative P) = (j : K)*coeff j P := by
  cases j with
  | zero => simp
  | succ i =>
    rw [← pow_one (X : PowerSeries K),coeff_X_pow_mul',if_pos (by omega),Nat.add_one_sub_one,coeff_derivative]
    push_cast
    ring

theorem SparseBelow.euler {P : PowerSeries K} (hP : SparseBelow n d P) : SparseBelow n d (X*derivative P) := by
  intro j hj hn; rw [coeff_euler,hP j hj hn,mul_zero]

theorem SparseBelow.neg {P : PowerSeries K} (hP : SparseBelow n d P) : SparseBelow n d (-P) := by
  intro j hj hn; simp [hP j hj hn]

theorem SparseBelow.sub {P Q : PowerSeries K} (hP : SparseBelow n d P) (hQ : SparseBelow n d Q) :
    SparseBelow n d (P-Q) := by simpa only [sub_eq_add_neg] using hP.add hQ.neg

/-- Vanishing of all fractional coefficients characterizes descent to X^n. -/
theorem exists_subst_X_pow {n : ℕ} (hn : n ≠ 0) (P : PowerSeries K)
    (h : ∀ j, ¬n ∣ j → coeff j P = 0) :
    ∃ Q : PowerSeries K, subst (X^n) Q = P := by
  refine ⟨PowerSeries.mk fun i => coeff (i*n) P,?_⟩
  ext j
  rw [coeff_subst_X_pow hn]
  split_ifs with hj
  · simp [coeff_mk,Nat.div_mul_cancel hj]
  · exact (h j hj).symm

end PowerSeries
