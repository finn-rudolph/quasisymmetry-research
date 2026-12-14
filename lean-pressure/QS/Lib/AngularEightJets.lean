module

public import QS.Lib.AngularEightPoly
public import QS.Lib.AngularEightMinors
public import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.Ring

/-!
# The row recursion of X155 (16) on truncated meridional jets (M197)

`rowRec C0 M` is the recursion `C_{i+1} = ∂_θ C_i + C_i M` of X155 (16) for rows over `R⟦θ⟧` (rows act
on the right; `M l j` is the coefficient of variable `j` in `∂_θ` of variable `l`). This is the coordinate
convention of `swarm/X155/check_det.py` (`C.dt() + C.replace(M)`); X155's `T C + C M` differs by the
scale factor `a` handled in its `a^43`.

`step_sound` is the meridional truncation, proved: the `θ`-coefficients `0..K` of `C_{i+1}` depend only
on the coefficients `0..K+1` of `C_i` and `0..K` of `M`, and a passing integer check `stepOk` of
`s δ C'_{i+1} = s' (δ ∂C_i + C_i M̃)` on these jets gives them exactly. Nothing here is specific to X155.
-/

@[expose] public section

namespace QS.AngularEight

open PowerSeries Finset

/-- The row recursion of X155 (16), in check_det's convention: `C_{i+1} = ∂_θ C_i + C_i M`. -/
noncomputable def rowRec {R : Type*} [CommRing R] {n : ℕ} (C0 : Fin n → R⟦X⟧)
    (M : Matrix (Fin n) (Fin n) R⟦X⟧) : ℕ → Fin n → R⟦X⟧
  | 0 => C0
  | i + 1 => fun j => d⁄dX (rowRec C0 M i j) + ∑ l, rowRec C0 M i l * M l j

/-- `∑_{a < n} f a`, computably. -/
def sumRange : ℕ → (ℕ → IPoly) → IPoly
  | 0, _ => []
  | n + 1, f => addI (sumRange n f) (f n)

/-- `∑_{l : Fin n} f l`, computably. -/
def sumFinI : (n : ℕ) → (Fin n → IPoly) → IPoly
  | 0, _ => []
  | n + 1, f => addI (f 0) (sumFinI n fun l => f l.succ)

/-- `p k = true` for every `k < n`, computably. -/
def allRange : ℕ → (ℕ → Bool) → Bool
  | 0, _ => true
  | n + 1, p => allRange n p && p n

/-- The Cauchy coefficient `∑_{a + b = k} f a · g b`. -/
def cauchyI (f g : ℕ → IPoly) (k : ℕ) : IPoly := sumRange (k + 1) fun a => mulI (f a) (g (k - a))

/-- `θ`-coefficient `k` of `δ ∂_θ C + C (δ M)`, entry `j`, from integer jets `f` (of `C`) and `m` (of `δ M`). -/
def stepVal (δ : ℤ) (n : ℕ) (m : ℕ → ℕ → ℕ → IPoly) (f : ℕ → ℕ → IPoly) (j k : ℕ) : IPoly :=
  addI (smulI (δ * (k + 1)) (f j (k + 1))) (sumFinI n fun l => cauchyI (f l) (m l j) k)

