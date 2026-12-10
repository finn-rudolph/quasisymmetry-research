module

public import QS.Lib.CertMinorSparse
import Mathlib.Tactic.Ring

public section
namespace QS.Cert.Packed
open ModArith

private theorem modZ_zero (p : ℕ) : modZ p 0 = 0 := by change 0 % p = 0; simp

private theorem entry_missing (row : List (ℕ × ℤ)) (j : ℕ) (h : ∀ e ∈ row, e.1 ≠ j) :
    entryOf row j = 0 := by
  simp [entryOf, List.filter_eq_nil_iff.mpr (show ∀ e ∈ row, ¬ (e.1 == j) = true by simpa using h)]

private theorem dense_cons (p : ℕ) (weight : ℕ → ℕ) (cols : List ℕ) (hc : cols.Nodup)
    (e : ℕ × ℤ) (row : List (ℕ × ℤ)) (hr : ∀ t ∈ row, t.1 ≠ e.1) :
    (cols.map (fun j => modZ p (entryOf (e::row) j) * weight j)).sum =
    (if e.1 ∈ cols then modZ p e.2 * weight e.1 else 0) +
      (cols.map (fun j => modZ p (entryOf row j) * weight j)).sum := by
  induction cols with
  | nil => simp
  | cons a cs ih =>
    obtain ⟨ha,ht⟩ := List.nodup_cons.mp hc
    rw [List.map_cons, List.sum_cons, ih ht, List.map_cons, List.sum_cons]
    by_cases he : e.1 = a
    · subst a
      have h0 := entry_missing row e.1 hr
      have he' : entryOf (e::row) e.1 = e.2 := by simpa [entryOf] using h0
      simp [he',h0,ha,modZ_zero]
    · have he' : entryOf (e::row) a = entryOf row a := by simp [entryOf,he]
      simp [he',he, Nat.add_left_comm]

private theorem sparse_dense (c : MinorCert) (N : ℕ) (row : List (ℕ × ℤ))
    (hs : row.Pairwise (fun e f => e.1 < f.1)) (hr : ∀ e ∈ row, e.1 < c.ncols) :
    (row.map (contribution c.p N c.omitCols)).sum =
      ((keptCols c).map fun j => modZ c.p (entryOf row j) * radix^(N-(j-before c.omitCols j))).sum := by
  induction row with
  | nil => simp [entryOf,modZ_zero]
  | cons e row ih =>
    have ⟨he,hs'⟩ := List.pairwise_cons.mp hs
    have hd := dense_cons c.p (fun j => radix^(N-(j-before c.omitCols j))) (keptCols c)
      ((kept_sorted c).imp Nat.ne_of_lt) e row (fun t ht => (he t ht).ne')
    rw [hd, ← ih hs' (fun t ht => hr t (by simp [ht]))]
    by_cases ho : e.1 ∈ c.omitCols <;> simp [contribution, kept_mem, ho, hr _ (by simp : e ∈ e :: row)]

private theorem word_weighted (cols : List ℕ) (v w : ℕ → ℕ) (salt : ℕ)
    (hw : ∀ (i : ℕ) (hi : i < cols.length), w cols[i] = radix^(cols.length-i)) :
    word ((cols.map v) ++ [salt]) = (cols.map fun j => v j * w j).sum + salt := by
  induction cols with
  | nil => simp [word_cons]
  | cons a cs ih =>
    have ht : ∀ (i : ℕ) (hi : i < cs.length), w cs[i] = radix^(cs.length-i) := by
      intro i hi; exact (hw (i+1) (by simpa using hi)).trans (by simp)
    have ha := hw 0 (by simp)
    simp only [List.map_cons, List.cons_append, word_cons, List.length_append, List.length_map,
      List.length_cons, List.length_nil, List.sum_cons, ih ht, Nat.zero_add, Nat.add_assoc]
    simp only [List.getElem_cons_zero, Nat.sub_zero, List.length_cons] at ha
    rw [ha]

@[expose] noncomputable def rowDigits (c : MinorCert) (row : List (ℕ × ℤ)) (salt : ℕ) : List ℕ :=
  (keptCols c).map (fun j => modZ c.p (entryOf row j)) ++ [salt]

theorem packOmit_row {c : MinorCert} (hc : MinorInfo c) (row : List (ℕ × ℤ)) (salt fuel z : ℕ)
    (h : packOmit c.p slotW (c.ncols-c.omitCols.length) c.ncols salt fuel row c.omitCols 0 0 = some z) :
    z = word (rowDigits c row salt) := by
  let N := c.ncols-c.omitCols.length
  have ⟨hs,hb,he⟩ := packOmit_spec c.p N c.ncols salt fuel row _ _ _ z h
  have hz := he [] rfl hc.omit_lt (by simp)
  simp only [List.nil_append] at hz
  rw [hz, sparse_dense c N row hs (fun e he => (hb e he).2)]
  symm; apply word_weighted
  intro i hi
  have hj := List.getElem_mem (l := keptCols c) hi
  have hcol := kept_before c (hc.omit_lt.imp Nat.ne_of_lt) _ (kept_mem.mp hj).1.le
  rw [before_get _ (kept_sorted c) i hi] at hcol
  rw [← hcol, kept_length c hc, hc.square]

end QS.Cert.Packed
