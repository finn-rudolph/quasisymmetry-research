module

public import QS.Lib.CertElimLoop
import QS.Lib.CertElimGcd
import QS.Lib.CertDetBound

public section
namespace QS.Cert
open ModArith Polynomial

private theorem resultant_bound (f g : List ℤ) (m n : ℕ) :
    ((upoly f).resultant (upoly g) m n).natAbs ≤ (m+n).factorial * max (maxAbsL f) (maxAbsL g) ^ (m+n) := by
  apply det_natAbs_le
  intro i j
  induction j using Fin.addCases with
  | left j =>
    simp only [sylvester, Matrix.of_apply, Fin.addCases_left]
    split
    · rw [upoly_coeff_getD]; exact (maxAbsL_getD _ _).trans (le_max_right _ _)
    · simp
  | right j =>
    simp only [sylvester, Matrix.of_apply, Fin.addCases_right]
    split
    · rw [upoly_coeff_getD]; exact (maxAbsL_getD _ _).trans (le_max_left _ _)
    · simp

theorem resAtVals_sound (M : ℕ) (f g : List ℤ) (v : ℤ) (hf : f ≠ []) (hg : g ≠ [])
    (h : resAtVals M f g v = true) : (upoly f).resultant (upoly g) (f.length-1) (g.length-1) = v := by
  let m := f.length-1
  let n := g.length-1
  let row (l : List ℤ) := (l.map (modZ M)).reverse
  let fuel := 3*(m+n)+3
  simp only [resAtVals, forceN_eq, lenL_eq, raw_sub, raw_add, raw_mul, raw_pow, fact_eq, maxN_eq,
    absZ_eq, modL_eq, revAcc_eq, List.append_nil, Bool.and_eq_true, Nat.blt_eq] at h
  obtain ⟨hb, h⟩ := h
  change Option.rec false (fun FV => Nat.beq (Nat.gcd FV.1 M) 1 && Nat.beq FV.2 (modZ M v * FV.1 % M))
    (resLoop M fuel m n (row f) (row g) 1 1) = true at h
  cases hr : resLoop M fuel m n (row f) (row g) 1 1 with
  | none => simp [hr] at h
  | some FV =>
    obtain ⟨F,V⟩ := FV
    simp [hr, Nat.beq_eq] at h
    have hm : 0 < M := by omega
    have hnz (l : List ℤ) (hl : l ≠ []) : (row l).length = (l.length-1)+1 := by
      cases l <;> simp_all [row]
    have bounded (l : List ℤ) : ∀ v ∈ row l, v < M := by
      simpa [row] using fun a (_ : a ∈ l) => modZ_lt hm a
    refine lift_checked (lt_of_le_of_lt (Nat.add_le_add_right (resultant_bound _ _ _ _) _) hb)
      ?_ h.1 h.2
    apply resLoop_sound hm fuel m n (row f) (row g) (hnz _ hf) (hnz _ hg) (bounded _) (bounded _) 1 1 _ _ _ _ hr
    dsimp only [row]
    rw [descending_mod_reverse M hm f, descending_mod_reverse M hm g, resultant_map_map]
    simp [m, n]

end QS.Cert
