module

public import QS.Defs.CertMacaulay
public import QS.Lib.CertSum
import QS.Lib.CertModTools
import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Data.List.Basic
import Mathlib.Tactic.Ring

/-! Semantics of the C3 Macaulay rows. Below degree 256 and for positive
weights, adding a legal shift to a generator term is carry-free and produces
a column of the prescribed degree. A sparse row, evaluated against the
monomials in column order, is exactly that shift times its generator. -/

public section
namespace QS.NineRowsGenericFibreProof

open Cert Cert.Macaulay

private theorem columns_cons {w n m : ℕ} {ws : List ℕ} (hw : 0 < w) :
    m ∈ columns (w::ws) n ↔
      ∃ j, j*w ≤ n ∧ ∃ a ∈ columns ws (n-j*w), j+256*a = m := by
  simp only [columns, List.mem_flatMap, List.mem_range, Nat.lt_succ_iff, Nat.le_div_iff_mul_le hw,
    List.mem_map]

/-- Codes of products have the right degree and add without carrying in
every digit. All three C3 degrees (10 and 11, including the full matrix)
are below the packing radix. -/
theorem columns_add {ws : List ℕ} (hp : ∀ w ∈ ws, 0 < w) {r d a b : ℕ}
    (hn : r+d < 256) (ha : a ∈ columns ws r) (hb : b ∈ columns ws d) :
    a+b ∈ columns ws (r+d) ∧ ∀ l, digit a l + digit b l < 256 := by
  induction ws generalizing r d a b with
  | nil =>
    simp only [columns] at ha hb
    split at ha <;> simp_all [columns, digit_zero_left]
  | cons w ws ih =>
    have hw := hp w List.mem_cons_self
    obtain ⟨i, hi, a', ha', rfl⟩ := (columns_cons hw).mp ha
    obtain ⟨j, hj, b', hb', rfl⟩ := (columns_cons hw).mp hb
    have hir : i ≤ r := (Nat.le_mul_of_pos_right _ hw).trans hi
    have hjd : j ≤ d := (Nat.le_mul_of_pos_right _ hw).trans hj
    have hij : i+j < 256 := by omega
    have hd := ih (fun v hv => hp v (.tail _ hv)) (r := r-i*w) (d := d-j*w) (by omega) ha' hb'
    refine ⟨(columns_cons hw).mpr ⟨i+j, by rw [Nat.add_mul]; omega, a'+b', ?_, by ring⟩, ?_⟩
    · rw [Nat.add_mul, show r+d - (i*w+j*w) = r-i*w+(d-j*w) by omega]; exact hd.1
    · intro l
      cases l with
      | zero =>
        simp only [digit_zero, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (show i<256 by omega),
          Nat.mod_eq_of_lt (show j<256 by omega)]
        exact hij
      | succ l =>
        simpa only [digit_succ, Nat.add_mul_div_left _ _ (by decide : 0<256),
          Nat.div_eq_of_lt (show i<256 by omega), Nat.div_eq_of_lt (show j<256 by omega), zero_add]
          using hd.2 l

/-- Unpack the row order and the coefficient attached to each shifted term. -/
theorem mem_rows_iff {ws : List ℕ} {n : ℕ} {fs : List (ℕ × CPoly)} {r : List (ℕ × ℤ)} :
    r ∈ rows ws n fs ↔ ∃ dp ∈ fs, dp.1 ≤ n ∧ ∃ s ∈ columns ws (n-dp.1),
      r = dp.2.map (fun t => (columnIndex (columns ws n) (s+t.2), t.1)) := by
  have hz (p : CPoly) (s : ℕ) :
      (p.map (fun t => ModArith.forceN (Nat.add s t.2) (columnIndex (columns ws n)))).zip
        (p.map Prod.fst) = p.map (fun t => (columnIndex (columns ws n) (s+t.2), t.1)) := by
    induction p with
    | nil => rfl
    | cons t p ih => simp only [List.map_cons, List.zip_cons_cons]
                     rw [ModArith.forceN_eq, ih]; rfl
  simp only [rows, List.mem_flatMap]
  apply exists_congr
  intro dp
  apply and_congr_right
  intro _
  unfold withCoefficients indices
  split_ifs with h
  · simp [Nat.not_le_of_lt h]
  · simp only [List.mem_map, not_lt.mp h, true_and]
    constructor
    · rintro ⟨_, ⟨s, hs, rfl⟩, he⟩
      exact ⟨s, hs, he.symm.trans (hz dp.2 s)⟩
    · rintro ⟨s, hs, rfl⟩
      exact ⟨_, ⟨s, hs, rfl⟩, hz dp.2 s⟩

