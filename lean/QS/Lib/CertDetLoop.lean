module

public import QS.Lib.CertDetStep
import QS.Lib.CertDetBound
import Mathlib.Tactic.LinearCombination

public section
namespace QS.Cert
open ModArith

private theorem detLoop_sound {M : ℕ} (hm : 0 < M) (n F C : ℕ) (rows : List (List ℕ))
    (hs : rows.length = n) (hb : ∀ row ∈ rows, row.length = n ∧ ∀ v ∈ row, v < M)
    (R : ZMod M) (hinv : R * F = C * (denseMat M n rows).det) {Fo V : ℕ}
    (hr : detLoop M n F C rows = some (Fo,V)) : R * Fo = V := by
  induction n generalizing rows F C with
  | zero =>
    have he : rows = [] := by simpa using hs
    subst rows
    change some (F,C) = some (Fo,V) at hr
    obtain ⟨rfl,rfl⟩ := Prod.mk.inj (Option.some.inj hr)
    simpa using hinv
  | succ n ih =>
    change Option.rec (motive := fun _ : Option (ℕ × ℕ × List ℕ) => Option (ℕ × ℕ)) none (fun piv => forceN (F*(piv.2.1^n%M)*negPow M piv.1%M) (fun F' =>
      forceN (C*piv.2.1%M) (fun C' => detLoop M n F' C' (reduceRows M piv.2.1 piv.1 piv.2.2 rows))))
      (findPiv M rows) = _ at hr
    cases hp : findPiv M rows with
    | none => simp [hp] at hr
    | some piv =>
      obtain ⟨k,a,pt⟩ := piv
      have ⟨hs',hb',he⟩ := dense_step hm pt rows hs hb hp
      simp only [hp, forceN_eq] at hr
      apply ih _ _ _ hs' hb' _ hr
      simp only [ZMod.natCast_mod, Nat.cast_mul, Nat.cast_pow, cast_negPow hm]
      linear_combination (a : ZMod M)^n * (-1 : ZMod M)^k * hinv + (C : ZMod M) * he

private noncomputable def maxRows (rows : List (List ℤ)) : ℕ :=
  List.rec 0 (fun row _ r => maxN (maxAbsL row) r) rows

private theorem maxRows_mem {row : List ℤ} {rows : List (List ℤ)} (h : row ∈ rows) : maxAbsL row ≤ maxRows rows := by
  induction rows with
  | nil => contradiction
  | cons a t ih =>
    change _ ≤ maxN _ _
    rw [maxN_eq]
    rcases List.mem_cons.mp h with rfl | ht
    · exact le_max_left .. 
    · exact (ih ht).trans (le_max_right ..)

private noncomputable def reduceInts (M : ℕ) (rows : List (List ℤ)) : List (List ℕ) :=
  List.rec [] (fun row _ r => modL M row :: r) rows

private theorem reduceInts_eq (M : ℕ) (rows : List (List ℤ)) : reduceInts M rows = rows.map (modL M) := by
  induction rows <;> simp_all [reduceInts]

private theorem rowsLen_sound (n : ℕ) (rows : List (List ℤ)) (h : rowsLen n rows = true) :
    ∀ row ∈ rows, row.length = n := by
  induction rows with
  | nil => simp
  | cons r rs ih =>
    change (Nat.beq (lenL r) n && rowsLen n rs) = true at h
    simp only [Bool.and_eq_true, Nat.beq_eq, lenL_eq] at h
    simpa using And.intro h.1 (ih h.2)

theorem detCheck_sound (c : DetCert) (h : detCheck c = true) : (detMat c).det = c.det := by
  let N := c.mat.length
  let M := 2^c.K-1
  simp only [detCheck, forceN_eq, lenL_eq, raw_pow, raw_sub, raw_add, raw_mul, Bool.and_eq_true,
    Nat.blt_eq, fact_eq, absZ_eq] at h
  obtain ⟨⟨hshape,hb⟩,hr⟩ := h
  change N.factorial*(maxRows c.mat)^N+c.det.natAbs < M at hb
  have hm : 0 < M := by omega
  have hrows := rowsLen_sound N c.mat hshape
  change Option.rec false (fun FC => Nat.beq (FC.1.gcd M) 1 && Nat.beq FC.2 (modZ M c.det * FC.1 % M))
    (detLoop M N 1 1 (reduceInts M c.mat)) = true at hr
  cases hv : detLoop M N 1 1 (reduceInts M c.mat) with
  | none => simp [hv] at hr
  | some FC =>
    obtain ⟨F,V⟩ := FC
    simp [hv, Nat.beq_eq] at hr
    have hdet : (detMat c).det.natAbs ≤ N.factorial*(maxRows c.mat)^N :=
      det_natAbs_le _ (fun i j => (maxAbsL_getD _ _).trans (maxRows_mem (List.getElem_mem (l := c.mat) i.isLt)))
    refine lift_checked ((Nat.add_le_add_right hdet _).trans_lt hb) ?_ hr.1 hr.2
    apply detLoop_sound hm N 1 1 (reduceInts M c.mat) (by simp [reduceInts_eq, N]) _ _ _ hv
    · rw [reduceInts_eq]; intro row hmem
      obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hmem
      simp [hrows r hr]
      exact fun a _ => modZ_lt hm a
    · simp only [Nat.cast_one, mul_one, one_mul]
      let φ := Int.castRingHom (ZMod M)
      change φ (detMat c).det = _
      rw [RingHom.map_det]
      congr 1
      ext i j
      have hi : (i : ℕ) < c.mat.length := i.isLt
      have hj : (j : ℕ) < c.mat[i.val].length := by rw [hrows _ (List.getElem_mem hi)]; exact j.isLt
      simp [detMat, denseMat, reduceInts_eq, List.getD, hi, hj, φ, cast_modZ hm]

end QS.Cert
