module

public import QS.Defs.CertMinor
public import QS.Lib.CertModTools
import Mathlib.Tactic.Ring

public section
namespace QS.Cert
open ModArith

private noncomputable def seek (M : ℕ) (rows : List (List ℕ)) : ℕ → Option (ℕ × ℕ × List ℕ) :=
  List.rec (fun _ => none) (fun row _ r i => List.rec (r (i+1))
    (fun h t _ => bif Nat.beq (Nat.gcd h M) 1 then some (i,h,t) else r (i+1)) row) rows

private theorem seek_spec {M : ℕ} (rs : List (List ℕ)) (start k a : ℕ) (t : List ℕ)
    (h : seek M rs start = some (k,a,t)) :
    ∃ j, k = start+j ∧ rs[j]? = some (a::t) := by
  induction rs generalizing start with
  | nil => contradiction
  | cons row rs ih =>
    have next (hh : seek M rs (start+1) = some (k,a,t)) : ∃ j, k = start+j ∧ (row::rs)[j]? = some (a::t) := by
      obtain ⟨j,hk,hj⟩ := ih _ hh
      exact ⟨j+1, by omega, hj⟩
    cases row with
    | nil => exact next h
    | cons b bs =>
      change (bif Nat.beq (b.gcd M) 1 then some (start,b,bs) else seek M rs (start+1)) = _ at h
      cases he : Nat.beq (b.gcd M) 1 with
      | false => exact next (by simpa [he] using h)
      | true =>
        simp only [he, Bool.cond_true, Option.some.injEq, Prod.mk.injEq] at h
        obtain ⟨rfl,rfl,rfl⟩ := h
        exact ⟨0,rfl,rfl⟩

theorem findPiv_spec {M k a : ℕ} {t : List ℕ} {rs : List (List ℕ)} (h : findPiv M rs = some (k,a,t)) :
    rs[k]? = some (a::t) := by
  obtain ⟨j,hk,hj⟩ := seek_spec rs 0 k a t h
  simpa [hk] using hj

@[expose] noncomputable def reduceRow (M a : ℕ) (pt : List ℕ) : List ℕ → List ℕ
  | [] => []
  | h :: t => combP M a (M-h) t pt

private noncomputable def skipping {α β : Type} (f : α → β) (k : ℕ) (rs : List α) : ℕ → List β :=
  List.rec (fun _ => []) (fun row _ r i => bif Nat.beq i k then r (i+1) else f row :: r (i+1)) rs

private theorem skipping_past {α β : Type} (f : α → β) (k i : ℕ) (rs : List α) (h : k < i) :
    skipping f k rs i = rs.map f := by
  induction rs generalizing i with
  | nil => rfl
  | cons r rs ih =>
    change (bif Nat.beq i k then skipping f k rs (i+1) else f r :: skipping f k rs (i+1)) = _
    simp [raw_beq_false (by omega : i ≠ k), ih (i+1) (by omega)]

private theorem skipping_eq {α β : Type} (f : α → β) (j i : ℕ) (rs : List α) :
    skipping f (i+j) rs i = (rs.eraseIdx j).map f := by
  induction rs generalizing j i with
  | nil => simp [skipping]
  | cons row rs ih =>
    change (bif Nat.beq i (i+j) then skipping f (i+j) rs (i+1) else f row :: skipping f (i+j) rs (i+1)) = _
    cases j with
    | zero => simp [skipping_past]
    | succ j =>
      simp only [raw_beq_false (by omega : i ≠ i+(j+1)), Bool.cond_false, List.eraseIdx_cons_succ, List.map_cons]
      rw [show i+(j+1) = i+1+j by omega, ih]

theorem reduceRows_eq (M a k : ℕ) (pt : List ℕ) (rows : List (List ℕ)) :
    reduceRows M a k pt rows = (rows.eraseIdx k).map (reduceRow M a pt) := by
  change skipping (fun (row : List ℕ) => List.rec (motive := fun _ => List ℕ) [] (fun h t _ => combP M a (M-h) t pt) row) k rows 0 = _
  have he : (fun (row : List ℕ) => List.rec (motive := fun _ => List ℕ) [] (fun h t _ => combP M a (M-h) t pt) row) = reduceRow M a pt := by
    funext row; cases row <;> rfl
  rw [he]
  simpa using skipping_eq (reduceRow M a pt) k 0 rows

theorem combP_eq (M a b : ℕ) (x y : List ℕ) : combP M a b x y =
    List.zipWith (fun v w => (a*v+b*w)%M) x y := by
  induction x generalizing y with
  | nil => rfl
  | cons v x ih =>
    cases y with
    | nil => rfl
    | cons w y =>
      change forceN _ (fun z => z :: combP M a b x y) = _
      rw [forceN_eq, ih]; rfl

theorem reduceRow_spec (M a : ℕ) (hm : 0 < M) (pt row : List ℕ) {n : ℕ}
    (hp : pt.length = n) (hr : row.length = n+1) (hb : ∀ v ∈ row, v < M) :
    (reduceRow M a pt row).length = n ∧ (∀ v ∈ reduceRow M a pt row, v < M) ∧
    ∀ j < n, ((reduceRow M a pt row).getD j 0 : ZMod M) =
      a * (row.getD (j+1) 0 : ZMod M) - (row.getD 0 0 : ZMod M) * (pt.getD j 0 : ZMod M) := by
  cases row with
  | nil => simp at hr
  | cons h t =>
    simp only [List.length_cons, Nat.add_right_cancel_iff] at hr
    rw [reduceRow, combP_eq]
    refine ⟨by simp [hr,hp], ?_, ?_⟩
    · intro v hv; obtain ⟨i,hi,rfl⟩ := List.getElem_of_mem hv
      rw [List.getElem_zipWith]; exact Nat.mod_lt _ hm
    · intro j hj
      have ht : j < t.length := by omega
      have hp' : j < pt.length := by omega
      have hh := (hb h (by simp)).le
      simp [List.getD, List.getElem_zipWith, ht, hp', Nat.cast_sub hh, sub_eq_add_neg]

end QS.Cert