private def sparseValue {A : Type*} [CommRing A] (v : ℕ → A) (r : List (ℕ × ℤ)) : A :=
  (r.map fun t => (t.2 : A) * v t.1).sum

private theorem sparseValue_entry {A : Type*} [CommRing A] (v : ℕ → A) (r : List (ℕ × ℤ))
    (N : ℕ) (hr : ∀ t ∈ r, t.1 < N) :
    (∑ j : Fin N, (entryOf r j : A) * v j) = sparseValue v r := by
  classical
  induction r with
  | nil => simp [entryOf, sparseValue]
  | cons t r ih =>
    have ht := hr t List.mem_cons_self
    have he (j : Fin N) : entryOf (t::r) j = (if (⟨t.1, ht⟩ : Fin N) = j then t.2 else 0) + entryOf r j := by
      by_cases h : t.1 = j.val <;> simp [entryOf, h, Fin.ext_iff]
    simp only [he, Int.cast_add, add_mul, Finset.sum_add_distrib, ih (fun u hu => hr u (.tail _ hu))]
    simp [sparseValue, apply_ite, ite_mul]

/-- Pair a matrix row (as in fullMat) with the monomials in column order.
It agrees over any commutative ring with a legal monomial multiple of one
of the stored generators, even when entries coincide or cancel. -/
theorem macaulay_row_value {A : Type*} [CommRing A] (x : ℕ → A) {ws : List ℕ}
    (hp : ∀ w ∈ ws, 0 < w) {n : ℕ} (hn : n < 256) {fs : List (ℕ × CPoly)}
    (hhom : homogeneous ws fs = true) {r : List (ℕ × ℤ)} (hr : r ∈ rows ws n fs) :
    ∃ dp ∈ fs, dp.1 ≤ n ∧ ∃ s ∈ columns ws (n-dp.1),
      (∑ j : Fin (columns ws n).length, (entryOf r j : A) * mono x ((columns ws n)[j])) =
        mono x s * eval x dp.2 := by
  classical
  obtain ⟨dp, hd, hdn, s, hs, rfl⟩ := mem_rows_iff.mp hr
  refine ⟨dp, hd, hdn, s, hs, ?_⟩
  let cols := columns ws n
  let v (j : ℕ) := mono x (cols.getD j 0)
  have hl (t : ℤ × ℕ) (ht : t ∈ dp.2) : s+t.2 ∈ cols ∧ ∀ l, digit s l + digit t.2 l < 256 := by
    have h := List.all_eq_true.mp (List.all_eq_true.mp hhom dp hd) t ht
    have := columns_add hp (r := n-dp.1) (d := dp.1) (by omega) hs (List.contains_iff_mem.mp h)
    simpa only [Nat.sub_add_cancel hdn] using this
  let F (t : ℤ × ℕ) := (columnIndex cols (s+t.2), t.1)
  have hbounds : ∀ t ∈ dp.2.map F, t.1 < cols.length := by
    rintro _ ht
    obtain ⟨t, ht', rfl⟩ := List.mem_map.mp ht
    exact List.idxOf_lt_length_of_mem (hl t ht').1
  have hv (j : Fin cols.length) : v j = mono x (cols[j]) := by simp [v, List.getD, j.isLt]
  have step (t : ℤ × ℕ) (ht : t ∈ dp.2) :
      v (columnIndex cols (s+t.2)) = mono x s * mono x t.2 := by
    rw [← mono_add _ _ _ (hl t ht).2]
    simp [v, columnIndex, List.getD, List.getElem?_idxOf (hl t ht).1]
  have hsum := sparseValue_entry v (dp.2.map F) cols.length hbounds
  simp only [hv] at hsum
  refine hsum.trans ?_
  unfold sparseValue eval
  rw [List.map_map, ← List.sum_map_mul_left]
  apply congrArg List.sum
  apply List.map_congr_left
  intro t ht
  change (t.1 : A) * v (columnIndex cols (s+t.2)) = mono x s * ((t.1 : A) * mono x t.2)
  rw [step t ht]
  ring

end QS.NineRowsGenericFibreProof
