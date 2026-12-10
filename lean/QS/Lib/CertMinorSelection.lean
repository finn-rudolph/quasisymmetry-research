module

public import QS.Defs.CertMinor
public import QS.Lib.CertModTools
import Mathlib.Data.List.Basic
import Mathlib.Data.List.Nodup

public section
namespace QS.Cert
open ModArith

private def ascending (xs : List ℕ) (b : ℕ) : ℕ → Bool :=
  List.rec (fun _ => true) (fun x _ r lo => Nat.ble lo x && Nat.blt x b && r (x+1)) xs

private theorem ascending_spec (b lo : ℕ) (xs : List ℕ) (h : ascending xs b lo = true) :
    xs.Pairwise (· < ·) ∧ ∀ x ∈ xs, lo ≤ x ∧ x < b := by
  induction xs generalizing lo with
  | nil => simp
  | cons x xs ih =>
    change (Nat.ble lo x && Nat.blt x b && ascending xs b (x+1)) = true at h
    simp only [Bool.and_eq_true, Nat.ble_eq, Nat.blt_eq] at h
    have ⟨hp,hb⟩ := ih _ h.2
    refine ⟨List.pairwise_cons.mpr ⟨fun a ha => (hb a ha).1,hp⟩, fun a ha => ?_⟩
    rcases List.mem_cons.mp ha with rfl | ha
    · exact h.1
    · exact ⟨by have := (hb a ha).1; omega, (hb a ha).2⟩

structure MinorInfo (c : MinorCert) : Prop where
  lo : 32768 < c.p
  hi : c.p < 65536
  prime : c.p.Prime
  rows_lt : c.rowSel.Pairwise (· < ·)
  rows_bound : ∀ j ∈ c.rowSel, j < c.rows.length
  omit_lt : c.omitCols.Pairwise (· < ·)
  omit_bound : ∀ j ∈ c.omitCols, j < c.ncols
  square : c.rowSel.length = c.ncols - c.omitCols.length
  steps : (c.cps.map Prod.fst).sum ≤ c.rowSel.length

theorem minorHead_info {c : MinorCert} (h : minorHead c = true) : MinorInfo c := by
  simp only [minorHead, Bool.and_eq_true, lenL_eq, Nat.beq_eq, Nat.blt_eq, Nat.ble_eq, raw_sub] at h
  obtain ⟨⟨⟨⟨⟨⟨hlo,hhi⟩,hp⟩,hr⟩,ho⟩,hs⟩,ht⟩ := h
  have h₁ := ascending_spec _ 0 _ hr
  have h₂ := ascending_spec _ 0 _ ho
  refine ⟨hlo,hhi,prime_of_isPrimeTD hp,h₁.1,fun j hj => (h₁.2 j hj).2,h₂.1,fun j hj => (h₂.2 j hj).2,hs,?_⟩
  convert ht using 1
  generalize c.cps = l
  induction l with
  | nil => rfl
  | cons cp l ih => exact congrArg (cp.1 + ·) ih

@[expose] def before (xs : List ℕ) (b : ℕ) := (xs.filter (· < b)).length

theorem before_get (xs : List ℕ) (hs : xs.Pairwise (· < ·)) (i : ℕ) (hi : i < xs.length) :
    before xs xs[i] = i := by
  induction xs generalizing i with
  | nil => simp at hi
  | cons a xs ih =>
    obtain ⟨ha,ht⟩ := List.pairwise_cons.mp hs
    cases i with
    | zero =>
      simp only [List.getElem_cons_zero, before, List.filter_cons, lt_self_iff_false, decide_false, Bool.false_eq_true, ↓reduceIte]
      simp only [List.length_eq_zero_iff, List.filter_eq_nil_iff, decide_eq_true_eq, not_lt]; exact fun b hb => (ha b hb).le
    | succ i =>
      have h' : i < xs.length := by simpa using hi
      have hab := ha _ (List.getElem_mem h')
      simpa [before,hab] using congrArg Nat.succ (ih ht i h')

theorem kept_mem {c : MinorCert} {j : ℕ} : j ∈ keptCols c ↔ j < c.ncols ∧ j ∉ c.omitCols := by
  simp [keptCols]

theorem kept_sorted (c : MinorCert) : (keptCols c).Pairwise (· < ·) :=
  List.pairwise_lt_range.filter _

theorem kept_before (c : MinorCert) (ho : c.omitCols.Nodup) (b : ℕ) (hb : b ≤ c.ncols) :
    before (keptCols c) b = b - before c.omitCols b := by
  have perm₁ : ((List.range b).filter c.omitCols.contains).Perm (c.omitCols.filter (· < b)) := by
    apply (List.perm_ext_iff_of_nodup (List.nodup_range.filter _) (ho.filter _)).mpr
    intro j; simp [and_comm]
  have perm₂ : ((List.range b).filter (fun i => !c.omitCols.contains i)).Perm ((keptCols c).filter (· < b)) := by
    apply (List.perm_ext_iff_of_nodup (List.nodup_range.filter _) ((kept_sorted c).imp Nat.ne_of_lt |>.filter _)).mpr
    intro j; simp [kept_mem]; grind
  have h := List.length_eq_length_filter_add (l := List.range b) c.omitCols.contains
  rw [List.length_range,perm₁.length_eq,perm₂.length_eq] at h
  unfold before; omega

theorem kept_length (c : MinorCert) (hc : MinorInfo c) : (keptCols c).length = c.rowSel.length := by
  have h := kept_before c (hc.omit_lt.imp Nat.ne_of_lt) c.ncols le_rfl
  simp only [before] at h
  rw [List.filter_eq_self.mpr (fun j hj => by simpa using (kept_mem.mp hj).1),
      List.filter_eq_self.mpr (fun j hj => by simpa using hc.omit_bound j hj)] at h
  exact h.trans hc.square.symm

end QS.Cert
