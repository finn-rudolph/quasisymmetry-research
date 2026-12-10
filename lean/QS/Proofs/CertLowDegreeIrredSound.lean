module

public import QS.Statements.CertLowDegreeIrredSound
import QS.Lib.CertLowDegreePolynomial
import QS.Lib.CertLowDegreeLift
import QS.Lib.CertModTools

namespace QS
open Cert Polynomial

public theorem CertLowDegreeIrredSound.proof : CertLowDegreeIrredSound := by
  intro c h
  unfold checkLowDegreeIrred at h
  simp only [Bool.and_eq_true, Place.Poly.valid, decide_eq_true_eq] at h
  obtain ⟨⟨⟨hden,hs⟩,hp⟩,h⟩ := h
  cases he : c.poly.num.getLast? with
  | none => simp [he] at h
  | some t =>
    obtain ⟨lc,d⟩ := t
    simp only [he, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, bne_iff_ne,
      List.all_eq_true, List.mem_range] at h
    obtain ⟨⟨hd,hl⟩,hr⟩ := h
    let _ : Fact c.prime.Prime := ⟨ModArith.prime_of_isPrimeTD hp⟩
    have hpos := (ModArith.prime_of_isPrimeTD hp).pos
    have nonzero (z : ℤ) (h : ModArith.modZ c.prime z ≠ 0) : (z : ZMod c.prime) ≠ 0 := by
      rw [← ModArith.cast_modZ hpos]
      exact fun hz => h (by simpa [ZMod.val_natCast_of_lt (ModArith.modZ_lt hpos _)] using congrArg ZMod.val hz)
    have ⟨hdeg,hlead⟩ := oneLetterPoly_last hs he
    let φ := Int.castRingHom (ZMod c.prime)
    have hl' : φ (oneLetterPoly c.poly.num).leadingCoeff ≠ 0 := hlead ▸ nonzero lc hl
    rw [mul_comm, irreducible_mul_isUnit (isUnit_C.mpr (isUnit_iff_ne_zero.mpr
      (one_div_ne_zero (by exact_mod_cast hden.ne' : (c.poly.den : ℚ) ≠ 0)))), ← oneLetterPoly_map hs]
    apply rat_irreducible_of_reduction _ hl'
    apply irreducible_of_degree_le_three_of_not_isRoot
    · rw [Finset.mem_Icc, natDegree_map_of_leadingCoeff_ne_zero φ hl', hdeg]
      omega
    · intro x
      have hz := nonzero _ (hr x.val x.val_lt)
      rw [← oneLetterPoly_evalAt hs] at hz
      change ¬ Polynomial.eval x ((oneLetterPoly c.poly.num).map φ) = 0
      rw [← ZMod.natCast_zmod_val x]
      change φ (Polynomial.eval (x.val : ℤ) (oneLetterPoly c.poly.num)) ≠ 0 at hz
      rw [← Polynomial.eval_map_apply] at hz
      simpa [φ] using hz

end QS
