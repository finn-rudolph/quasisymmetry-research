module

public import QS.Statements.CertMinorSound
import QS.Lib.CertMinorInitial
import QS.Lib.CertMinorSegments
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv

namespace QS
open Cert Cert.Packed

public theorem CertMinorSound.proof : CertMinorSound := by
  intro c hhead hsegs
  have hc := minorHead_info hhead
  let _ : Fact c.p.Prime := ⟨hc.prime⟩
  obtain ⟨rs,hp,he⟩ := minor_eliminates c hc hsegs
  have hmod : ((minorMat c).map (Int.cast : ℤ → ZMod c.p)).det ≠ 0 := by
    intro h
    obtain ⟨x,hx,hzero⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr h
    have hmodel := packMinor_model c hc x hzero rs hp
    have hall := elim_forces_zero hc.lo hc.hi _ (Nat.le_succ _) rs (List.ofFn x)
      List.length_ofFn hmodel he
    exact hx (funext fun i => hall _ (List.mem_ofFn.mpr ⟨i,rfl⟩))
  have hdet : (minorMat c).det ≠ 0 := by
    intro hz
    apply hmod
    rw [← Int.cast_det, hz, Int.cast_zero]
  refine ⟨hdet,?_⟩
  let r (i : Fin c.rowSel.length) : Fin c.rows.length := ⟨c.rowSel[i],hc.rows_bound _ (List.getElem_mem i.isLt)⟩
  have hlen := kept_length c hc
  have hj (j : Fin c.rowSel.length) : j.val < (keptCols c).length := by rw [hlen]; exact j.isLt
  let col (j : Fin c.rowSel.length) : Fin c.ncols := ⟨(keptCols c)[j.val]'(hj j),
    (kept_mem.mp (List.getElem_mem (hj j))).1⟩
  have sub : ((fullMat c).map (Int.cast : ℤ → ℚ)).submatrix r col = (minorMat c).map (Int.cast : ℤ → ℚ) := by
    ext i j
    simp [r,col,fullMat,minorMat,Matrix.submatrix, List.getD, hc.rows_bound _ (List.getElem_mem i.isLt), hj j]
  have hq : ((minorMat c).map (Int.cast : ℤ → ℚ)).det ≠ 0 := by
    rw [← Int.cast_det]; exact_mod_cast hdet
  have h := Matrix.rank_submatrix_le ((fullMat c).map (Int.cast : ℤ → ℚ)) r col
  simpa only [sub, Matrix.rank_of_det_ne_zero hq, Fintype.card_fin] using h

end QS
