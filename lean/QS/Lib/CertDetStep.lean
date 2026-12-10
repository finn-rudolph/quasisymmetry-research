module

public import QS.Lib.CertDetRows
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.Ring

public section
namespace QS.Cert

/-- Move the pivot conceptually by expanding in its column. Rows on either side keep their order. -/
theorem fractionFree_step {R : Type*} [CommRing R] {n : ℕ}
    (A : Matrix (Fin (n+1)) (Fin (n+1)) R) (k : Fin (n+1)) (B : Matrix (Fin n) (Fin n) R)
    (hB : ∀ i j, B i j = A k 0 * A (k.succAbove i) j.succ - A (k.succAbove i) 0 * A k j.succ) :
    (A k 0)^n * (-1)^k.val * A.det = A k 0 * B.det := by
  let scale (i : Fin (n+1)) : R := if i = k then 1 else A k 0
  let coeff (i : Fin (n+1)) : R := if i = k then 0 else -A i 0
  let D : Matrix (Fin (n+1)) (Fin (n+1)) R := Matrix.of fun i j => scale i * A i j
  let T : Matrix (Fin (n+1)) (Fin (n+1)) R := Matrix.of fun i j => D i j + coeff i * D k j
  have hd : T.det = D.det := Matrix.det_eq_of_forall_row_eq_smul_add_const coeff k (by simp [coeff]) (by intros; rfl)
  have hp : ∏ i, scale i = A k 0 ^ n := by
    rw [Fin.prod_univ_succAbove scale k]; simp [scale, Fin.succAbove_ne]
  have hd' : D.det = A k 0 ^ n * A.det := by
    rw [← hp]; exact Matrix.det_mul_column scale A
  have hb : T.submatrix k.succAbove Fin.succ = B := by
    ext i j; simp [T, D, scale, coeff, Fin.succAbove_ne, hB, sub_eq_add_neg]
  have ht : T.det = (-1)^k.val * A k 0 * B.det := by
    rw [Matrix.det_succ_column_zero, Finset.sum_eq_single k, hb]
    · simp [T,D,scale,coeff]
    · intro i _ hi
      have hz : T i 0 = 0 := by simp [T,D,scale,coeff,hi]; ring
      rw [hz, mul_zero, zero_mul]
    · simp
  have he := hd'.symm.trans (hd.symm.trans ht)
  have hsign : (-1:R)^k.val * (-1)^k.val = 1 := by rw [← mul_pow]; simp
  calc
    _ = (-1)^k.val * (A k 0 ^ n * A.det) := by ring
    _ = _ := by rw [he, ← mul_assoc, ← mul_assoc, hsign, one_mul]

@[expose] noncomputable def denseMat (M n : ℕ) (rs : List (List ℕ)) : Matrix (Fin n) (Fin n) (ZMod M) :=
  Matrix.of fun i j => ((rs.getD i []).getD j 0 : ℕ)

private theorem eraseIdx_getD {α : Type} (d : α) (rs : List α) {n : ℕ} (hlen : rs.length = n+1)
    (k : Fin (n+1)) (i : Fin n) : (rs.eraseIdx k).getD i d = rs.getD (k.succAbove i) d := by
  simp only [List.getD, List.getElem?_eraseIdx, Fin.succAbove]
  split_ifs <;> simp_all [Fin.lt_def]; omega

theorem dense_step {M n k a : ℕ} (hm : 0 < M) (pt : List ℕ) (rs : List (List ℕ))
    (hsize : rs.length = n+1) (hrows : ∀ r ∈ rs, r.length = n+1 ∧ ∀ v ∈ r, v < M)
    (hp : findPiv M rs = some (k,a,pt)) :
    let rs' := reduceRows M a k pt rs
    rs'.length = n ∧ (∀ r ∈ rs', r.length = n ∧ ∀ v ∈ r, v < M) ∧
    (a : ZMod M)^n * (-1)^k * (denseMat M (n+1) rs).det = a * (denseMat M n rs').det := by
  dsimp only
  have hp' := findPiv_spec hp
  obtain ⟨hk,he⟩ := List.getElem?_eq_some_iff.mp hp'
  let pivot : Fin (n+1) := ⟨k, by omega⟩
  have hrp : a::pt ∈ rs := he ▸ List.getElem_mem hk
  have hlp : pt.length = n := by simpa using (hrows _ hrp).1
  rw [reduceRows_eq]
  have her : (rs.eraseIdx k).length = n := by rw [List.length_eraseIdx_of_lt hk, hsize]; simp
  refine ⟨by simp [her], ?_, ?_⟩
  · intro r hr; obtain ⟨row,hrow,rfl⟩ := List.mem_map.mp hr
    obtain ⟨hl,hb⟩ := hrows row (List.mem_of_mem_eraseIdx hrow)
    exact (reduceRow_spec _ _ hm _ _ hlp hl hb).imp_right And.left
  · let A := denseMat M (n+1) rs
    have ha : A pivot 0 = (a : ZMod M) := by simp [A,denseMat,pivot,List.getD,hp']
    rw [← ha]
    apply fractionFree_step A pivot
    intro i j
    let row := rs.getD (pivot.succAbove i) []
    have hi : (pivot.succAbove i).val < rs.length := by rw [hsize]; exact (pivot.succAbove i).isLt
    have hrow : row ∈ rs := by simp [row,List.getD,hi]
    have hri : i.val < (rs.eraseIdx k).length := by rw [her]; exact i.isLt
    have hh := (reduceRow_spec M a hm pt row hlp (hrows _ hrow).1 (hrows _ hrow).2).2.2 j j.isLt
    have he' := eraseIdx_getD [] rs hsize pivot i
    have hread : ((rs.eraseIdx k).map (reduceRow M a pt)).getD i [] = reduceRow M a pt row := by
      change _ = reduceRow M a pt (rs.getD (pivot.succAbove i) [])
      rw [← he']; simp [List.getD, hri, pivot]
    change (((((rs.eraseIdx k).map (reduceRow M a pt)).getD i []).getD j 0 : ℕ) : ZMod M) = _
    rw [hread, hh, ha]
    have hpt : A pivot j.succ = (pt.getD j 0 : ZMod M) := by simp [A,denseMat,pivot,List.getD,hp']
    rw [hpt]; rfl

end QS.Cert