/-- One step checked on jets of order `K`: `s δ f' = s' (δ ∂f + f m)` for all entries and orders `≤ K`. -/
def stepOk (δ : ℤ) (n : ℕ) (m : ℕ → ℕ → ℕ → IPoly) (f : ℕ → ℕ → IPoly) (s : ℤ) (f' : ℕ → ℕ → IPoly)
    (s' : ℤ) (K : ℕ) : Bool :=
  (δ != 0) && (s != 0) &&
    allFin n fun j => allRange (K + 1) fun k => eqI (smulI (s * δ) (f' j k)) (smulI s' (stepVal δ n m f j k))

section Sound

variable {R : Type*} [CommRing R] (x : R)

theorem evalI_sumRange : ∀ (n : ℕ) (f : ℕ → IPoly),
    evalI x (sumRange n f) = ∑ a ∈ range n, evalI x (f a)
  | 0, f => by simp [sumRange]
  | n + 1, f => by rw [sumRange, evalI_addI, evalI_sumRange n, sum_range_succ]

theorem evalI_sumFinI : ∀ (n : ℕ) (f : Fin n → IPoly), evalI x (sumFinI n f) = ∑ l, evalI x (f l)
  | 0, f => by simp [sumFinI]
  | n + 1, f => by rw [sumFinI, evalI_addI, evalI_sumFinI n, Fin.sum_univ_succ]

theorem allRange_spec : ∀ (n : ℕ) (p : ℕ → Bool), allRange n p = true → ∀ k < n, p k = true
  | 0, _, _, k, hk => absurd hk (Nat.not_lt_zero k)
  | n + 1, p, h, k, hk => by
    simp only [allRange, Bool.and_eq_true] at h
    rcases Nat.lt_succ_iff_lt_or_eq.mp hk with hk | rfl
    · exact allRange_spec n p h.1 k hk
    · exact h.2

theorem evalI_cauchyI (f g : ℕ → IPoly) (k : ℕ) :
    evalI x (cauchyI f g k) = ∑ p ∈ antidiagonal k, evalI x (f p.1) * evalI x (g p.2) := by
  rw [cauchyI, evalI_sumRange, Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => evalI x (f a) * evalI x (g b))]
  simp only [evalI_mulI]

/-- `θ`-coefficient `k` of one step of the recursion. -/
theorem coeff_rowRec_succ {n : ℕ} (C0 : Fin n → R⟦X⟧) (M : Matrix (Fin n) (Fin n) R⟦X⟧) (i : ℕ)
    (j : Fin n) (k : ℕ) :
    coeff k (rowRec C0 M (i + 1) j) = coeff (k + 1) (rowRec C0 M i j) * (k + 1) +
      ∑ l, ∑ p ∈ antidiagonal k, coeff p.1 (rowRec C0 M i l) * coeff p.2 (M l j) := by
  simp only [rowRec, map_add, coeff_derivative, map_sum, coeff_mul]

variable [IsDomain R] [CharZero R]

/-- **One step of the meridional truncation, sound.** If `s · C_i` and `δ · M` have the integer jets `f`
and `m` through orders `K + 1` and `K`, and `stepOk` passes, then `s' · C_{i+1}` has the jets `f'` through
order `K`. -/
theorem step_sound {n K : ℕ} (C0 : Fin n → R⟦X⟧) (M : Matrix (Fin n) (Fin n) R⟦X⟧) (i : ℕ)
    (δ s s' : ℤ) (m : ℕ → ℕ → ℕ → IPoly) (f f' : ℕ → ℕ → IPoly)
    (hM : ∀ (l j : Fin n) (k : ℕ), k ≤ K → (δ : R) * coeff k (M l j) = evalI x (m l j k))
    (hf : ∀ (j : Fin n) (k : ℕ), k ≤ K + 1 → (s : R) * coeff k (rowRec C0 M i j) = evalI x (f j k))
    (hok : stepOk δ n m f s f' s' K = true) :
    ∀ (j : Fin n) (k : ℕ), k ≤ K → (s' : R) * coeff k (rowRec C0 M (i + 1) j) = evalI x (f' j k) := by
  intro j k hk
  simp only [stepOk, Bool.and_eq_true, bne_iff_ne, ne_eq] at hok
  obtain ⟨⟨hδ, hs⟩, hall⟩ := hok
  have hchk := allRange_spec _ _ (allFin_spec _ _ hall j) k (Nat.lt_succ_of_le hk)
  have heq := evalI_eq_of_eqI x _ _ hchk
  rw [evalI_smulI, evalI_smulI] at heq
  -- `(s δ) · coeff k C_{i+1} = evalI (stepVal …)`
  have hstep : ((s * δ : ℤ) : R) * coeff k (rowRec C0 M (i + 1) j) = evalI x (stepVal δ n m f j k) := by
    rw [coeff_rowRec_succ, stepVal, evalI_addI, evalI_smulI, evalI_sumFinI, mul_add, Finset.mul_sum]
    congr 1
    · rw [← hf j (k + 1) (by omega)]
      push_cast
      ring
    · refine Finset.sum_congr rfl fun l _ => ?_
      rw [evalI_cauchyI, Finset.mul_sum]
      refine Finset.sum_congr rfl fun p hp => ?_
      have hpk := Finset.mem_antidiagonal.mp hp
      have h1 : p.1 ≤ k := by omega
      have h2 : p.2 ≤ k := by omega
      rw [← hf l p.1 (by omega), ← hM l j p.2 (by omega)]
      push_cast
      ring
  have hne : ((s * δ : ℤ) : R) ≠ 0 := by
    exact_mod_cast mul_ne_zero hs hδ
  apply mul_left_cancel₀ hne
  rw [heq, ← hstep]
  ring

end Sound

end QS.AngularEight
